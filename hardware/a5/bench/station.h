// SPDX-License-Identifier: CERN-OHL-S-2.0
#pragma once
#include <cstddef>
#include <cstdint>

namespace rs58 {
// TMC2209 rev. 1.09 section 4.2. Bytes are fed least-significant bit first.
inline uint8_t crc(const uint8_t *p, size_t n) {
  uint8_t c = 0;
  for (size_t i = 0; i < n; ++i)
    for (int j = 0; j < 8; ++j) {
      bool feedback = ((c >> 7) ^ (p[i] >> j)) & 1;
      c = uint8_t((c << 1) ^ (feedback ? 7 : 0));
    }
  return c;
}
class Driver {
 public:
  // Read IOIN only. R8 echoes the request on the shared receive line.
  template <typename UART> bool tick(UART &bus, uint32_t now) {
    if (busy_) {
      if (now - start_ > 100) return abort();
      while (bus.available()) {
        uint8_t b;
        if (used_ == sizeof(rx_) || !bus.read_byte(&b)) return abort();
        rx_[used_++] = b;
      }
      if (used_ == sizeof(rx_)) {
        busy_ = false;
        for (size_t i = 0; i < sizeof(tx_); ++i)
          if (rx_[i] != tx_[i]) return abort();
        auto r = rx_ + 4;
        // Only the low four bits of the sync byte carry the pattern.
        if ((r[0] & 0x0f) != 5 || r[1] != 0xff || r[2] != 6 ||
            crc(r, 7) != r[7] || r[3] != 0x21 || (r[6] & 0x8d) != 1 ||
            (r[5] & 3) != 0) return abort();
        valid_ = true;
        last_ = now;
        ++reads_;
      }
    } else if (!sent_ || now - start_ >= 200) {
      if (bus.available()) {
        for (int i = 0; i < 32 && bus.available(); ++i) {
          uint8_t b;
          if (!bus.read_byte(&b)) break;
        }
        return abort();
      }
      used_ = 0;
      start_ = now;
      sent_ = busy_ = true;
      tx_[3] = crc(tx_, 3);
      bus.write_array(tx_, sizeof(tx_));
    }
    return valid_ && now - last_ < 300;
  }
  uint32_t reads() const { return reads_; }
 private:
  bool abort() { busy_ = valid_ = false; reads_ = 0; return false; }
  uint8_t tx_[4] = {5, 0, 6, 0}, rx_[12]{};
  size_t used_ = 0;
  uint32_t last_ = 0, start_ = 0, reads_ = 0;
  bool busy_ = false, sent_ = false, valid_ = false;
};

template <typename Bus> int shaft(Bus &b) {
  uint8_t status, a[2];
  if (!b.read_byte(0x0b, &status) || (status & 0x38) != 0x20 ||
      !b.read_bytes(0x0c, a, 2) || a[0] > 15) return -1;
  return (int(a[0]) << 8) | a[1];
}

struct Cycle {
  int phase = 0, origin = -1, travel = 0;
  bool down = false;
  // Press and release 1..5, CAL in sequence. Require a fresh idle observation.
  bool update(bool driver, int key, int angle) {
    if (!driver || key < 0 || angle < 0 || angle > 4095) return reset();
    if (origin < 0) {
      if (key) return false;
      origin = angle;
    }
    int d = (angle - origin + 4096) % 4096;
    if (d > 2048) d = 4096 - d;
    if (d > travel) travel = d;
    if (!key && down) { ++phase; down = false; }
    if (key) {
      if (phase >= 6 || key != (1 << phase)) return reset();
      down = true;
    }
    return phase == 6 && travel >= 256 && !key;
  }
 private:
  bool reset() { *this = Cycle{}; return false; }
};
}  // namespace rs58

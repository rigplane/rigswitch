// SPDX-License-Identifier: CERN-OHL-S-2.0
#pragma once
#include <stdint.h>

namespace rigswitch_a54 {
// Bench only. A PCF8575 at the same address would interpret these bytes as data.
class Panel {
 public:
  template <typename Bus> bool poll(Bus &bus, uint8_t &pressed) {
    if (!ready_) {
      // Release the key bank and preload all LEDs off before enabling outputs.
      if (!bus.write_byte(0x06, 0xff) || !bus.write_byte(0x03, 0xff) ||
          !bus.write_byte(0x04, 0) || !bus.write_byte(0x05, 0) ||
          !bus.write_byte(0x07, 0xc0))
        return false;
      candidate_ = 0xff;
      shown_ = 0;
    }
    uint8_t keys, directions, latch;
    ready_ = bus.read_byte(0x07, &directions) && directions == 0xc0 &&
             bus.read_byte(0x03, &latch) && latch == uint8_t(~shown_) &&
             bus.read_byte(0x00, &keys);
    if (!ready_) return false;
    keys = uint8_t(~keys) & 0x3f;
    if (keys == candidate_ && keys != shown_) {
      if (!bus.write_byte(0x03, uint8_t(~keys))) {
        ready_ = false;
        return false;
      }
      shown_ = keys;
    }
    candidate_ = keys;
    pressed = shown_;
    return true;
  }

 private:
  bool ready_ = false;
  uint8_t shown_ = 0, candidate_ = 0xff;
};
}  // namespace rigswitch_a54

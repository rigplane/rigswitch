// SPDX-License-Identifier: CERN-OHL-S-2.0
#pragma once
#include "station.h"
// A5.8, J3 open only. This test never generates a STEP pulse.
namespace rs58 {
template <typename Bus> bool encoder_mode(Bus &bus, bool low) {
  uint8_t saved, readback;
  if (!bus.read_byte(0x08,&saved)) return false;
  const auto next = uint8_t((saved & 0xfc) | (low ? 3 : 0));
  if (saved!=next && !bus.write_byte(0x08,next)) return false;
  return bus.read_byte(0x08,&readback) && readback==next;
}

// Read/modify/verify CHOPCONF.TOFF=0 before driving ENN low in standby.
// R8 echoes both read and write telegrams. A mismatched byte aborts the cycle.
class Off {
 public:
  template<class UART> int tick(UART &bus, uint32_t now) {
    if (stage_==0) {
      if (bus.available()) return -1;
      request(bus,now);stage_=1;return 0;
    }
    if (now-start_>150) return -1;
    const size_t echo=stage_==2?8:4;
    const size_t expected=stage_==2?8:12;
    while (bus.available()) {
      uint8_t b;
      if (n_>=expected || !bus.read_byte(&b) || (n_<echo && tx_[n_]!=b)) return -1;
      rx_[n_++]=b;
    }
    if (n_<expected) return 0;
    if (stage_==2) {
      request(bus,now);stage_=3;return 0;
    }
    auto *r=rx_+4;
    if ((r[0]&15)!=5 || r[1]!=255 || r[2]!=0x6c || crc(r,7)!=r[7]) return -1;
    uint32_t val=(uint32_t(r[3])<<24)|(uint32_t(r[4])<<16)|(uint32_t(r[5])<<8)|r[6];
    if (stage_==3) return val==disabled_ ? 1 : -1;
    if (val==0 || val==0xffffffffU) return -1;
    disabled_=val & ~15U;
    tx_[2]=0xec;
    for(int i=0;i<4;++i) tx_[3+i]=uint8_t(disabled_>>(24-i*8));
    tx_[7]=crc(tx_,7);start_=now;n_=0;stage_=2;
    bus.write_array(tx_,8);return 0;
  }
 private:
  template<class UART> void request(UART &bus,uint32_t now) {
    tx_[2]=0x6c;tx_[3]=crc(tx_,3);n_=0;start_=now;bus.write_array(tx_,4);
  }
  uint32_t start_=0,disabled_=0;
  size_t n_=0;
  uint8_t stage_=0,tx_[8]{5,0},rx_[12]{};
};

// Signed shortest displacement. An exact half-turn is reported as -2048.
inline int displacement(int from, int to) {
  return (to-from+6144)%4096-2048;
}

class Power {
 public:
  enum State { AWAKE, INHIBIT, SETTLING, SLEEPING, RESTART, FAULT };
  State state=AWAKE;
  uint32_t cycles=0;
  bool ready=false;
  template<class Pins> void stop(Pins &p) {
    p.disable(true);
    if (p.disabled()) p.standby(false);
    state=FAULT;ready=false;
  }
  template<class Pins,class UART,class Bus>
  void tick(Pins &p, UART &bus, Bus &enc, uint32_t now, bool idle, bool valid) {
    if(state==FAULT) return;
    if (!valid) {stop(p); return;}
    if (state==AWAKE) {
      if (!p.disabled() || p.asleep()) {stop(p);return;}
      if (!timed_) {stamp_=now;timed_=true;}
      const bool ok=driver_.tick(bus,now);
      if (ok && driver_.reads()!=reads_) stamp_=now;
      if (now-stamp_>=1500) {stop(p);return;}
      ready=ok && driver_.reads()>=3;
      if (ready && idle) {
        // Start only immediately after a complete IOIN exchange.
        if (driver_.reads()==reads_) return;
        ready=false;off_=Off{};state=INHIBIT;
      }
      reads_=driver_.reads();
    } else if (state==INHIBIT) {
      const int r=off_.tick(bus,now);
      if (r<0) {stop(p);return;}
      if (r==1) {
        if(!encoder_mode(enc,true) || !p.disabled()) {stop(p);return;}
        p.standby(true);stamp_=now;state=SETTLING;
      }
    } else if (state==SETTLING) {
      if (!p.asleep() || !p.disabled()) {stop(p);return;}
      if (now-stamp_>=10) {
        p.disable(false);state=SLEEPING;++cycles;
      }
    } else if (state==SLEEPING) {
      if(!p.asleep() || p.disabled()) {stop(p);return;}
      if(!idle) {
        p.disable(true);stamp_=now;state=RESTART;
      }
    } else if (state==RESTART && now-stamp_>=2) {
      if (!p.disabled()) {stop(p);return;}
      p.standby(false);
      if (!encoder_mode(enc,false)) {stop(p);return;}
      driver_=Driver{};reads_=0;timed_=false;state=AWAKE;
    }
  }
 private:
  bool timed_=false;
  Off off_{};
  Driver driver_{};
  uint32_t stamp_=0,reads_=0;
};
}  // namespace rs58

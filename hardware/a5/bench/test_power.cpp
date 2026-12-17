// SPDX-License-Identifier: CERN-OHL-S-2.0
#include "power.h"
#include <cassert>
#include <cstdio>
#include <deque>
#include <string>

using namespace rs58;
struct Sensor {
  uint8_t mode=0xa4;
  bool ack=true, ignore=false;
  bool read_byte(int reg,uint8_t *data) {
    assert(reg==8);*data=mode;return ack;
  }
  bool write_byte(int reg,uint8_t data) {
    assert(reg==8);
    if(!ignore) mode=data;
    return ack;
  }
};
struct Pins {
  bool high=true,st=false,stuck=false;
  std::string events;
  bool disabled() {return high;}
  bool asleep() {return st;}
  void disable(bool h) {
    if(!h) assert(st);
    if(stuck) return;
    high=h;events+=h?'H':'L';
  }
  void standby(bool h) {
    assert(high);st=h;events+=h?'S':'W';
  }
};
struct Link {
  std::deque<uint8_t> q;
  uint32_t chop=0x10000053;
  bool mute=false,crc_error=false,echo_error=false,ignore=false;
  int writes=0;
  bool available() {return !q.empty();}
  bool read_byte(uint8_t *b) {*b=q.front();q.pop_front();return true;}
  void write_array(const uint8_t *b,size_t n) {
    assert((n==4||n==8) && b[0]==5 && b[1]==0 && crc(b,n-1)==b[n-1]);
    if(mute) return;
    q.insert(q.end(),b,b+n);
    if(echo_error) q.front()^=8;
    if(n==8) {
      assert(b[2]==0xec);
      uint32_t v=0;
      for(int i=3;i<7;++i) v=(v<<8)|b[i];
      assert(v==(chop&~15U));++writes;
      if(!ignore) chop=v;
      return;
    }
    assert(b[2]==6||b[2]==0x6c);
    uint32_t v=b[2]==6 ? 0x21000041 : chop;
    uint8_t r[8]={5,255,b[2],uint8_t(v>>24),uint8_t(v>>16),uint8_t(v>>8),uint8_t(v),0};
    r[7]=crc(r,7)^crc_error;q.insert(q.end(),r,r+8);
  }
};
struct Rig {
  Pins pins;
  Power ctrl;
  Sensor enc;
  Link link;
  uint32_t now=0xfffffe60U;
  void run(int n,bool idle=true,bool valid=true) {
    while(n--) {
      ctrl.tick(pins,link,enc,now,idle,valid);now+=25;
    }
  }
  void until(Power::State target) {
    for (int i=0;i<90 && ctrl.state!=target;++i) run(1);
    assert(ctrl.state==target);
  }
  void fault() {
    until(Power::FAULT);
    run(50,false);
    assert(!ctrl.ready && ctrl.state==Power::FAULT && pins.high && !pins.st);
  }
};
int main() {
  assert(displacement(4095,1)==2 && displacement(1,4095)==-2);
  assert(displacement(100,2148)==-2048 && displacement(76,76)==0);
  Rig r;
  for(unsigned cycle=1;cycle<=100;++cycle) {
    r.pins.events.clear();
    r.until(Power::SLEEPING);
    assert(r.enc.mode==0xa7 && !r.ctrl.ready && r.ctrl.cycles==cycle);
    assert(r.link.chop==0x10000050 && r.pins.events=="SL");
    r.run(100);
    assert(r.link.q.empty() && r.link.writes==int(cycle));
    r.run(1,false);assert(r.pins.events=="SLH" && r.pins.st);
    r.run(1,false);assert(r.pins.events=="SLHW" && r.enc.mode==0xa4);
    r.link.chop=0x10000053;
    r.run(16,false);assert(!r.ctrl.ready);
    r.run(2,false);assert(r.ctrl.ready);
  }
  for(int i=0;i<7;++i) {
    Rig t;t.until(Power::INHIBIT);
    switch(i) {
      case 0:t.link.crc_error=true;break;
      case 1:t.link.echo_error=true;break;
      case 2:t.link.mute=true;break;
      case 3:t.link.ignore=true;break;
      case 4:t.enc.ack=false;break;
      case 5:t.enc.ignore=true;break;
      case 6:t.link.q.push_back(0);break;
    }
    t.fault();assert(t.pins.events.find('L')==std::string::npos);
  }
  Rig a;a.link.mute=true;a.fault();
  Rig b;b.run(18,false);assert(b.ctrl.ready);b.link.mute=true;b.fault();
  Rig c;c.until(Power::SLEEPING);c.run(1,false,false);c.fault();
  Rig d;d.until(Power::SLEEPING);d.pins.stuck=true;d.run(2,false);
  assert(d.ctrl.state==Power::FAULT && d.pins.st);
  Rig e;e.until(Power::SLEEPING);e.enc.ack=false;e.run(2,false);e.fault();
  Rig f;f.until(Power::SLEEPING);f.run(2,false);f.link.mute=true;f.fault();
  puts("100 standby cycles, time wrap, shaft wrap and fault injections passed");
}

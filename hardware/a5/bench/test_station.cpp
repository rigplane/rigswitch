// SPDX-License-Identifier: CERN-OHL-S-2.0
#include "station.h"
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <deque>

struct Port {
  std::deque<uint8_t> data;
  size_t available() const {return data.size();}
  void write_array(uint8_t *buf, size_t n) {
    const uint8_t request[]={5,0,6,0x6f};
    assert(n==4 && std::equal(buf,buf+n,request));
    data.insert(data.end(),buf,buf+n);
  }
  bool read_byte(uint8_t *b) {
    if(data.empty()) return false;
    *b=data.front();data.pop_front();return true;
  }
  void reply(uint8_t version=0x21, uint8_t inputs=0x41, uint8_t high=0) {
    uint8_t r[]={5,255,6,version,0,high,inputs};
    data.insert(data.end(),r,r+7); data.push_back(rs58::crc(r,7));
  }
};
struct I2C {
  uint8_t status=32,hi=15;
  bool fault=false;
  bool read_byte(int reg,uint8_t *x) {assert(reg==11);*x=status;return true;}
  bool read_bytes(int reg,uint8_t *x,int n) {
    assert(reg==12 && n==2);x[0]=hi;x[1]=255;return !fault;
  }
};
int main(){
  Port port;
  rs58::Driver driver;
  uint32_t t=0xfffffff0;
  for(int i=0;i<4;++i) {
    assert(driver.tick(port,t)==(i>0));
    assert(driver.tick(port,t+10)==(i>0)); // echo, reply later
    port.reply();assert(port.data.back()==0xc6);
    assert(driver.tick(port,t+20));
    t+=200;
  }
  assert(driver.reads()==4);
  driver.tick(port,t);
  assert(!driver.tick(port,t+101) && driver.reads()==0);
  for(int n=0;n<12;++n) {
    rs58::Driver d;Port u;d.tick(u,0);u.reply();u.data[n]^=1;
    assert(!d.tick(u,20));
  }
  for(auto b:{0,4,8,0x81}){
    rs58::Driver d;Port u;d.tick(u,0);u.reply(0x21,b);assert(!d.tick(u,20));
  }
  for(auto b:{1,2}) {
    rs58::Driver d;Port u;d.tick(u,0);u.reply(0x21,65,b);assert(!d.tick(u,20));
  }
  {rs58::Driver d;Port u;d.tick(u,0);u.reply(0x20);assert(!d.tick(u,20));}
  {rs58::Driver d;Port u;d.tick(u,0);u.reply();u.data.push_back(0);assert(!d.tick(u,20));}
  I2C bus;
  assert(rs58::shaft(bus)==4095);
  bus.fault=true;assert(rs58::shaft(bus)==-1);bus.fault=false;
  for(auto s:{0,8,16,40,48,56}){bus.status=s;assert(rs58::shaft(bus)==-1);}
  rs58::Cycle seq;
  assert(!seq.update(true,0,4090));
  assert(!seq.update(true,2,4090) && seq.origin==-1);
  assert(!seq.update(true,0,4090));
  for(int i=0;i<6;++i) {
    for(int j=0;j<5;++j)assert(!seq.update(true,1<<i,3));
    assert(!seq.update(true,0,3));
  }
  assert(seq.phase==6 && seq.travel==9);
  assert(!seq.update(true,0,249));
  assert(seq.update(true,0,250));
  assert(!seq.update(false,0,250) && seq.phase==0);
  assert(!seq.update(true,0,-1));
  puts("A5.8 UART, echo, CRC, IOIN, sensor, key sequence and rollover passed");
}

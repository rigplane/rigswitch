// SPDX-License-Identifier: CERN-OHL-S-2.0
#include "panel.h"
#include <cassert>
#include <cstdio>
#include <initializer_list>

struct Bus {
  uint8_t reg[8]{0xff, 0xff, 0xff, 0x00, 0xff, 0xff, 0xff, 0xff};
  int fail = -1;
  bool write_byte(uint8_t address, uint8_t data) {
    assert(address < 8 && address >= 3);
    if (address == 7) assert(data == 0xc0 && reg[3] == 0xff);
    if (address == 6) assert(data == 0xff);
    if (fail == address) return false;
    reg[address] = data;
    return true;
  }
  bool read_byte(uint8_t address, uint8_t *data) {
    assert(address < 8);
    if (fail == address) return false;
    *data = reg[address];
    return true;
  }
};

int main() {
  rigswitch_a54::Panel panel;
  Bus bus;
  uint8_t keys = 0;
  assert(panel.poll(bus, keys) && keys == 0);
  assert(bus.reg[4] == 0 && bus.reg[5] == 0);
  for (int i = 0; i < 64; ++i) {
    bus.reg[0] = (~i) & 0x3f;
    assert(panel.poll(bus, keys));
    assert(panel.poll(bus, keys) && keys == i);
    assert(bus.reg[3] == uint8_t(~i));
  }
  bus.reg[0] = 0xff;
  assert(panel.poll(bus, keys) && keys == 63);  // one sample of bounce
  bus.reg[0] = 0;
  assert(panel.poll(bus, keys) && keys == 63);
  bus.reg[7] = 0xff;  // reset the expander independently of the ESP
  assert(!panel.poll(bus, keys));
  for (int fault : {6, 3, 4, 5, 7, 0}) {
    bus.fail = fault;
    assert(!panel.poll(bus, keys));
  }
  bus.fail = -1;
  assert(panel.poll(bus, keys) && keys == 0 && bus.reg[3] == 0xff);
  assert(panel.poll(bus, keys) && keys == 63);
  bus.reg[3] = 0xff;
  assert(!panel.poll(bus, keys));
  std::puts("TCA9555 panel masks, debounce, reset and bus failures passed");
}

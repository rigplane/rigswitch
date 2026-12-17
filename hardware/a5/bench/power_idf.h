// SPDX-License-Identifier: CERN-OHL-S-2.0
#pragma once
#include "power.h"
#include <driver/gpio.h>
#include <esp_sleep.h>

namespace rs58 {
struct Pins {
  void disable(bool high) { gpio_set_level(GPIO_NUM_0,high); }
  void standby(bool high) { gpio_set_level(GPIO_NUM_10,high); }
  bool asleep() const { return gpio_get_level(GPIO_NUM_10); }
  bool disabled() const { return gpio_get_level(GPIO_NUM_0); }
  bool irq() const { return !gpio_get_level(GPIO_NUM_5); }
  bool setup() {
    disable(true);standby(false);
    gpio_config_t cfg{};
    cfg.mode=GPIO_MODE_INPUT_OUTPUT;
    cfg.pin_bit_mask=1ULL<<GPIO_NUM_0;
    if (gpio_config(&cfg)!=ESP_OK || !disabled()) return false;
    cfg.pin_bit_mask=1ULL<<GPIO_NUM_10;
    if (gpio_config(&cfg)!=ESP_OK || asleep()) return false;
    cfg.mode=GPIO_MODE_INPUT;
    cfg.pin_bit_mask=1ULL<<GPIO_NUM_5;
    if (gpio_config(&cfg)!=ESP_OK) return false;
    return gpio_wakeup_enable(GPIO_NUM_5,GPIO_INTR_LOW_LEVEL)==ESP_OK &&
           esp_sleep_enable_gpio_wakeup()==ESP_OK;
  }
};
inline Pins pins;
inline Power power;
} // namespace rs58

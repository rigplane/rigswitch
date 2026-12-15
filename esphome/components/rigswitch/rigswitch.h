#pragma once
#include <atomic>
#include "esphome/core/component.h"
#include "esphome/components/select/select.h"
#include "esphome/components/sensor/sensor.h"
#include "esphome/components/text_sensor/text_sensor.h"
#include "esphome/components/binary_sensor/binary_sensor.h"
#include "esphome/components/button/button.h"
#include "freertos/FreeRTOS.h"
#include "freertos/queue.h"
#include "local.h"

namespace esphome::rigswitch {
class RigSwitch final : public Component {
 public:
  void setup() override;
  void loop() override;
  float get_setup_priority() const override { return setup_priority::HARDWARE; }
  void on_shutdown() override { lock_for_update(); }
  void lock_for_update();
  void request(const char *name);
  void set_direction(int value) { polarity_ = value; }
  void set_angle(sensor::Sensor *v) { angle_ = v; }
  void set_antenna(select::Select *v) { antenna_ = v; }
  void set_text(size_t i, text_sensor::TextSensor *v) { text_[i] = v; }
  void set_flag(size_t i, binary_sensor::BinarySensor *v) { flags_[i] = v; }

 private:
  struct Request { const char *name; uint32_t submitted; };
  void worker_();
  void report_(const local_drive &view);
  QueueHandle_t inbox_{}, snapshots_{};
  std::atomic<bool> online_{false};
  int polarity_{0};
  uint32_t published_{0}, logged_{0};
  int logged_angle_{-2};
  sensor::Sensor *angle_{};
  select::Select *antenna_{};
  text_sensor::TextSensor *text_[6]{};
  binary_sensor::BinarySensor *flags_[4]{};
};

class Antenna final : public select::Select {
 public:
  explicit Antenna(RigSwitch *hub) : hub_(hub) {}
 protected:
  void control(size_t i) override {
    static constexpr const char *go[] = {"go 1","go 2","go G","go 3","go 4"};
    if (i < NPOS) hub_->request(go[i]);
  }
  RigSwitch *hub_;
};

class CommandButton final : public button::Button {
 public:
  CommandButton(RigSwitch *hub, const char *name) : hub_(hub), name_(name) {}
 protected:
  void press_action() override { hub_->request(name_); }
  RigSwitch *hub_;
  const char *name_;
};
}  // namespace esphome::rigswitch

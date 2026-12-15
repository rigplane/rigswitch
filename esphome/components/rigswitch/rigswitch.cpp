#include "rigswitch.h"
#include "board.h"
#include "driver/gpio.h"
#include "esp_timer.h"
#include "freertos/task.h"
#include "nvs.h"
#include "esphome/components/api/api_server.h"
#include "esphome/components/wifi/wifi_component.h"
#include "esphome/core/log.h"

namespace esphome::rigswitch {
static constexpr const char *TAG = "rigswitch";
static constexpr gpio_num_t RX_CLEAR_N = GPIO_NUM_16;  // D6, low only when allowed
static std::atomic<bool> stopping{false}, updating{false};
static nvs_handle_t store;
static bool storage_ok;
static uint32_t now_ms() { return static_cast<uint32_t>(esp_timer_get_time() / 1000); }
static bool rx_clear() { return gpio_get_level(RX_CLEAR_N) == 0; }
static bool api_online() {
  return wifi::global_wifi_component && wifi::global_wifi_component->is_connected() &&
         api::global_api_server && api::global_api_server->is_connected(true);
}

extern "C" bool drive_interlock(void) {
  return !updating.load() && !stopping.load() && rx_clear();
}

static bool persist(const calibration *c) {
  return storage_ok && nvs_set_blob(store,"ha_d4",c,sizeof *c)==ESP_OK && nvs_commit(store)==ESP_OK;
}

void RigSwitch::setup() {
  // Disable UART0 output on D6 before using it as an input. Keep boot-time
  // ENN pulled high in hardware. This component exclusively owns these pins.
  gpio_reset_pin(RX_CLEAR_N);
  ESP_ERROR_CHECK(gpio_set_direction(RX_CLEAR_N, GPIO_MODE_INPUT));
  ESP_ERROR_CHECK(gpio_set_pull_mode(RX_CLEAR_N, GPIO_PULLUP_ONLY));
  for (auto pin : {GPIO_NUM_14, GPIO_NUM_3}) {  // XIAO onboard antenna
    gpio_set_level(pin, 0);
    gpio_set_direction(pin, GPIO_MODE_OUTPUT);
  }
  inbox_ = xQueueCreate(1, sizeof(Request));
  snapshots_ = xQueueCreate(1, sizeof(local_drive));
  if (!inbox_ || !snapshots_ ||
      xTaskCreate([](void *p) { static_cast<RigSwitch *>(p)->worker_(); },
                  "rigswitch", 5120, this, 4, nullptr) != pdPASS) {
    ESP_LOGE(TAG, "Cannot start controller");
    this->mark_failed();
  }
}

void RigSwitch::lock_for_update() {
  updating.store(true);
  stopping.store(true);
  disable_motor();
}

void RigSwitch::request(const char *name) {
  // Only static command literals can be submitted. Stop never waits for space.
  if (strcmp(name,"stop")==0) {
    stopping.store(true);
    disable_motor();
    return;
  }
  if (this->is_failed() || !inbox_ || updating.load() || !api_online()) return;
  Request r{name,now_ms()};
  if (xQueueSend(inbox_, &r, 0)!=pdTRUE) ESP_LOGW(TAG, "Command slot busy");
}

void RigSwitch::worker_() {
  const int address = board_init();
  calibration saved{};
  size_t length=sizeof saved;
  storage_ok = nvs_open("rigswitch",NVS_READWRITE,&store)==ESP_OK;
  bool loaded = storage_ok && nvs_get_blob(store,"ha_d4",&saved,&length)==ESP_OK &&
                length==sizeof saved;
  local_drive d{};
  local_init(&d,address,loaded ? &saved : nullptr,polarity_);
  auto &s=d.motor;
  for (;;) {
    TickType_t start=xTaskGetTickCount();
    const int angle=read_angle();
    const bool driver=s.state!=MOVING || driver_ok();
    sample in{.angle=angle, .permit=permitted(), .connected=online_.load(),
              .driver_ok=driver, .autonomous=true, .now=now_ms()};
    const int pulses=local_tick(&d,in,rx_clear());
    if (s.state!=MOVING) disable_motor();
    Request r{};
    const bool pending=xQueueReceive(inbox_,&r,0)==pdTRUE;
    if (stopping.exchange(false) || updating.load()) {
      disable_motor();
      local_command(&d,"stop",persist);
    } else if (pending) {
      const phase before=s.state;
      if (now_ms()-r.submitted > 100) d.result="expired";
      else local_command(&d,r.name,persist);
      if (s.state==MOVING && before!=MOVING && !prepare_motor(s.direction*s.polarity)) {
        disable_motor();
        trip(&s,"driver");
      }
    }
    if (pulses && s.state==MOVING && !steps(pulses))
      trip(&s,rx_clear() ? "inhibit" : "tx_inhibit");
    xQueueOverwrite(snapshots_,&d);
    if (xTaskGetTickCount()-start < pdMS_TO_TICKS(10))
      xTaskDelayUntil(&start,pdMS_TO_TICKS(10));
    else vTaskDelay(1);
  }
}

void RigSwitch::loop() {
  online_.store(api_online());
  if (now_ms()-published_ < 100) return;
  local_drive view{};
  if (snapshots_ && xQueueReceive(snapshots_,&view,0)==pdTRUE) {
    published_=now_ms();
    report_(view);
  }
}

void RigSwitch::report_(const local_drive &d) {
  const auto &s=d.motor;
  const char *p=position(&s);
  const char *actual = *p=='?' ? "Unknown" : (*p=='G' ? "GND" : p);
  if (!antenna_->has_state() || antenna_->current_option()!=actual) antenna_->publish_state(actual);
  float degrees = s.angle==INVALID ? NAN : s.angle*(360.f/static_cast<float>(TURN));
  if (!angle_->has_state() || std::isnan(degrees)!=std::isnan(angle_->state) ||
      std::fabs(degrees-angle_->state)>=0.15f) angle_->publish_state(degrees);
  const bool calibrated = !s.teaching && valid_cal(&s.cal,s.address);
  const char *next[]={"mark 1","mark 2","mark GND","mark 3","mark 4","save"};
  const char *cal = !storage_ok ? "storage error" : (s.teaching ? next[s.taught] :
                    (calibrated ? "saved" : "not calibrated"));
  const char *chip = !s.address ? "missing or ambiguous" : (s.address==0x36 ? "AS5600" : "MT6701");
  // USB commissioning is useful before Wi-Fi is provisioned. Keep logs sparse.
  if (now_ms()-logged_ >= 1000 && (logged_angle_ < 0 || s.angle < 0 ||
                                  abs(delta(s.angle, logged_angle_)) >= 8)) {
    if (logged_angle_ != s.angle)
      ESP_LOGI(TAG, "Encoder %s, angle %.1f deg, position %s, state %s", chip, degrees, actual, phase_name(&s));
    logged_angle_=s.angle;
    logged_=now_ms();
  }
  const char *fault = s.state==FAULT ? s.fault : (s.angle==INVALID ? "encoder" : "none");
  const char *values[]={actual,phase_name(&s),fault,chip,cal,d.result};
  for (size_t i=0; i<6; ++i)
    if (!text_[i]->has_state() || text_[i]->state!=values[i]) text_[i]->publish_state(values[i]);
  const bool bits[]={d.inhibited,s.permit,d.polarity!=0,calibrated};
  for (size_t i=0; i<4; ++i)
    if (!flags_[i]->has_state() || flags_[i]->state!=bits[i]) flags_[i]->publish_state(bits[i]);
}
}  // namespace esphome::rigswitch

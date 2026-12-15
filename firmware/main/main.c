#include "protocol.h"
#include <stdio.h>
#include <string.h>
#include "driver/usb_serial_jtag.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "nvs.h"
#include "nvs_flash.h"

static nvs_handle_t store;

bool drive_interlock(void) { return usb_serial_jtag_is_connected(); }

bool save(const calibration *cal) {
    return storage_ok && nvs_set_blob(store,"d4",cal,sizeof *cal)==ESP_OK &&
           nvs_commit(store)==ESP_OK;
}

bool send_reply(const char *text, int len) {
    return usb_serial_jtag_write_bytes(text,len,0)==len;
}

void app_main(void) {
    int addr = board_init();
    calibration saved = {0};
    size_t size = sizeof saved;
    storage_ok = nvs_flash_init()==ESP_OK &&
                 nvs_open("rigswitch",NVS_READWRITE,&store)==ESP_OK;
    bool loaded = storage_ok && nvs_get_blob(store,"d4",&saved,&size)==ESP_OK &&
                  size == sizeof saved;
    init(&state,addr,loaded ? &saved : NULL);
    usb_serial_jtag_driver_config_t usb = USB_SERIAL_JTAG_DRIVER_CONFIG_DEFAULT();
    usb.tx_buffer_size = 2048;
    ESP_ERROR_CHECK(usb_serial_jtag_driver_install(&usb));
    for (;;) {
        TickType_t start = xTaskGetTickCount();
        int angle = read_angle();
        bool ok = state.state != MOVING || driver_ok();
        sample in = {.angle=angle, .driver_ok=ok, .permit=permitted(),
                     .connected=usb_serial_jtag_is_connected(),
                     .now=(uint32_t)(esp_timer_get_time()/1000)};
        int count = tick(&state,in);
        if (state.state != MOVING) disable_motor();
        char data[64];
        receive(data,usb_serial_jtag_read_bytes(data,sizeof data,0));
        if (count && state.state == MOVING && !steps(count)) trip(&state,"inhibit");
        // No accumulated catch-up pulses after a long bus transaction.
        if (xTaskGetTickCount() - start < pdMS_TO_TICKS(10))
            xTaskDelayUntil(&start,pdMS_TO_TICKS(10));
        else vTaskDelay(1);
    }
}

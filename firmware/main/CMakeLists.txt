set(SHARED "../../esphome/components/rigswitch")
idf_component_register(SRCS "main.c" "protocol.c" "${SHARED}/control.c" "${SHARED}/board.c"
    INCLUDE_DIRS "." "${SHARED}"
    PRIV_REQUIRES esp_driver_i2c esp_driver_gpio esp_driver_spi
                  esp_driver_usb_serial_jtag esp_timer nvs_flash)

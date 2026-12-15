#include "board.h"
#include "driver/gpio.h"
#include "driver/i2c_master.h"
#include "driver/spi_master.h"
#include "driver/usb_serial_jtag.h"
#include "esp_rom_sys.h"

enum { ENN=0, STEP=1, DIR=2, CS=21, SDA=22, SCL=23, ALLOW_N=17,
       CLK=19, MISO=20, MOSI=18 };
static i2c_master_dev_handle_t sensor;
static spi_device_handle_t tmc;
static int address;

bool permitted(void) { return gpio_get_level(ALLOW_N) == 0; }
void disable_motor(void) { gpio_set_level(ENN,1); }

int board_init(void) {
    // External pull-ups on ENN and CS keep the driver off during reset.
    ESP_ERROR_CHECK(gpio_set_level(ENN,1));
    ESP_ERROR_CHECK(gpio_set_direction(ENN,GPIO_MODE_OUTPUT));
    disable_motor();
    ESP_ERROR_CHECK(gpio_set_direction(STEP,GPIO_MODE_OUTPUT));
    ESP_ERROR_CHECK(gpio_set_level(STEP,0));
    ESP_ERROR_CHECK(gpio_set_direction(DIR,GPIO_MODE_OUTPUT));
    ESP_ERROR_CHECK(gpio_set_direction(ALLOW_N,GPIO_MODE_INPUT));
    ESP_ERROR_CHECK(gpio_set_pull_mode(ALLOW_N,GPIO_PULLUP_ONLY));

    spi_bus_config_t spi = {.mosi_io_num=MOSI, .miso_io_num=MISO, .sclk_io_num=CLK,
                            .quadwp_io_num=-1, .quadhd_io_num=-1};
    spi_device_interface_config_t dev = {.clock_speed_hz=1000000, .mode=3,
                                         .spics_io_num=CS, .queue_size=1};
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST,&spi,SPI_DMA_DISABLED));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST,&dev,&tmc));
    i2c_master_bus_handle_t bus;
    i2c_master_bus_config_t cfg = {.i2c_port=I2C_NUM_0, .sda_io_num=SDA, .scl_io_num=SCL,
        .clk_source=I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt=7, .flags.enable_internal_pullup=true};
    ESP_ERROR_CHECK(i2c_new_master_bus(&cfg,&bus));
    const uint8_t candidates[] = {0x06,0x46,0x36};
    int found = 0;
    for (unsigned i=0; i<sizeof candidates; ++i) {
        if (i2c_master_probe(bus,candidates[i],12) == ESP_OK) {
            if (found) return 0; // ambiguous bus
            found = candidates[i];
        }
    }
    if (!found) return 0;
    i2c_device_config_t enc = {.dev_addr_length=I2C_ADDR_BIT_LEN_7,
                               .device_address=found, .scl_speed_hz=100000};
    ESP_ERROR_CHECK(i2c_master_bus_add_device(bus,&enc,&sensor));
    address = found;
    return found;
}

static bool read_reg(uint8_t reg, uint8_t *out, size_t len) {
    return i2c_master_transmit_receive(sensor,&reg,1,out,len,8) == ESP_OK;
}

int read_angle(void) {
    uint8_t data[2], status = 0;
    if (!sensor) return INVALID;
    if (address == 0x36) {
        if (!read_reg(0x0b,&status,1) || !read_reg(0x0c,data,2)) return INVALID;
    } else {
        if (!read_reg(3,data,1) || !read_reg(4,data+1,1)) return INVALID;
    }
    return decode_angle(address,data[0],data[1],status);
}

// TMC2130 SPI, mode 3, MSB first. Result arrives on the NEXT transaction.
static bool transfer(uint8_t reg, uint32_t value, uint32_t *result) {
    uint8_t tx[] = {reg,value>>24,value>>16,value>>8,value}, rx[5];
    spi_transaction_t io = {.length=40, .tx_buffer=tx, .rx_buffer=rx};
    if (spi_device_polling_transmit(tmc,&io) != ESP_OK) return false;
    if (result) *result = ((uint32_t)rx[1]<<24) | (rx[2]<<16) | (rx[3]<<8) | rx[4];
    return true;
}

static bool read_tmc(uint8_t reg, uint32_t *v) {
    return transfer(reg,0,NULL) && transfer(reg,0,v);
}

enum { GCONF=0, GSTAT=1, IOIN=4, IHOLD_IRUN=0x10, CHOPCONF=0x6c, DRV_STATUS=0x6f,
       WRITE=0x80, CHOP=(5<<24) | (1<<17) | (2<<15) | (4<<4) | 4 }; // 1/8, VSENSE=1

bool driver_ok(void) {
    uint32_t v;
    return read_tmc(IOIN,&v) && (v>>24)==0x11 &&
           read_tmc(GSTAT,&v) && !(v & 7) &&
           read_tmc(CHOPCONF,&v) && v==CHOP &&
           read_tmc(DRV_STATUS,&v) && !(v & 0x1e000000u);
}

bool prepare_motor(int direction) {
    disable_motor();
    uint32_t v;
    if (!read_tmc(IOIN,&v) || (v>>24)!=0x11 || !read_tmc(GSTAT,&v)) return false;
    // Internal reference, IHOLD=4 IRUN=12. Verify R110 shunts before fitting jumper.
    if (!transfer(WRITE|GCONF,0,NULL) ||
        !transfer(WRITE|IHOLD_IRUN,(4<<16)|(12<<8)|4,NULL) ||
        !transfer(WRITE|CHOPCONF,CHOP,NULL) || !driver_ok() ||
        !read_tmc(GCONF,&v) || v || !permitted() || !usb_serial_jtag_is_connected())
        return false;
    gpio_set_level(DIR,direction>0);
    gpio_set_level(ENN,0);
    return true;
}

bool steps(int count) {
    for (int i=0; i<count; ++i) {
        if (!permitted() || !usb_serial_jtag_is_connected()) {
            disable_motor();
            return false;
        }
        gpio_set_level(STEP,1);
        esp_rom_delay_us(5);
        gpio_set_level(STEP,0);
        if (i+1<count) esp_rom_delay_us(10000 / count - 5);
    }
    return true;
}

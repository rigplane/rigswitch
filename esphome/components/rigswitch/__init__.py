"""Single XIAO ESP32-C6 DELTA-4 actuator, with dedicated SPI and I2C buses."""
import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import binary_sensor, button, esp32, select, sensor, text_sensor
from esphome.components.esp32.const import VARIANT_ESP32C6
from esphome.const import CONF_ID

AUTO_LOAD = ["binary_sensor", "button", "select", "sensor", "text_sensor"]
DEPENDENCIES = ["esp32", "api", "wifi"]
CONFLICTS_WITH = ["i2c", "spi"]
ns = cg.esphome_ns.namespace("rigswitch")
Hub = ns.class_("RigSwitch", cg.Component)
Selector = ns.class_("Antenna", select.Select)
Command = ns.class_("CommandButton", button.Button)

COMMANDS = ("arm", "stop", "reset", "teach", "mark", "save")
TEXT = ("position", "state", "fault", "encoder", "calibration", "result")
FLAGS = ("tx_inhibit", "permit", "motor_enabled", "calibrated")
DIRECTIONS = {"disabled": 0, "increasing": 1, "decreasing": -1}
CONFIG_SCHEMA = cv.All(
    cv.Schema({
        cv.GenerateID(): cv.declare_id(Hub),
        cv.Optional("dir_high", default="disabled"): cv.enum(DIRECTIONS, lower=True),
        cv.Required("antenna"): select.select_schema(Selector),
        cv.Required("angle"): sensor.sensor_schema(sensor.Sensor, unit_of_measurement="°", accuracy_decimals=1),
        **{cv.Required(key): button.button_schema(Command) for key in COMMANDS},
        **{cv.Required(key): text_sensor.text_sensor_schema(text_sensor.TextSensor) for key in TEXT},
        **{cv.Required(key): binary_sensor.binary_sensor_schema(binary_sensor.BinarySensor) for key in FLAGS},
    }).extend(cv.COMPONENT_SCHEMA),
    esp32.only_on_variant(supported=[VARIANT_ESP32C6]),
)


async def to_code(config):
    for driver in ("esp_driver_i2c", "esp_driver_spi", "esp_driver_gpio", "nvs_flash"):
        esp32.include_builtin_idf_component(driver)
    hub = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(hub, config)
    cg.add(hub.set_direction(config["dir_high"]))
    target = await select.new_select(config["antenna"], hub, options=["1", "2", "GND", "3", "4", "Unknown"])
    cg.add(hub.set_antenna(target))
    cg.add(hub.set_angle(await sensor.new_sensor(config["angle"])))
    for key in COMMANDS:
        await button.new_button(config[key], hub, key)
    for index, key in enumerate(TEXT):
        cg.add(hub.set_text(index, await text_sensor.new_text_sensor(config[key])))
    for index, key in enumerate(FLAGS):
        cg.add(hub.set_flag(index, await binary_sensor.new_binary_sensor(config[key])))

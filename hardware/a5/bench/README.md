# A5.3 panel bring-up

Use [panel.yaml](panel.yaml) only with TCA9555PWR fitted at U4. A5.2 uses a PCF8575 at the same address. An ACK cannot identify the chip. Inspect the fitted part first. This standalone USB log test has no networking, calibration, position confirmation or motor control. Keep J3, J4 and RF disconnected. Check the 3.3 V rail and ENN before testing. The service USB port needs external board power.

## Register contract

[TI TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf), address 0x20. SDA is GPIO22, SCL is GPIO23. The panel uses the internal weak pull-ups. INT is unconnected. All numbers below are hexadecimal.

| Order | Register | Value | Purpose |
|---|---|---|---|
| 1 | 06 | FF | All keys and both spare pins are inputs |
| 2 | 03 | FF | Preload all LEDs off |
| 3 | 04, 05 | 00 each | Clear inversion |
| 4 | 07 | C0 | Enable only LED outputs P10–P15 |
| Poll | 00 | Read | Invert and mask with 3F. Bits 0–4 select keys 1–5 and bit 5 is CAL |
| Display | 03 | Inverted pressed mask | Sink current for pressed keys only |

The [test code](panel.h) checks direction and output latch readback, samples every 20 ms and requires two matching readings. Communication errors invalidate the reading and force reinitialization. A failed bus may leave an LED lit. Never use test LEDs to infer switch position. RUN_N depends on the external pull-up. Validate the waveform on a scope.

## Reproduce from this directory

```sh
c++ -std=c++17 -Wall -Wextra -Werror test_panel.cpp -o /tmp/rigswitch-panel-test
/tmp/rigswitch-panel-test
esphome config panel.yaml
esphome compile panel.yaml
```

ESPHome 2026.11.3, ESP-IDF 5.5.6, ESP32-C6, 4 MB. The host test covers all 64 masks, bounce, read failures, configuration failures, latch errors and a simulated expander reset. Compilation and simulation do not qualify the physical board.

On the bench, press each button and check its matching LED and USB log mask (01, 02, 04, 08, 10, 20). Release all keys and expect 00. Test simultaneous presses, independent resets and bus recovery. No step pulses should occur.

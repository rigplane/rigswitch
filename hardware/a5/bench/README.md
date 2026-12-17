# A5.8 panel bring-up

Use commit 06b9c01 for A5.7. Do not swap images across revisions. See [power testing](../POWER.md) for the separate Wi-Fi fixture.

Use the A5.5 files at commit 9152da6 for earlier C6 boards. These binaries target C3 only. Use [panel.yaml](panel.yaml) only with TCA9555PWR fitted at U4. A5.2 uses a PCF8575 at the same address. An ACK cannot identify the chip. Inspect the fitted part first. This standalone USB log test has no networking, calibration, position confirmation or motor control. Keep J3 and RF disconnected. Check the 3.3 V rail and ENN before testing. The service USB port needs external board power.

## Register contract

[TI TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf), address 0x20. SDA is GPIO4, SCL is GPIO8. A5.8 fits UMW C42420608. Use the TI link as a protocol reference only. Verify the internal pull-ups, reset state and all six inputs on the actual UMW part. INT is on GPIO5. Only the power fixture uses it. All numbers below are hexadecimal.

| Order | Register | Value | Purpose |
|---|---|---|---|
| 1 | 06 | FF | P00–05 keys, P06 DIAG and P07 spare, all inputs |
| 2 | 03 | FF | Preload all LEDs off |
| 3 | 04, 05 | 00 each | Clear inversion |
| 4 | 07 | C0 | Enable only LED outputs P10–P15 |
| Poll | 00 | Read | Invert and mask with 3F. Bits 0–4 select keys 1–5 and bit 5 is CAL |
| Display | 03 | Inverted pressed mask | Sink current for pressed keys only |

The [test code](panel.h) checks direction and output latch readback, samples every 20 ms and requires two matching readings. Communication errors invalidate the reading and force reinitialization. A failed bus may leave an LED lit. Never use test LEDs to infer switch position. ENN depends on the external pull-up. Validate the waveform on a scope.

## Reproduce from this directory

```sh
c++ -std=c++17 -Wall -Wextra -Werror test_panel.cpp -o /tmp/rigswitch-panel-test
/tmp/rigswitch-panel-test
esphome config panel.yaml
esphome compile panel.yaml
```

ESPHome 2026.11.3, ESP-IDF 5.5.6, ESP32-C3, 4 MB. The host test covers all 64 masks, bounce, read failures, configuration failures, latch errors and a simulated expander reset. Compilation and simulation do not qualify the physical board.

On the bench, press each button and check its matching LED and USB log mask (01, 02, 04, 08, 10, 20). Release all keys and expect 00. Test simultaneous presses, independent resets and bus recovery. No step pulses should occur.

## Station

[station.yaml](station.yaml) adds a motor-free functional test to the panel checks. The ESPHome target is the 4 MB ESP32-C3 on the A5.8 controller. There is no Wi-Fi or motion command. Use the [fixture](../fit/README.md), USB data and a current-limited 12 V supply at J1, centre positive. Keep J3 and RF disconnected throughout. Remove power before changing boards. Check for shorts and inspect J1 polarity, U3 soldering and U4 marking before applying power. USB alone cannot power this board.

Top side, measured in mm from the upper left datum of the board outline, X right, Y down. Verify 3V3 at TP4 first. Ground the probe at TP13. Observe ENN high and STEP low at power-up, reset and brownout with a scope. Check the motor rail separately using a suitable probe.

| Pad | Mark | Function | X | Y |
|---|---|---|---:|---:|
| TP11 | E | ENN, active low | 41.8 | 28.1 |
| TP12 | S | STEP | 39.3 | 28.1 |
| TP13 | G | Ground | 44.6 | 28.1 |
| TP14 | VM | Protected motor supply, **12 V nominal, never connect to a logic input** | 7.8 | 28.5 |

1. Start a fresh log with the board reset and keys released. Wait for link=1, key=0, released=0 and angle between 0 and 4095.
2. Rotate the exposed wheel slowly through a quarter turn. Check for smooth angle progression across the wrap. The test requires a peak displacement of at least 256 counts (22.5°) from the initial valid sample.
3. Press and release 1, 2, 3, 4, 5 and CAL individually, in order. Verify the matching LED by eye each time. Decimal masks are 1, 2, 4, 8, 16 and 32. Invalid samples or a wrong key reset the cycle.
4. Expect released=6 and electrical=1 with all keys released. This confirms the sampled digital sequence only. It cannot verify light output, analog voltages, contact closure in the RF switch, accuracy, winding current or motion under load. Log those checks separately.

The [TMC2209](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_Datasheet_rev1.09.pdf) uses address 0 and 115200 baud with GPIO7 TX and GPIO6 RX. Only IOIN (06) is requested. The test requires the request echo and three valid replies with CRC, version 21 hex, ENN high and MS1, MS2, STEP, SPREAD and DIR low. R13 holds ENN high. The [AS5600](https://www.mouser.com/pdfdocs/AMS_AS5600_Datasheet_EN.PDF) at 0x36 must report MD set, ML and MH clear. RAW ANGLE is read from 0x0C and 0x0D. The test never writes driver or sensor configuration or OTP.

~~~sh
c++ -std=c++17 -Wall -Wextra -Werror test_station.cpp -o /tmp/rigswitch-station-test
/tmp/rigswitch-station-test
esphome config station.yaml
esphome compile station.yaml
~~~

Record the board ID, revision, measured rails, scope checks, key/LED match, magnet result, elapsed hands-on time and any rework in a local log. Keep per-unit records out of Git. Repeat with known faults before relying on the station for incoming inspection.

### Record one unit locally

Pipe a fresh serial log into `python3 capture.py UNIT-ID > /tmp/UNIT-ID.json`. Use a unique ID per attempt. Reset the board and repeat the sequence for each attempt. The utility waits for an idle sample, tracks the six press/release events and requires three consecutive passing reports. A broken sequence, clock restart during the cycle or incomplete log exits with a failure record. Interrupting a stalled serial reader produces no valid record. Run `python3 test_capture.py` for synthetic log checks. The time reported by the script covers only the observed test. Time the entire assembly separately.

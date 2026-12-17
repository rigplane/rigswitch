# A5.8 R1 · standby and external power

**Engineering hold. Disconnect J3 and all RF equipment before applying power.** This is a non-motion bench experiment. It does not qualify battery operation. No motor current, RF contact position, runtime or Wi-Fi response time has been measured.

## Electrical changes from A5.7

The existing 66 × 63.6 mm outline and mounting pattern remain. The three added 0603 parts reuse existing BOM codes. The mechanical fixture and A5.7 R2 lid remain valid for a nominal fit check. Keep each PCB with its matching firmware.

| Function | A5.8 implementation | What to measure |
|---|---|---|
| Motor standby | GPIO10 to U3 STDBY, GPIO0 to ENN, R13 4.7 kΩ to 3V3 | ENN high on reset, STEP quiet, VCC_IO present, VREF and 5VOUT decay, current |
| Buttons | GPIO5 low-level wake from U4 INT, R2 10 kΩ pull-up | All six keys, held keys, bounce, changes on DIAG, stuck INT |
| DIAG | U4 P06 in place of direct GPIO10 | Input telemetry only. Expander latency precludes reliance on this as a real-time stop |
| Boot | GPIO2 DIR via R4 pull-up, GPIO8 SCL via R6 pull-up, GPIO9 BOOT | Normal boot and UART recovery with actual driver and I²C loads |
| VM | GPIO3 ADC1 CH3 via R29 100 kΩ, R30 10 kΩ and C29 100 nF | VM/11 after D7, nominal time constant 0.91 ms. Compare with meter at VM and J1 |
| Encoder | AS5600 remains powered. CONF low byte address 0x08, PM bits 1:0 | Read back LPM3 in standby and normal mode on wake. Preserve other bits. Never burn OTP |

J1 takes a centre-positive 5.5 × 2.1 mm plug. First test with a current-limited 12 V bench supply. A candidate portable source is an external, fused, protected, balanced 3S Li-ion pack with its own compatible external charger. The board has no cell management, charging path, battery bay or individual cell telemetry. USB-C is for service data. Do not charge through either board connector. Validate pack ratings, protection thresholds and loaded voltage before use. A pack disconnect is a last line of protection. Add a calibrated early warning and inhibit new moves at low voltage before field use.

## Run the fixture

1. Follow the [inspection and jack checks](REVIEW.md#j1-orientation), then run [station](bench/README.md#station) with the magnet fitted. Power off before changing wiring. Verify the RF equipment and J3 remain disconnected.
2. From bench, copy secrets.example.yaml to secrets.yaml locally. Set Wi-Fi credentials, a unique web password and a fresh base64 key from 32 random bytes for the encrypted native API. Keep the web test on an isolated trusted LAN. Use ESPHome 2026.11.3 with ESP-IDF. Run the host tests and compile [power.yaml](bench/power.yaml).

~~~sh
c++ -std=c++17 -Wall -Wextra -Werror test_power.cpp -o /tmp/rigswitch-power-test
/tmp/rigswitch-power-test
esphome config power.yaml
esphome compile power.yaml
~~~

3. Only after verifying the board revision and wiring, use the matching fixture image. Check the web page or Home Assistant for valid angle, VM and three verified IOIN replies. Panel LEDs default off. When enabled they mirror a pressed key for up to five seconds. They never certify antenna selection.
4. Scope ENN, STDBY, VREF and 5VOUT. Enable the bench standby switch. After five seconds without keys, the fixture captures the angle, reads CHOPCONF, clears TOFF and verifies the whole register with echo and CRC. It sets AS5600 LPM3, asserts STDBY, checks the pin levels and then lowers ENN. The settling guard is at least 10 ms, quantized by the 25 ms task. The cycle counter counts entries. The pin report alone cannot confirm internal standby.
5. Press any key or turn off the standby switch. ENN rises before STDBY falls. After at least 2 ms the fixture exits standby and restores the encoder. Three new IOIN replies precede the second angle measurement. The displayed change is the signed shortest difference, including any manual motion while asleep. It cannot capture a transient that returns to the same position. The board never issues STEP or moves back on its own.
6. Verify the five-second idle return, LED timeout and all six keys. Check missed short presses and press-to-UI latency. Interrupts wake the CPU, including on DIAG changes. The loop reads the expander on low INT with a one-second fallback. A DIAG change alone does not request motor wake. Compare USB disconnected and connected. Confirm sleep residency and API reconnect after Wi-Fi loss. Automatic light sleep and Wi-Fi LIGHT are requests. Actual sleep depends on locks, timers, traffic and the access point.
7. On lost magnet, bus faults or failed readback, stop the test, inspect ENN and power off. A latched fault requires reset. With no motor fitted, repeat cold start, brownout, reset during standby, stuck bus, download mode and OTA interruption. Verify boot strap levels before and after reset.

## Release gates

- The [TMC2209 data sheet §3.6](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_Datasheet_rev1.09.pdf#page=15) requires low ENN and VREF in standby and active VCC_IO. R11/R12 derive VREF from 5VOUT. C9 and C11 must discharge passively. The timing guard does not prove this. Measure the transition and leakage. If VREF remains elevated, revise the discharge circuit before allowing a motor. R13 alone draws about 0.70 mA from 3V3 while ENN is low.
- On wake the driver loses its settings. Before any future motion, restore and verify current, microsteps, chopper settings and phase strategy with ENN high. Validate the magnet and calibrated detent. If position is uncertain, report unknown and require explicit operator action with RF off. The bench profile does not configure a run current. No automatic recovery motion or transmission interlock is provided.
- Emulate 9.0, 10.8, 12.0, 12.6 and 13.8 V at J1 on the bench. The low point is a test stimulus, not a suggested pack cutoff. Check input surge, 3V3, telemetry error, diode drop and reset margin at each point. Log power at the source with Wi-Fi associated, weak signal, reconnection, API traffic, page open/closed and LEDs off/on. Test loaded operation separately after motion qualification.
- Example budget only. Assume 30 Wh usable, 30 days and 30 moves per day drawing 5 W for one second each. Allow 1 Wh/day total, subtract 0.0417 Wh/day for moves and divide by 23.9917 h. This leaves **39.94 mW** average for all other loads at the pack, about 3.70 mA at 10.8 V. Include BMS losses and retries. Use measured watt-hours and actual motion duty before promising runtime.

References include [ESP32-C3 boot straps](https://documentation.espressif.com/esp32-c3-wroom-02_datasheet_en.pdf), [ESP-IDF sleep](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-reference/system/sleep_modes.html) and [AS5600 register definitions](https://www.mouser.com/pdfdocs/AMS_AS5600_Datasheet_EN.PDF).

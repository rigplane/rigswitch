# A5.6 engineering review

16 December 2026 · **Prototype only.** KiCad passed the enabled rules. On A5.4 only, JLCPCB matched 33/33 codes for 5, 10 and 20 assemblies. No order or physical test.

## USB routing

The main B.Cu section runs 11.9 mm at 0.26 mm width and 0.24 mm gap over a local ground region on In2.Cu. F.Cu references In1.Cu. The top pair after R18/R19 uses 0.20 mm traces with variable separation and a longer escape to the new module. Review this section separately. The two signal transitions have nearby ground stitches. Total routed segment mismatch is 0.024 mm, excluding package delay. Check [Espressif layout guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html).

[Optional odd-mode estimate](usb_impedance.py) uses NumPy and SciPy with a 5 µm grid, 35 µm copper, 180 µm dielectric, Dk 4.4, 210 µm lateral spacing to ground and mask Dk 3.6. This gives 90.8 Ω differential on a uniform section. The model excludes launches, vias and variations along the route. Confirm actual stack and etching with JLCPCB. The A5.4 quote does not include controlled impedance. Test enumeration in both orientations, disconnect, bus leakage and repeated flashing.

## UART0 recovery

Power from J1 with the motor disconnected. Use a **3.3 V logic** USB-to-UART adapter with no VCC connection. Connect adapter TX to TP8 (GPIO20 RX), RX to TP9 (GPIO21 TX) and ground to TP10. Ground TP3 BOOT, pulse TP2 RESET low, then release BOOT. Verify ROM communication and reset to normal boot. TP5 marked MR belongs to the motor UART.

## Regulator

R27/R28 = 100 kΩ / 22 kΩ, C28 = 47 pF C0G across R27. First-order divider zero and pole near 33.9 and 187.8 kHz. The [TPS54302 reference](https://www.ti.com/lit/ds/symlink/tps54302.pdf) uses 22.1 kΩ and 6.8 µH. This design retains 10 µH and 2 × 22 µF nominal. Check effective capacitance, startup, ripple, load steps and loop margin with Wi-Fi and motor transients. Component selection alone does not establish stability.

## J1 orientation

[Same Sky PJ-102A](https://www.sameskydevices.com/product/resource/pj-102a.pdf), sheet 2. Bottom 180°, opening toward the same edge as J2. In top-view coordinates the front is at x = −1 mm. In the mirrored underside preview this points right. Pin 1 (12.7, 19.8) centre positive feeds F1 then D7. Pin 2 (6.7, 19.8) sleeve to GND. Pin 3 (9.7, 15.1) switched terminal unused. Plated slots 1 × 2, 1 × 2 and 2 × 1 mm. JLC shows only a marker. Request a manual orientation check and verify with a plug before first power.

## RF and assembly
- **RF coexistence.** The module antenna sits above a cutout. The enclosure cannot guarantee 15 mm clear space in every direction. Check with the lid, motor, actual coax cables and each metal switch. Consider relocating the module if necessary. Include receiver noise comparisons with logic off, idle, Wi-Fi active and motor moving. Test link loss with motion disabled.
- Confirm J3 keying, clearance, manual solder and four U3 filled and capped thermal vias. Check actual actuator height and LED visibility.

## Why retain two sides

The underside carries 12 parts including U1 and both external ports. U1 on the bottom gives 44.8 − 42.03 − 1.75 = 1.02 mm between magnet and package. On top, the board surface alone is 44.8 + 1.6 − 42.03 = 4.37 mm above the magnet, before accounting for die depth. The [AS5600 data sheet](https://s3.amazonaws.com/snapeda/datasheet/AS5600_Ams_AG.pdf) gives 0.5–3 mm as a typical magnet-dependent gap. Moving this sensor needs mechanical redesign and field measurements. Moving all components to the bottom would instead require different buttons and light paths. No single-sided quote is claimed.

## First article tests

- Inspect the unpowered assembly. Start at 12 V with current limiting, J3 unplugged and RF disconnected. Scope 3V3 and ENN. Check UART0 and USB independently.
- Use the [panel diagnostic](bench/README.md) for U4 only. Check AS5600 MD asserted, ML and MH clear, repeatable detent readings and no mechanical contact with the 3.98 × 1.98 mm diametric magnet throughout travel. Compare with motor coils energized and disabled. Check actual switch continuity independently with no RF.
- Verify ENN remains high and STEP idle during boot, reset, flash, brownout and fault handling. The board has no station input. Keep RF off throughout switching and settling.
- With the gear train disconnected, validate driver readback, current, VM overshoot and temperature, then measure torque against each switch. Use the [harness and motor checks](MOTORS.md). Repeat in the closed case. Record faults, torque margin, shaft angle, settling and radio noise before any release.

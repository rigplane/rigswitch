# A5.8 engineering review

17 December 2026 · **Prototype only.** KiCad passed the enabled rules. On A5.4 only, JLCPCB matched 33/33 codes for 5, 10 and 20 assemblies. No order or physical test.

## USB routing

The main B.Cu section runs 11.9 mm at 0.26 mm width and 0.24 mm gap over a local ground region on In2.Cu. F.Cu references In1.Cu. The top pair after R18/R19 uses 0.20 mm traces with variable separation and a longer escape to the new module. Review this section separately. The two signal transitions have nearby ground stitches. Total routed segment mismatch is 0.024 mm, excluding package delay. Check [Espressif layout guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html).

[Optional odd-mode estimate](usb_impedance.py) uses NumPy and SciPy with a 5 µm grid, 35 µm copper, 180 µm dielectric, Dk 4.4, 210 µm lateral spacing to ground and mask Dk 3.6. This older example gives 90.8 Ω differential on a uniform section. For the retained stack, use the 210 µm row (210.4 µm rounded to the grid). With the same assumed Dk the local estimate is 95.41 Ω for 210 µm side clearance and 97.96 Ω at 500 µm. The model excludes launches, vias and variations along the route. Confirm actual stack and etching with JLCPCB. No controlled impedance service is assumed for A5.8. Test enumeration in both orientations, disconnect, bus leakage and repeated flashing.

## UART0 recovery

Power from J1 with the motor disconnected. Use a **3.3 V logic** USB-to-UART adapter with no VCC connection. Connect adapter TX to TP8 (GPIO20 RX), RX to TP9 (GPIO21 TX) and ground to TP10. Ground TP3 BOOT, pulse TP2 RESET low, then release BOOT. Verify ROM communication and reset to normal boot. TP5 marked MR belongs to the motor UART.

## Regulator

R27/R28 = 100 kΩ / 22 kΩ, C28 = 47 pF C0G across R27. First-order divider zero and pole near 33.9 and 187.8 kHz. The [TPS54302 reference](https://www.ti.com/lit/ds/symlink/tps54302.pdf) uses 22.1 kΩ and 6.8 µH. This design retains 10 µH and 2 × 22 µF nominal. Check effective capacitance, startup, ripple, load steps and loop margin with Wi-Fi and motor transients. Component selection alone does not establish stability.

## J1 orientation

[XUNPU DC-005-A200 drawing](https://datasheet.lcsc.com/datasheet/pdf/0f7696801952c83720863317845467ef.pdf?productCode=C720557) and [EasyEDA C720557 symbol and footprint](https://easyeda.com/api/products/C720557/components?version=6.4.19.5) checked against the A5.8 copper and plated drill file. The jack sits on the bottom. Its opening faces the USB edge, to the right in a mirrored bottom view. Coordinates below use the board top view, x right and y down. Dimensions are in mm.

| XUNPU circuit terminal | EasyEDA and KiCad pad | Centre (x, y) | Function with plug inserted |
|---|---|---|---|
| 4 | 1 | 12.8, 19.8 | Centre positive, RAW to F1 then D7 |
| 2 | 2 | 6.6, 19.8 | Sleeve to GND |
| 3 | 3 | 10.1, 15.1 | Normally closed sleeve switch, isolated on PCB |

The centre pin is callout 5 in the mechanical parts list. Its electrical termination is 4. The two numbers describe different features. The recommended layout gives 13.80, 7.60 and 11.10 from the mouth at x = −1. The side contact is offset 4.70 toward the top on this face. Slots measure 0.8 × 3, 0.8 × 3 and 3 × 0.8. With pad 2 as reference, the library centre offsets differ from the drawing by at most 0.05 per axis. The board follows the manufacturer's recommended pattern. Verify post-plating slot clearance on the first sample.

Before powering, use a disconnected 5.5 × 2.1 plug with accessible leads and check continuity on the loose part. Without the plug, 2 and 3 should be closed. With it inserted, 2 and 3 should open. Check sleeve to 2, centre to 1, and isolation of centre from sleeve. On the unpowered assembly recheck sleeve to board ground and centre to the input side of F1. Hold a failed sample for review.

## Assembly sequence

Requested sequence for the factory, pending written acceptance. The placement file alone cannot enforce oven order.

1. Reflow the 12 bottom SMT placements first. Leave C12, J1 and J3 out.
2. Reflow all 59 top placements second. Fit U2 in this pass only. [ESP32-C3-WROOM-02 datasheet, section 12.3](https://documentation.espressif.com/esp32-c3-wroom-02_datasheet_en.pdf#page=39) specifies a single reflow for the module. Confirm the specified 235–250 °C peak with the assembler. Avoid a further oven cycle.
3. Insert and hand solder the three bottom through-hole parts after both SMT passes. Inspect the barrel opening, J3 key, C12 positive to VM, lead trim and solder fill.
4. Confirm the process order on the assembly traveler before authorizing a build. If the factory proposes a different sequence, verify U2 exposure and the manual parts again.

## RF and assembly
- **RF coexistence.** The module antenna sits above a cutout. The enclosure cannot guarantee 15 mm clear space in every direction. Check with the lid, motor, actual coax cables and each metal switch. Consider relocating the module if necessary. Include receiver noise comparisons with logic off, idle, Wi-Fi active and motor moving. Test link loss with motion disabled.
- Confirm J3 keying, clearance, manual solder and four U3 filled and capped thermal vias. Check actual actuator height and LED visibility.

## Why retain two sides

The underside carries 15 parts including U1 and both external ports. U1 on the bottom gives 44.8 − 42.03 − 1.75 = 1.02 mm between magnet and package. On top, the board surface alone is 44.8 + 1.6 − 42.03 = 4.37 mm above the magnet, before accounting for die depth. The [AS5600 data sheet](https://s3.amazonaws.com/snapeda/datasheet/AS5600_Ams_AG.pdf) gives 0.5–3 mm as a typical magnet-dependent gap. Moving this sensor needs mechanical redesign and field measurements. Moving all components to the bottom would instead require different buttons and light paths. No single-sided quote is claimed.

## First article tests

Follow the [A5.8 standby and strap checks](POWER.md) before connecting any motor.

- Inspect the unpowered assembly. Start at 12 V with current limiting, J3 unplugged and RF disconnected. Scope 3V3 and ENN. Check UART0 and USB independently.
- Use the [panel diagnostic](bench/README.md) for U4 only. Check AS5600 MD asserted, ML and MH clear, repeatable detent readings and no mechanical contact with the 3.98 × 1.98 mm diametric magnet throughout travel. Compare with motor coils energized and disabled. Check actual switch continuity independently with no RF.
- Verify ENN remains high and STEP idle during boot, reset, flash, brownout and fault handling. The board has no station input. Keep RF off throughout switching and settling.
- With the gear train disconnected, validate driver readback, current, VM overshoot and temperature, then measure torque against each switch. Use the [harness and motor checks](MOTORS.md). Repeat in the closed case. Record faults, torque margin, shaft angle, settling and radio noise before any release.

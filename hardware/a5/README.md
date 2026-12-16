# RigSwitch A5.3 controller

**Engineering sample · 16 December 2026 · Hold fabrication.** The A5 housing study defines the interface. This board has no bench results. The existing XIAO / TMC2130 firmware cannot drive A5. Keep the radio disconnected and J4 open during bring-up.

**A5.3 reduces drill and assembly costs. The panel protocol has changed.** See the [fabrication review](DFM.md) for the changes, panel sizes and open issues. Use the [motor drawings, cable map and current calculations](MOTORS.md) for J3. The 36 BOM lines cover 89 board placements. A motor, mating plugs, crimp contacts and cable are separate purchases.

Open [RigSwitch.kicad_pro](RigSwitch.kicad_pro) in KiCad 10. The schematic and board include project-local component definitions. They are board-specific, including pad numbering on the combined USB contacts. Use the supplied libraries when editing. The layout has no vendor STEP models.

See [risks and first article checks](REVIEW.md) before committing to a batch.

## Board and mechanical interface

66.0 × 63.6 × 1.6 mm FR-4, **ENIG**, four layers, nominal outer copper 1 oz. F.Cu signals and ground, In1.Cu ground, In2.Cu 3.3 V, B.Cu signals and ground. Minimum specified clearance and track width 0.15 mm, vias 0.60/0.30 mm. Ask JLC to verify its actual stackup before release. Two-sided assembly. Refill zones before plotting.

All coordinates below use the top view, millimetres from the upper left, with Y increasing downwards. The connector faces point left. The switch axis is (46, 31.8). The A5 housing uses (X, Y) = (x − 46, 31.8 − y).

| Feature | Location or requirement |
|---|---|
| Mounts | Ø3.5 NPTH, (8.5, 9.3), (8.5, 54.3), (62, 4.4), (62, 59.2) |
| SW1–SW5 | x = 8, 20, 32, 44, 56 and y = 32.8. Unused positions are a firmware and overlay choice |
| SW6 | CAL at (56, 49.8) |
| D1–D6 | 5.7 mm below each key. Provide six light windows or light pipes in the **next lid**. Existing A5 lacks these windows. Confirm 7 mm overall switch height, actual actuator travel and finger access |
| U1 | Bottom, centred on shaft. Underside Z 44.8, magnet top Z 42.03, nominal gap about 1.02 mm with a 1.75 mm body. Check the actual diametrically magnetized 3.98 × 1.98 mm magnet, runout and field over full travel |
| J1, J2 | Bottom, nominal nose x = −1, y = 19.8 and 44.85. USB shifted 0.05 mm from gauge centre. Test real plugs against recess depth |
| U2 | Rear antenna over 24.8 × 6.6 mm edge cutout. Preserve the copper keepout. Nearby metal and side clearances fall short of the full 15 mm isolation target. Check antenna performance assembled |
| J3, J4 | Bottom, nominal 2.50 mm pitch per catalog despite the MPN. Verify drawing, mating direction, lead clearance, cable route and strain relief before ordering |

The fit check used simplified envelopes for the A5 lid, posts, base and parts. It excludes cable bends, key tolerances, solder fillets and a moving gearbox. A5 is a common controller. The CX-5 adapter and its balance still need a physical test.

## Electrical interface

* **J1** is a centre-positive PJ-102A. Use a regulated 12 V source for first power. The intended station range is 12–13.8 V. F1 is a 2 A hold PTC. D7 blocks reverse input. D8 clamps transients on VM. Check the 35 V bulk capacitor, TVS margin and motor regeneration at the connector. This is not an automotive load-dump design.
* **U5** TPS54302, internal EN pull-up, nominal 0.596 × (1 + 10000 / 2200) = 3.305 V. Confirm startup and transient response under radio load. Verify input capacitor DC bias and switching loop on the first sample.
* **J2** self-powered USB-C service data, 5.1k Rd on each CC. VBUS only goes to the ESD circuit and C16. Apply DC to program. The board lacks VBUS sensing. Check attach and detach behavior, powered-off leakage and USB D+/D− impedance and skew before release. The pair is not impedance-qualified. TP1…TP7 are GND, RESET, BOOT, 3V3, TMC_RX, SCL and SDA. For recovery ground BOOT while pulsing RESET low, then release BOOT.
* **J3** pins 1–4 are B1, B2, A1, A2. Each pair is one winding. Never change motor wiring while energized. U3 uses external 0.1 Ω shunts and a nominal 0.83 V analog reference. With the 0.325 V sense range and full current scale the estimate is about 0.64 A RMS per phase. Check VREF, actual current, shunt return paths, EP solder coverage and temperature. Start with reduced UART current and an unloaded shaft.
* **J4** is now a three-position header. Pad 1 RX_EXT closes to pad 2 GND in receive. Pad 3 EN_EXT needs a separate local contact to pad 2. Fit isolated, normally open dry contacts only. D9/D10, 1 kΩ series resistors, 10 kΩ pull-ups, 1 nF filters and U9/U10 Schmitt buffers condition the signals. At 3.3 V the nominal closed level is 0.30 V. Open and close time constants are 10 and 0.91 µs. Allow additional time for contact bounce, driver disable and mechanical settling. Do not drive these inputs with keying voltage.
* **Permission logic** U7/U8 implement ENN = RUN_N OR RX_OK_N OR ALLOW_N. Only both closed contacts and RUN_N low may enable motion. R4 and R13 pull up RUN_N and ENN. R7/R29 limit monitor contention to about 0.70 mA at 3.3 V. Use plain GPIO inputs. Verify all eight combinations, resets, power ramps, brownouts, a disconnected harness and inadvertent monitor output mode with no motor. Check ENN with a scope. This circuit cannot prevent the transmitter from keying. Provide independent TX inhibition throughout movement and while position is unknown. Never switch under RF.
* **Panel** [TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf) at 0x20. P00–P05 read active-low keys 1–5 and CAL. P10–P15 sink the corresponding red LEDs. Read [panel bring-up](bench/README.md) before powering U4. A5.2 used different commands at the same address. AS5600 at 0x36, DIR low, PGO open, no OTP programming. Check MD, ML and MH before accepting position. A board reading the shaft angle does not prove RF contact continuity.

| ESP32-C6-WROOM-1-N4 GPIO | Use |
|---|---|
| 0, 1, 2 | RUN_N, STEP, DIR |
| 8, 9 | Strap high and BOOT |
| 12, 13 | USB D−, D+ |
| 3, 17 | RX_MON, EN_MON through separate 4.7 kΩ resistors. GPIO16 (TXD0) disconnected |
| 18, 20, 21 | TX through 1k, RX on PDN_UART, DIAG |
| 22, 23 | SDA, SCL |

A5 firmware must replace SPI with addressed TMC2226 single-wire UART (MS1/2 low, address 0), check CRC and IFCNT, configure current scaling and microsteps explicitly, and refuse motion without driver feedback. Implement debounce, the position map for each adapter, calibration confirmation and travel limits. Preserve disabled-by-default motion. Do not flash the prototype driver configuration.

## Power and fabrication changes

C7 is 22 nF / 50 V across CPO–CPI. C8 remains 100 nF from VCP to VM. C12 is 100 µF / 35 V with pad 1 positive. C22 and C23 add 10 µF / 50 V nominal by the bridge. Verify effective capacitance under bias. A 1.05 mm B.Cu supply trunk uses paired vias with short narrower local connections. Check VM transients at both VS pins and sense return error under load.

U3 uses six 0.30 mm ground drills in the exposed pad with eight stencil apertures. **Specify epoxy-filled, planarized and copper-capped via-in-pad (VIPPO), four layers and ENIG.** Obtain explicit factory confirmation. Tenting alone cannot substitute for a filled and capped pad. Check stencil coverage, solder voiding and temperature on a sample. If this process is unavailable, redesign the thermal path before release.

### Post-review drawing checks

- [Megastar XH drawing](https://datasheet.lcsc.com/datasheet/pdf/b6485336b632e2154edb645863f2dabe.pdf?productCode=C7429634) covers both parts. Despite the 2.54 in the name the specified pitch is 2.50 mm. Pin spans are 7.50 and 5.00 mm. Board drill 1.00 mm is at the top of the recommended 0.90 +0.10/−0.00 mm range. Check finished-hole tolerance with the fab and physically test the keyed plugs.
- [C12 RVE drawing](https://datasheet.lcsc.com/datasheet/pdf/2a2e14abd3666289f90d1a942d658f0c.pdf?productCode=C2836437), pp. 2, 5–6. Body Ø6.3 × 7.7 mm, base 6.6 mm, terminal span 7.2 mm, inner gap 2.1 mm. Board pads span 8.2 mm with 1.4 mm inner gap. The nominal leads fit. Confirm paste and bottom polarity with the assembler.
- R7 and R29 are at the buffers. Routed RX_OK_N and ALLOW_N spans total 3.86 and 9.06 mm respectively, excluding via barrels. A ground short can still imitate a valid contact. An open pull-up leaves an undefined input. These are functional inhibits only.
- A separate lid study uses Ø2.4 mm light apertures at D1–D6. Check visibility, key access, harness clearance and strain relief before freezing the enclosure.

## Sourcing and release checks

[BOM](BOM.csv) and [CPL](CPL.csv) are review inputs. [THT](THT.csv) lists the three through-hole placements already in the BOM. Request factory manual welding for those or explicitly omit them from the assembly job. No DNP components. H1–H4 and TP1–TP7 are fabricated features. [Sourcing](sourcing.csv) records the public JLCPCB catalog snapshot of 2026-12-16. Stock is the overseasStockCount field, not reserved stock. Preorder minimum and minimum fit are separate catalog fields. Actual chargeable quantities, attrition, availability and manual assembly depend on the quote.

| Supply risk | Decision |
|---|---|
| AS5600-ASOT C499458, 25 observed | Recheck before ordering. All 20 sensors matched in the largest draft. [AS5600-ASOM C79815](https://jlcpcb.com/partdetail/C79815) is another reel size, zero observed. [Infineon AS5600-ASOM-SOIC8](https://www.digikey.com/en/products/detail/infineon-technologies/AS5600-ASOM-SOIC8/29758430) is a procurement candidate. Confirm traceability and package before consignment. Both rely on the same sensor family |
| TCA9555PWR C465732, 16264 | [TI PW package](https://www.ti.com/product/TCA9555). Do not substitute a PCF8575 or a bare TCA9535 without input pull-ups |
| ESP32-C6-WROOM-1-N4 C6034714, 547 | Compare the N8 version only after checking module dimensions, flash configuration and approved antenna |
| TMC2226-SA-T C705366, 7136 | Prefer the integrated UART driver to C328952 at 10. Compare the same HTSSOP device in tube packaging through [Mouser](https://www.mouser.com/en/ProductDetail/Analog-Devices-Maxim-Integrated/TMC2226-SA). TMC2209 is a different land pattern |
| SW1–SW6 C2837533, 199406 | Standard six millimetre SMT keys and discrete LEDs avoid the four remaining HOOYA illuminated keys. Qualify the exact pin pairs, travel and pad dimensions before accepting an alternative |

Use identical voltage, temperature, dielectric, bias performance, power ratings and packages when substituting passives. No alternate is approved by stock count alone. Verify product status and PCNs again at release. The [JLC placement review](DFM.md#jlc-placement-review) used the A5.3 BOM, CPL and Gerbers together. Do not mix revisions. No parts have been reserved or ordered.

1. Compare vendor drawings to the local footprints, especially pin 1, shell slots, connector pegs, HTSSOP EP, WROOM ground matrix and switch contact pairs. Check every rotation and bottom-side flip in JLC placement preview. Use the generated JLC-specific CPL. Direct KiCad placement exports omit the library corrections. Confirm the manual J1 orientation separately.
2. Review thermal conduction, USB routing, Wi-Fi clearance and motor return paths. Fit a physical gauge with plugs and the mating cable harness. Review the independent transmitter interlock.
3. With no RF, no motor and J4 open, inspect power rails for shorts. Bring up on a current-limited 12 V supply. Measure 3V3, reset, VREF, ENN and USB. Confirm I²C identities, all six LEDs, keys and full magnetic travel.
4. Test all inhibit combinations, disconnects and controller brownouts. Verify UART communication and motor current with the gearbox disconnected. Monitor heat, lost steps, RF noise and drift before testing detents. Commission each adapter separately.

## Source and verification

Python 3.10+ standard library. KiCad CLI 10.0.9 was used for review. Run from this folder.

```sh
python3 generate.py
./verify.sh
```

Generation overwrites the KiCad sources. Preserve manual edits before running it. The authoritative inputs are [design.py](design.py), [outline.json](outline.json), [silk.py](silk.py), [oshw.json](oshw.json) and [copper.txt](copper.txt). Copper rows use decimillimetre XY integers with layer 0 for top, 1 for bottom, v for through via and track width in millimetres. The generator adds planes, ground stitching, library footprints and the schematic. Reroute after changing placement. Verification alone does not regenerate the CAD sources. It refreshes assembly tables and writes review exports under build. The editable PCB needs a zone refill on first load.

Reference drawings and data sheets are linked by component in the sourcing sheet. Also see [Espressif layout](https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32c6/pcb-layout-design.html), [TMC2226](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2226_datasheet_rev1.09.pdf), [TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf), [TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf) and [Kinghelm switch](https://www.kinghelm.net/productDetail/12240242).

Hardware source under [CERN-OHL-S-2.0](../../LICENSE).

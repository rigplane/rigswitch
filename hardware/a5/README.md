# RigSwitch A5.0 controller

**Engineering sample · 16 December 2026 · Hold fabrication.** The A5 housing study defines the interface. This board has no bench results. The existing XIAO / TMC2130 firmware cannot drive A5. Keep the radio disconnected and J4 open during bring-up.

Open [RigSwitch.kicad_pro](RigSwitch.kicad_pro) in KiCad 10. The schematic and board include project-local component definitions. They are board-specific, including pad numbering on the combined USB contacts. Use the supplied libraries when editing. The layout has no vendor STEP models.

## Board and mechanical interface

66.0 × 63.6 × 1.6 mm FR-4, **ENIG**, four layers, nominal outer copper 1 oz. F.Cu signals and ground, In1.Cu ground, In2.Cu 3.3 V, B.Cu signals and ground. Minimum specified clearance and track width 0.15 mm, vias 0.55/0.25 mm. Ask JLC to verify its actual stackup before release. Two-sided assembly. Refill zones before plotting.

All coordinates below use the top view, millimetres from the upper left, with Y increasing downwards. The connector faces point left. The switch axis is (46, 31.8). The A5 housing uses (X, Y) = (x − 46, 31.8 − y).

| Feature | Location or requirement |
|---|---|
| Mounts | Ø3.5 NPTH, (8.5, 9.3), (8.5, 54.3), (62, 4.4), (62, 59.2) |
| SW1–SW5 | x = 8, 20, 32, 44, 56 and y = 32.8. Unused positions are a firmware and overlay choice |
| SW6 | CAL at (56, 49.8) |
| D1–D6 | 5.7 mm below each key. Provide six light windows or light pipes in the **next lid**. Existing A5 lacks these windows. Confirm 7 mm actuator travel and finger access |
| U1 | Bottom, centred on shaft. Underside Z 44.8, magnet top Z 42.03, nominal gap about 1.02 mm with a 1.75 mm body. Check the actual diametrically magnetized 3.98 × 1.98 mm magnet, runout and field over full travel |
| J1, J2 | Bottom, nominal nose x = −1, y = 19.8 and 44.85. USB shifted 0.05 mm from gauge centre. Test real plugs against recess depth |
| U2 | Rear antenna over 24.8 × 6.6 mm edge cutout. Preserve the copper keepout. Nearby metal and side clearances fall short of the full 15 mm isolation target. Check antenna performance assembled |
| J3, J4 | Bottom, nominal 2.50 mm pitch per catalog despite the MPN. Verify drawing, mating direction, lead clearance, cable route and strain relief before ordering |

The fit check used simplified envelopes for the A5 lid, posts, base and parts. It excludes cable bends, key tolerances, solder fillets and a moving gearbox. A5 is a common controller. The CX-5 adapter and its balance still need a physical test.

## Electrical interface

* **J1** is a centre-positive PJ-102A. Use a regulated 12 V source for first power. The intended station range is 12–13.8 V. F1 is a 2 A hold PTC. D7 blocks reverse input. D8 clamps transients on VM. Check the 25 V bulk capacitor, TVS margin and motor regeneration at the connector. This is not an automotive load-dump design.
* **U5** TPS54302, internal EN pull-up, nominal 0.596 × (1 + 1500 / 330) = 3.305 V. Confirm startup and transient response under radio load. Verify input capacitor DC bias and switching loop on the first sample.
* **J2** self-powered USB-C service data, 5.1k Rd on each CC. VBUS only goes to the ESD circuit and C16. Apply DC to program. The board lacks VBUS sensing. Check attach and detach behavior, powered-off leakage and USB D+/D− impedance and skew before release. The pair is not impedance-qualified. TP1…TP7 are GND, RESET, BOOT, 3V3, TMC_RX, SCL and SDA. For recovery ground BOOT while pulsing RESET low, then release BOOT.
* **J3** pins 1–4 are B1, B2, A1, A2. Each pair is one winding. Never change motor wiring while energized. U3 uses external 0.1 Ω shunts and a nominal 0.83 V analog reference. With the 0.325 V sense range and full current scale the estimate is about 0.64 A RMS per phase. Check VREF, actual current, shunt return paths, EP solder coverage and temperature. Start with reduced UART current and an unloaded shaft.
* **J4** pins 1–4 are RX_OK_N, GND, ALLOW_N, GND. Use only isolated dry contacts. A normally open RX contact closes in receive. A separate local enable link closes pins 3 and 4. U7/U8 implement ENN = RUN_N OR RX_OK_N OR ALLOW_N. Each input has a pull-up. GPIO16 monitors RX through 1k due to UART boot output. Verify pin states during power ramps, flashing and resets. The two inputs only inhibit the drive. The radio still needs an independent TX inhibit when moving or when the position is unknown. Never switch under RF.
* **Panel** PCF8575 at 0x20. P00–P05 read active-low keys 1–5 and CAL. P10–P15 sink the corresponding red LEDs. Write ones to key and unused bits and start at 0xffff. AS5600 at 0x36, DIR low, PGO open, no OTP programming. Check MD, ML and MH before accepting position. A board reading the shaft angle does not prove RF contact continuity.

| ESP32-C6-WROOM-1-N4 GPIO | Use |
|---|---|
| 0, 1, 2 | RUN_N, STEP, DIR |
| 8, 9 | Strap high and BOOT |
| 12, 13 | USB D−, D+ |
| 16, 17 | RX_MON, ALLOW_N |
| 18, 20, 21 | TX through 1k, RX on PDN_UART, DIAG |
| 22, 23 | SDA, SCL |

A5 firmware must replace SPI with addressed TMC2226 single-wire UART (MS1/2 low, address 0), check CRC and IFCNT, configure current scaling and microsteps explicitly, and refuse motion without driver feedback. Implement debounce, the position map for each adapter, calibration confirmation and travel limits. Preserve disabled-by-default motion. Do not flash the prototype driver configuration.

## Sourcing and release checks

[BOM](BOM.csv) and [CPL](CPL.csv) are review inputs. [THT](THT.csv) lists the three through-hole placements already in the BOM. Request factory manual welding for those or explicitly omit them from the assembly job. No DNP components. H1–H4 and TP1–TP7 are fabricated features. [Sourcing](sourcing.csv) records the public JLCPCB catalog snapshot of 2026-12-16. Stock is the overseasStockCount field, not reserved stock. Preorder minimum and minimum fit are separate catalog fields. Actual chargeable quantities, attrition, availability and manual assembly depend on the quote.

| Supply risk | Decision |
|---|---|
| AS5600-ASOT C499458, 25 observed | Limit first lot to five. [AS5600-ASOM C79815](https://jlcpcb.com/partdetail/C79815) is another reel size, zero observed. [Infineon AS5600-ASOM-SOIC8](https://www.digikey.com/en/products/detail/infineon-technologies/AS5600-ASOM-SOIC8/29758430) is a procurement candidate. Confirm traceability and package before consignment. Both rely on the same sensor family |
| PCF8575PWR C2652277, 425 | [TI through DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/PCF8575PWR/720875). DBR and DWR have different packages |
| ESP32-C6-WROOM-1-N4 C6034714, 547 | Compare the N8 version only after checking module dimensions, flash configuration and approved antenna |
| TMC2226-SA-T C705366, 7136 | Prefer the integrated UART driver to C328952 at 10. Compare the same HTSSOP device in tube packaging through [Mouser](https://www.mouser.com/en/ProductDetail/Analog-Devices-Maxim-Integrated/TMC2226-SA). TMC2209 is a different land pattern |
| SW1–SW6 C2837533, 199406 | Standard six millimetre SMT keys and discrete LEDs avoid the four remaining HOOYA illuminated keys. Qualify the exact pin pairs, travel and pad dimensions before accepting an alternative |

Use identical voltage, temperature, dielectric, bias performance, power ratings and packages when substituting passives. No alternate is approved by stock count alone. Verify product status and PCNs again at release. No JLC uploads, quotes, procurement or physical testing have been completed.

1. Compare vendor drawings to the local footprints, especially pin 1, shell slots, connector pegs, HTSSOP EP, WROOM ground matrix and switch contact pairs. Check every rotation and bottom-side flip in JLC placement preview. CPL values describe the local design orientation. Machine zero angles remain unverified.
2. Review thermal conduction, USB routing, Wi-Fi clearance and motor return paths. Fit a physical gauge with plugs and the mating cable harness. Review the independent transmitter interlock.
3. With no RF, no motor and J4 open, inspect power rails for shorts. Bring up on a current-limited 12 V supply. Measure 3V3, reset, VREF, ENN and USB. Confirm I²C identities, all six LEDs, keys and full magnetic travel.
4. Test all inhibit combinations, disconnects and controller brownouts. Verify UART communication and motor current with the gearbox disconnected. Monitor heat, lost steps, RF noise and drift before testing detents. Commission each adapter separately.

## Source and verification

Python 3.10+ standard library. KiCad CLI 10.0.9 was used for review. Run from this folder.

```sh
python3 generate.py
./verify.sh
```

Generation overwrites the KiCad sources. Preserve manual edits before running it. The authoritative inputs are [design.py](design.py), [outline.json](outline.json) and [copper.txt](copper.txt). Copper rows use decimillimetre XY integers with layer 0 for top, 1 for bottom, v for through via and track width in millimetres. The generator adds planes, ground stitching, library footprints and the schematic. Reroute after changing placement. Verification alone does not regenerate the CAD sources. It refreshes assembly tables and writes review exports under build. The editable PCB needs a zone refill on first load.

Reference drawings and data sheets are linked by component in the sourcing sheet. Also see [Espressif layout](https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32c6/pcb-layout-design.html), [TMC2226](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2226_datasheet_rev1.09.pdf), [TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf), [PCF8575](https://www.ti.com/lit/ds/symlink/pcf8575.pdf) and [Kinghelm switch](https://www.kinghelm.net/productDetail/12240242).

Hardware source under [CERN-OHL-S-2.0](../../LICENSE).

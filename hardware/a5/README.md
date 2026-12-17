# RigSwitch A5.8 controller

**Engineering sample · 17 December 2026 · Hold fabrication.** The A5 housing study defines the interface. This board has no bench results. The existing XIAO / TMC2130 firmware cannot drive A5. Keep the radio disconnected during bring-up.

**Use only A5.8 images with A5.8 hardware.** See the [standby design and bench protocol](POWER.md). The A5.7 GPIO map is incompatible.

**A5.8 engineering build.** U2 changes to ESP32-C3-WROOM-02-N4 and U3 to TMC2209-LA-T. R4 now pulls GPIO2 high. Use the new layout, BOM, placement list and C3 bench images together. A5.8 uses the UMW panel expander, XUNPU power jack and a manually fitted radial polymer capacitor. The [case](fit/README.md) adds integral detents and retains the A55 test fixture. See the [motor-free test](bench/README.md#station), [fabrication review](DFM.md) and [motor harness](MOTORS.md). The 33 BOM lines cover 74 placements. Motor, mating plugs, contacts and cables are separate purchases.

Open [RigSwitch.kicad_pro](RigSwitch.kicad_pro) in KiCad 10. The schematic and board include project-local component definitions. They are board-specific, including pad numbering on the combined USB contacts. Use the supplied libraries when editing. The layout has no vendor STEP models.

See [risks and first article checks](REVIEW.md) before committing to a batch.

## Board and mechanical interface

66.0 × 63.6 × 1.6 mm FR-4, **ENIG**, four layers, nominal outer copper 1 oz. F.Cu signals and ground, In1.Cu ground, In2.Cu 3.3 V with a local USB ground reference, B.Cu signals and ground. Minimum specified clearance and track width 0.15 mm, vias 0.60/0.30 mm. The target is JLC04161H-7628 with 0.5 oz inner copper. Confirm the actual production stack before release. Two-sided assembly. Refill zones before plotting.

All coordinates below use the top view, millimetres from the upper left, with Y increasing downwards. The J1 and J2 connector faces point left. The switch axis is (46, 31.8). The A5 housing uses (X, Y) = (x − 46, 31.8 − y).

| Feature | Location or requirement |
|---|---|
| Mounts | Ø3.5 NPTH, (8.5, 9.3), (8.5, 54.3), (62, 4.4), (62, 59.2) |
| SW1–SW5 | x = 8, 20, 32, 44, 56 and y = 32.8. Unused positions are a firmware and overlay choice |
| SW6 | CAL at (56, 49.8) |
| D1–D6 | 5.7 mm below each key. Check all six light windows in the A55 lid. Confirm 7 mm overall switch height, actual actuator travel and finger access |
| U1 | Bottom, centred on shaft. Underside Z 44.8, magnet top Z 42.03, nominal gap about 1.02 mm with a 1.75 mm body. Check the actual diametrically magnetized 3.98 × 1.98 mm magnet, runout and field over full travel |
| J1, J2 | Bottom, nominal nose x = −1, y = 19.8 and 44.85. USB shifted 0.05 mm from gauge centre. Test real plugs against recess depth |
| U2 | Rear antenna over 24.8 × 7.0 mm edge cutout. Preserve the copper keepout. Nearby metal and side clearances fall short of the full 15 mm isolation target. Check antenna performance assembled |
| J3 | Bottom, nominal 2.50 mm pitch per catalog despite the MPN. Verify drawing, mating direction, lead clearance, cable route and strain relief before ordering |

The fit check used simplified envelopes for the A5 lid, posts, base and parts. It excludes cable bends, key tolerances, solder fillets and a moving gearbox. A5 is a common controller. The CX-5 adapter and its balance still need a physical test.

## Electrical interface

* **J1** is a centre-positive XUNPU DC-005-A200. Use a regulated 12 V source for first power. The intended station range is 12–13.8 V. F1 is a 2 A hold PTC. D7 blocks reverse input. D8 clamps transients on VM. Check the 35 V bulk capacitor, TVS margin and motor regeneration at the connector. This is not an automotive load-dump design.
* **U5** TPS54302. R27/R28 set 0.596 × (1 + 100000 / 22000) = 3.305 V nominal. C28 adds 47 pF across R27. Check startup, load steps and ripple with the actual 10 µH inductor and biased output capacitors. See [review](REVIEW.md).
* **J2** self-powered USB-C service data, 5.1k Rd on each CC. VBUS only goes to the ESD circuit and C16. Apply DC to program. The board lacks VBUS sensing. Check attach and detach behavior, powered-off leakage and USB D+/D− impedance and skew before release. The pair is not impedance-qualified. TP1…TP7 are GND, RESET, BOOT, 3V3, TMC_RX, SCL and SDA. See [UART0 recovery](REVIEW.md#uart0-recovery) for TP8–TP10.
* **J3** pins 1–4 are B1, B2, A1, A2. Each pair is one winding. Never change motor wiring while energized. U3 uses external 0.1 Ω shunts and a nominal 0.83 V analog reference. With the 0.325 V sense range and full current scale the estimate is about 0.64 A RMS per phase. Check VREF, actual current, shunt return paths, EP solder coverage and temperature. Start with reduced UART current and an unloaded shaft.
* **Motor enable** GPIO0 drives active-low ENN directly. R13 (4.7 kΩ) pulls ENN to 3.3 V while GPIO0 floats. Set the output latch high before enabling the pin, keep STEP idle and check ENN through boot and reset. A pull-up cannot override an actively driven low.
* **Station interface** J4 and both external contact inputs have been removed. RigSwitch has no transmit detection, permit input or PTT control. The operator or station automation must ensure RF is off before and throughout movement, including settling. Verify the selected antenna before transmitting.
* **Panel** [TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf) at 0x20. P00–P05 read active-low keys 1–5 and CAL. P10–P15 sink the corresponding red LEDs. Read [panel bring-up](bench/README.md) before powering U4. A5.2 used different commands at the same address. AS5600 at 0x36, DIR low, PGO open, no OTP programming. Check MD, ML and MH before accepting position. A board reading the shaft angle does not prove RF contact continuity.

| ESP32-C3-WROOM-02-N4 GPIO | Use |
|---|---|
| 0, 1, 2 | ENN, STEP, DIR |
| 2, 8, 9 | Pull-ups on all three boot straps. TP3 grounds GPIO9 for download |
| 18, 19 | USB D−, D+ |
| 21, 20 | UART0 TX to TP9, RX from TP8 |
| 7, 6, 10 | TX through 1k, RX on PDN_UART, STDBY |
| 4, 8 | SDA, SCL |
| 5 | U4 active-low INT, DIAG via U4 P06 |
| 3 | ADC1 CH3, VM divided by 11 |

A5 firmware must replace SPI with addressed TMC2209 single-wire UART (MS1/2 low, address 0), check CRC and IFCNT, configure current scaling and microsteps explicitly, and refuse motion without driver feedback. Implement debounce, the position map for each adapter, calibration confirmation and travel limits. Preserve disabled-by-default motion. Do not flash the prototype driver configuration.

## Power and fabrication changes

C7 is 22 nF / 50 V across CPO–CPI. C8 remains 100 nF from VCP to VM. C12 is 100 µF / 35 V with pad 1 positive. C22 and C23 add 10 µF / 50 V nominal by the bridge. Verify effective capacitance under bias. A 1.05 mm B.Cu supply trunk uses paired vias with short narrower local connections. Check VM transients at both VS pins and sense return error under load.

U3 uses four 0.30 mm ground drills in the exposed pad with nine stencil apertures. **Specify epoxy-filled, planarized and copper-capped via-in-pad (VIPPO), four layers and ENIG.** Obtain explicit factory confirmation. Tenting alone cannot substitute for a filled and capped pad. Check stencil coverage, solder voiding and temperature on a sample. If this process is unavailable, redesign the thermal path before release.

### Post-review drawing checks

- [Megastar XH drawing](https://datasheet.lcsc.com/datasheet/pdf/b6485336b632e2154edb645863f2dabe.pdf?productCode=C7429634) covers J3. Despite the 2.54 in the name the specified pitch is 2.50 mm. Pin span is 7.50 mm. Board drill 1.00 mm is at the top of the recommended 0.90 +0.10/−0.00 mm range. Check finished-hole tolerance with the fab and physically test the keyed plugs.
- [Aishi C12](https://datasheet.lcsc.com/datasheet/pdf/4f2b65a692884980a230bcbc91aa900e.pdf?productCode=C122240). SPZ1VM101E08O00RAXXX, radial solid polymer 100 µF 35 V, Ø6.3 × 8 mm, pitch 2.5 mm, leads Ø0.5 mm, pads Ø1.6 mm with Ø1.0 mm holes. Install below after both SMT passes. Positive pad 1 (42.1, 14.7) to VM, negative pad 2 (39.6, 14.7) to ground. Looking directly at the underside, positive is on the left. Check lead trimming and clearance to the gear.
- [XUNPU J1](https://datasheet.lcsc.com/datasheet/pdf/0f7696801952c83720863317845467ef.pdf?productCode=C720557). Bottom, opening toward USB. See [J1 checks](REVIEW.md#j1-orientation).
- A separate lid study uses Ø2.4 mm light apertures at D1–D6. Check visibility, key access, harness clearance and strain relief before freezing the enclosure.

## Sourcing and release checks

[BOM](BOM.csv) and [CPL](CPL.csv) are review inputs. [THT](THT.csv) lists the three through-hole placements already in the BOM. Include these three parts once for manual soldering after the second reflow. No DNP components. H1–H4 and TP1–TP14 are fabricated features. [Sourcing](sourcing.csv) records the public JLCPCB catalog snapshot of 2026-12-16. Stock is the overseasStockCount field, not reserved stock. Preorder minimum and minimum fit are separate catalog fields. Actual chargeable quantities, attrition, availability and manual assembly depend on the quote.

| Supply risk | Decision |
|---|---|
| AS5600-ASOT C499458, 20 observed | Recheck before ordering. Allow for assembly attrition. The previous A5.4 preview matched 20 sensors. [AS5600-ASOM C79815](https://jlcpcb.com/partdetail/C79815) is another reel size, zero observed. [Infineon AS5600-ASOM-SOIC8](https://www.digikey.com/en/products/detail/infineon-technologies/AS5600-ASOM-SOIC8/29758430) is a procurement candidate. Confirm traceability and package before consignment. Both rely on the same sensor family |
| [UMW TCA9555PWR C42420608](https://www.umw-ic.com/static/pdf/0995f6b3049043568fc58630057cfef1.pdf), 13539 | Verify register map, reset and input pull-ups. TI C465732 is an alternate requiring separate qualification. Do not substitute a PCF8575 or a bare TCA9535 without input pull-ups |
| ESP32-C3-WROOM-02-N4 C2934560, 12962 | Verify antenna clearance, pad alignment, 4 MB flash and boot mode |
| TMC2209-LA-T C2150710, 8514 | QFN28 with exposed ground. Verify pin 1 in preview and inspect the thermal joint on a sample |
| SW1–SW6 C2837533, 199406 | Standard six millimetre SMT keys and discrete LEDs avoid the four remaining HOOYA illuminated keys. Qualify the exact pin pairs, travel and pad dimensions before accepting an alternative |

Use identical voltage, temperature, dielectric, bias performance, power ratings and packages when substituting passives. No alternate is approved by stock count alone. Verify product status and PCNs again at release. The [JLC placement review](DFM.md#jlc-placement-review) used the A5.8 BOM, corrected CPL and Gerbers together for five units. Do not mix revisions. No parts have been reserved or ordered.

1. Compare vendor drawings to the local footprints, especially pin 1, shell slots, connector pegs, QFN EP, WROOM ground matrix and switch contact pairs. Check every rotation and bottom-side flip in JLC placement preview. Use the generated JLC-specific CPL. Direct KiCad placement exports omit the library corrections. Confirm the manual J1 orientation separately.
2. Review thermal conduction, USB routing, Wi-Fi clearance and motor return paths. Fit a physical gauge with plugs and the mating cable harness.
3. With RF and motor disconnected, inspect power rails for shorts. Bring up on a current-limited 12 V supply. Measure 3V3, reset, VREF, ENN and USB. Confirm I²C identities, all six LEDs, keys and full magnetic travel.
4. Scope ENN through programming, resets and brownouts. Check UART0 recovery separately from motor UART. Verify driver communication and current with the gearbox disconnected. Monitor heat, lost steps, RF noise and drift before testing detents. Commission each adapter separately.

## Source and verification

Python 3.10+ standard library. KiCad CLI 10.0.9 was used for review. Run from this folder.

```sh
python3 generate.py
./verify.sh
```

Generation overwrites the KiCad sources. Preserve manual edits before running it. The authoritative inputs are [design.py](design.py), [outline.json](outline.json), [silk.py](silk.py), [oshw.json](oshw.json) and [copper.txt](copper.txt). Copper rows use decimillimetre XY integers with layer 0 for top, 1 for bottom, v for through via and track width in millimetres. The generator adds planes, ground stitching, library footprints and the schematic. Reroute after changing placement. Verification alone does not regenerate the CAD sources. It refreshes assembly tables and writes review exports under build. The editable PCB needs a zone refill on first load.

### A5.8 R1 manufacturing review

Use the A5.7 R2 lid. The A5.8 electronics, routing, BOM, CPL and test images form a new matched set. Use KiCad 10.0.9 for this export. Run the commands above in a clean checkout with Python assertions enabled. After a successful build, use only the files in `build/review/`. [The export check](handoff.py) verifies the stack, the selected via flags, drill coordinates, component groups and stencil sides. The Gerber ZIP includes eleven plot files plus two drill files. Supply BOM and CPL separately. Send the generated Process-HOLD.txt with the same checksum set for engineering review. The [process template](traveler.txt) is an input. The actual export adds the placement lists.

See the [four review findings](DFM.md#r2-review) before requesting production. No payment or production is authorized by these files.

Reference drawings and data sheets are linked by component in the sourcing sheet. Also see [Espressif layout](https://documentation.espressif.com/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html), [TMC2209](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_Datasheet_rev1.09.pdf), [TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf), [TCA9555](https://www.ti.com/lit/ds/symlink/tca9555.pdf) and [Kinghelm switch](https://www.kinghelm.net/productDetail/12240242).

Hardware source under [CERN-OHL-S-2.0](../../LICENSE).

# RigSwitch A5.8 · fabrication review

17 December 2026 · **Prototype hold**. Four layers, 1.6 mm FR-4, 1 oz outer copper, green mask, white silk, ENIG. Request planar epoxy fill and copper capping for via-in-pad. Quote 5, 50 or 100 single boards with double-sided standard assembly. Include manual insertion and soldering for J1, J3 and C12 exactly once. No production release.

## R2 review

A5.8 R1 retains the following A5.7 R2 decisions. R29, R30 and C29 add three bottom placements. Check their rotations and solder clearance under the module.

**J2 and lid.** The [C165948 drawing](https://datasheet.lcsc.com/datasheet/pdf/9e56b777c022540fcce7c7f67825f55e.pdf?productCode=C165948) places the peg line 6.28 mm from the mouth. The board places that line 5.306 mm from the edge, so the mouth projects 0.974 mm. The drawing's 5.79 mm PCB recommendation would give 0.49 mm. The extra 0.484 mm moves the whole footprint towards the cable. The shell slots retain the 8.65 by 4.18 mm spacing. There is 0.065 mm nominal radial peg clearance after accounting for pitch difference. Check actual tolerances.

Relative to the peg axis, the projected tails run from 1.07 to 1.47 mm, up to 1.57 mm with the stated tail length tolerance. The lands cover 0.618 to 1.918 mm. Nominal longitudinal margin is at least 0.348 mm even for the long tail. The 0.30 mm lands are narrow relative to a 0.20 ±0.05 mm signal lead. At maximum width a centred lead has 0.025 mm per side. This is a nominal fit check. Confirm alignment and solder wetting on the first article. Moving all the copper inboard would increase the case inset. Keep the footprint.

The old overmould stop at x = −48.4 left a 1.426 mm inset to the mouth. A 12.4 × 6.5 mm R1.5 gauge at full depth intersected 36.80 mm³ of lid material. [The updated lid](../../experiments/a57/Lid-A57.stl) and [fit test](fit/dfm.py) allow full gauge travel through the wall with ±0.4 mm lateral and vertical offsets. Test both orientations of the actual plug before release.

**CAM.** The generator uses JLCPCB's [published 1.6 mm example](https://jlcpcb.com/features/4-layer-pcb) for JLC04161H-7628, ENIG, green mask and white legend. Thicknesses in the [traveler](traveler.txt) are nominal. The KiCad job file is for local checks. Its stroke bounds add 0.05 mm to each overall dimension. Only the profile centreline defines the 66.0 × 63.6 mm outline. The A5.8 R1 ZIP omits this auxiliary file. The [USB estimate](REVIEW.md#usb-routing) covers a uniform section only.

**U3.** All four vias in pad 29 now have explicit filling and capping flags in the saved PCB. The [factory capability](https://jlcpcb.com/capabilities/pcb-capabilities) covers Ø0.30 mm via-in-pad. Verify the written order specification and CAM review include planar epoxy fill and copper caps. Ordinary tenting is insufficient. Retain the nine paste windows. Request a separate quote for first-article X-ray.

**Assembly.** The [single-reflow requirement](REVIEW.md#assembly-sequence) is mandatory. A5.8 R1 checks the 12 bottom SMT and 59 top placements against the two paste layers, then lists the three manual components separately. A CPL does not control oven order. Require factory confirmation of the exact route and U2 profile before authorizing a run. If top-first is mandatory, hold the job. Obtain a separate process proposal before deferring U2 to a local soldering operation.

## Cost changes

U2 and U3 use different packages and pin assignments. R4 now provides a GPIO2 pull-up. The pilot has 59 top and 15 bottom placements, including three manual placements. Run bottom SMT first, then top SMT so U2 only sees one reflow. Hand solder J1, J3 and C12 after both passes. Obtain factory sign-off for the module profile and sequence. Original probe coordinates, port locations and mounting holes are preserved. The antenna notch is 0.4 mm deeper. Use the [station](bench/README.md#station) with J3 unplugged.

Two-sided assembly keeps U1 near the magnet and the keys on top. A two-layer conversion needs a new return path and USB stack design. Four filled and capped holes under U3 replace six. Reducing hole count does not eliminate the special process. Compare like-for-like factory quotes including setup, stencil, manual insertion, extra parts and availability before choosing a build.

## Geometry and panel yield

The outer envelope is 66.0 × 63.6 mm. Only **one** fits a 100 × 100 mm panel. Even allowing arbitrary rotation, the area inside the outline from (7,7) to (59,59) contains a 52 mm square that cannot be shared with another board. At rotation θ, write t = |cos θ| + |sin θ|. Each Cartesian coordinate of its centre is within 50 − 26t of panel centre. Projecting onto either square axis gives at most (50 − 26t)t ≤ 24 mm, less than the 26 mm half-side. Every such square covers panel centre.

| Array | Envelope, mm |
|---|---|
| Single board | 66 × 63.6 |
| Two boards, 2 mm routed street | 66 × 129.2 |
| Four boards, two 2 mm streets | 134 × 129.2 |

These are geometric estimates excluding rails, extra connector clearance, tooling and fiducials. Keep overhanging connectors on outer edges. Ask the assembler to design the working panel and confirm [manufacturing capabilities](https://jlcpcb.com/capabilities/pcb-capabilities).

## Documented land checks

[Drawing index](drawings.csv) covers all 33 BOM groups. The table records the scope of review. Reference availability alone does not establish tolerances or rotation in the factory library. Dimensions in mm.

| References | Review / change |
|---|---|
| SW1–6 | C2837533 p.7. Centres 7.95 × 4.50, lands 1.45 × 1.00, inner gap 6.50. Common pairs 1/2 and 3/4. Check actuator travel against lid |
| D1–6 | C2286 p.2. 0.7 square at 1.4 pitch. Top view pad 1 anode on right, 2 cathode on left, driven by TCA9555 sinking current. Verify cathode marks in placement preview |
| D7, D8 | C32513 p.3 and C113988 p.5. SMB 2.8 × 2.4 lands on 4.6 centres. D8 repositioned. Check polarity |
| F1, L1 | C18198343 p.5, 1.78 × 3.15 lands, gap 3.45. C181721 p.2, 2 × 2.5 lands, gap 3. L1 shifted 0.4 for clearance |
| J1 | XUNPU C720557, bottom. Three 3 × 0.8 plated slots. Confirm contact numbering and finished fit. See [J1 checks](REVIEW.md#j1-orientation) |
| J2 | C165948. Shell spans 8.65 × 4.18. Two slots each 0.75 × 1.70 and 0.75 × 1.50. Peg bores Ø0.65 on 5.8 centres versus recommended bores Ø0.60 on 5.78. The moulded pins are nominally Ø0.50. Test fit including shell protrusion |
| J3, C12 | See [mating dimensions](README.md#post-review-drawing-checks). Check actual key direction, finished drill size and capacitor polarity |
| U2 | C2934560. Pitch 1.50, row span 17.5, 1.5 × 0.9 lands per Espressif Fig. 11-1. Nine 0.7 square ground lands at 1.10 pitch share one electrical terminal. Check antenna clearance and RF performance |
| U3 | C2150710. QFN 5 × 5, 0.50 pitch, 0.28 × 0.90 rectangular lands and 3.5 square thermal pad. Nine 0.87 square paste windows cover 55.6%. Inspect voids and confirm VIPPO |

## Local verification and limits

- KiCad 10.0.9 ERC, DRC, schematic parity, connectivity and reloaded filled-board checks passed under project settings. Review ignored items in the reports. The project does not supply full component courtyards or vendor STEP models.
- 174 via drills Ø0.30 in Ø0.60 pads. Six round plated component holes and seven plated slots. Six non-plated holes, including four mounting holes Ø3.5.
- Gerber geometry estimate, front/back respectively. Minimum mask web 0.220/0.175. Ink to mask opening 0.1543/0.2750. Confirm factory clipping. The bottom bears the RigPlane mark and KiCad community OSHW symbol. No certification is claimed.
- Before release inspect every rotation, first pin, polarity, connector and underside flip in JLCPCB. Confirm actual parts, lead times and manual assembly. Finish USB signal integrity, RF, thermal and mechanical qualification. See [release gates](TODO.md).

## JLC placement review

A5.8 has no factory preview yet. The A5.7 five-board preview matched all 33 BOM groups. Only U1 was short at 50 and 100. The corrected A5.7 preview shows J1 facing out at the USB edge and C12 negative stripe on the right when looking at the underside. J1 has a library-specific origin offset of −3.70, −2.35 mm in the CPL only. Use the physical slots for hand assembly. Verify every part against the actual lot before release.

| Part | X, Y in mm from lower left and angle | Check |
|---|---|---|
| U2 top | 27.000, 49.600 at 0° | Pin-row centre. Pin 1 upper left, antenna above cutout. Verify body offset and all nine ground lands |
| U3 top | 49.000, 48.600 at 0° | Pin 1 lower left, pin 8 lower right, EP centred |
| J1 bottom | 2.500, 41.450 at 0° | Corrected JLC library datum. Body reference 6.200, 43.800. Check plug continuity |
| C12 bottom | 40.850, 48.900 at 0° | Positive toward VM, check printed plus before manual fitting |
| J2 bottom | 4.100, 18.750 at 90° | Check shell stakes and orientation |
| J3 bottom | 48.000, 59.800 at 180° | Verify keyed mate against the cable |

## USB identity

The [ESP32-C3 USB Serial/JTAG controller](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-guides/usb-serial-jtag-console.html) is fixed-function. Its [VID:PID](https://docs.espressif.com/projects/esp-iot-solution/en/latest/usb/usb_overview/usb_device_const_COM.html) is 303A:1001, shared with other devices. Use serial number and a RigSwitch application handshake to identify the product. No custom USB PID is needed for A5.8. Reconsider if a later revision uses programmable USB.

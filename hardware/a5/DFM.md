# RigSwitch A5.6 · fabrication review

16 December 2026 · **Prototype hold**. Four layers, 1.6 mm FR-4, 1 oz outer copper, green mask, white silk, ENIG. Request planar epoxy fill and copper capping for via-in-pad. Quote 5, 10 or 20 single boards with double-sided standard assembly. Include manual insertion and soldering for J1 and J3 exactly once. No production release.

## Cost changes

U2 and U3 use different packages and pin assignments. R4 now provides a GPIO2 pull-up. The pilot has 59 top and 12 bottom placements, including two manual connectors. Original probe coordinates, port locations and mounting holes are preserved. The antenna notch is 0.4 mm deeper. Use the [station](bench/README.md#station) with J3 unplugged.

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
| J1 | PJ-102A, bottom face. Tip to return 6, switch offset 3 × 4.7. Three 1 × 2 plated slots lengthened from 1.6 for 2:1 ratio. Confirm fit and solder fill |
| J2 | C165948. Shell spans 8.65 × 4.18. Two slots each 0.75 × 1.70 and 0.75 × 1.50. Peg bores Ø0.65 on 5.8 centres versus nominal Ø0.60 and 5.78. Test fit including shell protrusion |
| J3, C12 | See [mating dimensions](README.md#post-review-drawing-checks). Check actual key direction, finished drill size and capacitor polarity |
| U2 | C2934560. Pitch 1.50, row span 17.5, 1.5 × 0.9 lands per Espressif Fig. 11-1. Nine 0.7 square ground lands at 1.10 pitch share one electrical terminal. Check antenna clearance and RF performance |
| U3 | C2150710. QFN 5 × 5, 0.50 pitch, 0.28 × 0.90 rectangular lands and 3.5 square thermal pad. Nine 0.87 square paste windows cover 55.6%. Inspect voids and confirm VIPPO |

## Local verification and limits

- KiCad 10.0.9 ERC, DRC, schematic parity, connectivity and reloaded filled-board checks passed under project settings. Review ignored items in the reports. The project does not supply full component courtyards or vendor STEP models.
- 160 via drills Ø0.30 in Ø0.60 pads. Four round plated component holes and seven plated slots. Six non-plated holes, including four mounting holes Ø3.5.
- Gerber geometry estimate, front/back respectively. Minimum mask web 0.220/0.175. Ink to mask opening 0.1707/0.2657. Confirm factory clipping. The bottom bears the RigPlane mark and KiCad community OSHW symbol. No certification is claimed.
- Before release inspect every rotation, first pin, polarity, connector and underside flip in JLCPCB. Confirm actual parts, lead times and manual assembly. Finish USB signal integrity, RF, thermal and mechanical qualification. See [release gates](TODO.md).

## JLC placement review

A5.6 awaits a fresh preview of all 33 groups. Earlier JLC matching was for A5.4. Check both sides with this revision's complete file set. Angles below use the JLC-specific CPL, provisionally aligned to the library pad centres.

| Part | X, Y in mm from lower left and angle | Check |
|---|---|---|
| U2 top | 27.000, 49.600 at 0° | Pin-row centre. Pin 1 upper left, antenna above cutout. Verify body offset and all nine ground lands |
| U3 top | 49.000, 48.600 at 0° | Pin 1 lower left, pin 8 lower right, EP centred |
| J1 bottom | 6.200, 43.800 at 180° | Ask manual assembly to confirm opening toward USB edge |
| J2 bottom | 4.100, 18.750 at 90° | Check shell stakes and orientation |
| J3 bottom | 48.000, 59.800 at 180° | Verify keyed mate against the cable |

## USB identity

The [ESP32-C3 USB Serial/JTAG controller](https://docs.espressif.com/projects/esp-idf/en/stable/esp32c3/api-guides/usb-serial-jtag-console.html) is fixed-function. Its [VID:PID](https://docs.espressif.com/projects/esp-iot-solution/en/latest/usb/usb_overview/usb_device_const_COM.html) is 303A:1001, shared with other devices. Use serial number and a RigSwitch application handshake to identify the product. No custom USB PID is needed for A5.6. Reconsider if a later revision uses programmable USB.

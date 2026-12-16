# RigSwitch A5.3 · fabrication review

16 December 2026 · **Prototype hold**. Four layers, 1.6 mm FR-4, 1 oz outer copper, green mask, white silk, ENIG. Request planar epoxy fill and copper capping for via-in-pad. Quote five single boards with double-sided standard assembly. Include manual insertion and soldering for J1, J3 and J4 exactly once. No production release.

## Changes since A5.2

- 215 signal and ground vias plus six capped thermal vias use 0.30 mm drills in 0.60 mm lands. The annular ring remains 0.15 mm. K5 moved from (47.4, 33.2) to (47.3, 33.3) to clear adjacent copper. The five-board quote omitted both the small-via and Kelvin surcharges.
- R27/R28 change from 1.5 kΩ / 330 Ω to 10 kΩ / 2.2 kΩ. The ratio remains 50/11. R27 shares the existing 10 kΩ reel. Divider current falls from 1.81 to 0.27 mA. Test stability under load before release.
- The [panel test](bench/README.md) requires the TCA9555. All 89 positions and assembly rotations match A5.2 by reference. The CSV group order changed.
- Keep Standard double-sided assembly with 66 top and 23 bottom placements. See [engineering review](REVIEW.md) for the single-sided trade-off and test plan.

## Geometry and panel yield

The outer envelope is 66.0 × 63.6 mm. Only **one** fits a 100 × 100 mm panel. Even allowing arbitrary rotation, the area inside the outline from (7,7) to (59,59) contains a 52 mm square that cannot be shared with another board. At rotation θ, write t = |cos θ| + |sin θ|. Each Cartesian coordinate of its centre is within 50 − 26t of panel centre. Projecting onto either square axis gives at most (50 − 26t)t ≤ 24 mm, less than the 26 mm half-side. Every such square covers panel centre.

| Array | Envelope, mm |
|---|---|
| Single board | 66 × 63.6 |
| Two boards, 2 mm routed street | 66 × 129.2 |
| Four boards, two 2 mm streets | 134 × 129.2 |

These are geometric estimates excluding rails, extra connector clearance, tooling and fiducials. Keep overhanging connectors on outer edges. Ask the assembler to design the working panel and confirm [manufacturing capabilities](https://jlcpcb.com/capabilities/pcb-capabilities).

## Documented land checks

[Drawing index](drawings.csv) covers all 36 BOM groups. The table records the scope of review. Reference availability alone does not establish tolerances or rotation in the factory library. Dimensions in mm.

| References | Review / change |
|---|---|
| SW1–6 | C2837533 p.7. Centres 7.95 × 4.50, lands 1.45 × 1.00, inner gap 6.50. Common pairs 1/2 and 3/4. Check actuator travel against lid |
| D1–6 | C2286 p.2. 0.7 square at 1.4 pitch. Top view pad 1 anode on right, 2 cathode on left, driven by TCA9555 sinking current. Verify cathode marks in placement preview |
| D7, D8 | C32513 p.3 and C113988 p.5. SMB 2.8 × 2.4 lands on 4.6 centres. D8 repositioned. Check polarity |
| F1, L1 | C18198343 p.5, 1.78 × 3.15 lands, gap 3.45. C181721 p.2, 2 × 2.5 lands, gap 3. L1 shifted 0.4 for clearance |
| J1 | PJ-102A, bottom face. Tip to return 6, switch offset 3 × 4.7. Three 1 × 2 plated slots lengthened from 1.6 for 2:1 ratio. Confirm fit and solder fill |
| J2 | C165948. Shell spans 8.65 × 4.18. Two slots each 0.75 × 1.70 and 0.75 × 1.50. Peg bores Ø0.65 on 5.8 centres versus nominal Ø0.60 and 5.78. Test fit including shell protrusion |
| J3, J4, C12 | See [mating dimensions](README.md#post-review-drawing-checks). Check actual key direction, finished drill size and capacitor polarity |
| U2 | C6034714. Pitch 1.27, row span 17.5, 1.5 × 0.9 lands, 3 × 3 ground matrix at 1.25 pitch. The surrounding assembly lacks a full 15 mm antenna clearance. Test RF performance |
| U3 | C705366. 0.65 pitch, 6.2 × 2.75 thermal pad. Eight 1.18 × 1 paste windows cover 55.4%. Six thermal vias under the exposed pad require VIPPO. Inspect a soldered sample |

## Local verification and limits

- KiCad 10.0.9 ERC, DRC, schematic parity, connectivity and reloaded filled-board checks passed under project settings. Review ignored items in the reports. The project does not supply full component courtyards or vendor STEP models.
- 221 via drills Ø0.30 in Ø0.60 pads. Seven round plated component holes and seven plated slots. Six non-plated holes, including four mounting holes Ø3.5. Minimum nominal edge separations via/via 0.371, via/component 0.561, component/component 0.725.
- Gerber geometry estimate, front/back respectively. Minimum mask web 0.270/0.175. Ink to mask opening 0.1517/0.2339. The front margin over 0.15 is small. Confirm factory clipping. All 89 fitted designators appear on their mounting side. J3 and J4 repeat on top. The bottom bears the RigPlane mark and KiCad's community OSHW symbol. No certification is claimed.
- Before release inspect every rotation, first pin, polarity, connector and underside flip in JLCPCB. Confirm actual parts, lead times and manual assembly. Finish USB signal integrity, RF, thermal and mechanical qualification. See [release gates](TODO.md).

## JLC placement review

On 2026-12-16 the Standard two-sided preview detected 63.6 × 66 mm and four layers. For the five-board trial it added process rails to 73.6 × 76 mm. All 36 uploaded BOM lines matched the selected MPNs, with 89 placements per board. The preview does not reserve stock or constitute assembly sign-off.

**A5.3 only.** U4 is now TCA9555PWR C465732. The PW package has 0.65 mm pitch, with 12 lands per row. Pin 1 appears at the upper left in the bottom preview. Generate the JLC file with [assembly.py](assembly.py) and review both sides on each import. Angles are the numbers in the CSV, including bottom-side components.

| References | Corrected CPL | Visual check |
|---|---|---|
| U1, U4, U5, U6 | 270° | Lead rows follow pads, pin 1 at upper left as viewed from mounting side |
| U3 | 0° | HTSSOP rows horizontal, first pin lower left |
| U7–U10 | 180° | Pin 1 upper left and three leads on the left |
| D1–D6 | 0° | Cathode at left, toward K |
| C12 | 0° | Positive pad at left when looking from below |
| J2 | 90° | Opening faces the board edge, terminals face inward |
| U2 | X 27.000, Y 47.350, 0° | Pin-row datum. The earlier body-centre correction double-counted the antenna offset in the preview |

The five-board preview was reviewed on both faces. Batches of 10 and 20 matched the same 36 codes. **J1 (PJ-102A) showed a marker only.** For bottom manual assembly the opening must face out toward the same edge as J2. Check tip, sleeve and switched terminal against all three slots. Verify the harness keys and plug clearance on J3/J4 before release. The visual preview cannot establish paste coverage, actual pin tolerances or enclosure fit.

Reviewed CPL SHA-256 `a431caf56acbaa54db2cfd8d8707b75f3e56e00e4c1f2ff206472576bb5ab530`.

## USB identity

The [ESP32-C6 USB Serial/JTAG controller](https://docs.espressif.com/projects/esp-idf/en/release-v6.1/esp32c6/api-guides/usb-serial-jtag-console.html) is fixed-function. Its [VID:PID](https://docs.espressif.com/projects/esp-iot-solution/en/latest/usb/usb_overview/usb_device_const_COM.html) is 303A:1001, shared with other devices. Use serial number and a RigSwitch application handshake to identify the product. No custom USB PID is needed for A5.3. Reconsider if a later revision uses programmable USB.

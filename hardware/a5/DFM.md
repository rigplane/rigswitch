# RigSwitch A5.5 · fabrication review

16 December 2026 · **Prototype hold**. Four layers, 1.6 mm FR-4, 1 oz outer copper, green mask, white silk, ENIG. Request planar epoxy fill and copper capping for via-in-pad. Quote 5, 10 or 20 single boards with double-sided standard assembly. Include manual insertion and soldering for J1 and J3 exactly once. No production release.

## A5.5 changes

The BOM, CPL, THT, outline and four-hole board pattern are unchanged from A5.4. TP11–TP14 are exposed top copper, 1.4 mm square, with no stencil aperture. The short top 3V3 link near R13 was removed to make room. Both vias retain their plane connection. See [probe coordinates](bench/README.md#station). Recheck access with the actual probes.

Keep the two-sided layout for the pilot. Top-mounted U1 would put the magnet beyond the present working gap. Moving J1 to the top exceeds the space under the lid. Putting the panel on the bottom would require a new user interface. Moving to ESP32-C3 changes pin assignment, boot straps and USB routing. Revisit after measuring first-article costs and timing.

## A5.4 changes since A5.3

- 177 ordinary vias plus six thermal vias. Same outline, stack requirements and TCA9555 panel.
- J4, both external input channels, their logic and R4 removed. C28 added. GPIO0 now drives ENN directly with R13 pulling it high. Only J3 needs an internal cable.
- R27/R28 now 100 kΩ / 22 kΩ with a 47 pF feed-forward capacitor. Service UART0 is accessible independently of USB and motor UART.
- 58 top and 12 bottom parts. Two of the 70 parts require manual insertion. See [engineering review](REVIEW.md).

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
| U2 | C6034714. Pitch 1.27, row span 17.5, 1.5 × 0.9 lands, 3 × 3 ground matrix at 1.25 pitch. The surrounding assembly lacks a full 15 mm antenna clearance. Test RF performance |
| U3 | C705366. 0.65 pitch, 6.2 × 2.75 thermal pad. Eight 1.18 × 1 paste windows cover 55.4%. Six thermal vias under the exposed pad require VIPPO. Inspect a soldered sample |

## Local verification and limits

- KiCad 10.0.9 ERC, DRC, schematic parity, connectivity and reloaded filled-board checks passed under project settings. Review ignored items in the reports. The project does not supply full component courtyards or vendor STEP models.
- 183 via drills Ø0.30 in Ø0.60 pads. Four round plated component holes and seven plated slots. Six non-plated holes, including four mounting holes Ø3.5. Minimum nominal edge separations via/via 0.371, via/component 0.561, component/component 0.725.
- Gerber geometry estimate, front/back respectively. Minimum mask web 0.290/0.175. Ink to mask opening 0.1693/0.2657. Confirm factory clipping. The bottom bears the RigPlane mark and KiCad community OSHW symbol. No certification is claimed.
- Before release inspect every rotation, first pin, polarity, connector and underside flip in JLCPCB. Confirm actual parts, lead times and manual assembly. Finish USB signal integrity, RF, thermal and mechanical qualification. See [release gates](TODO.md).

## JLC placement review

A5.5 has not been uploaded for preview. The following history applies to A5.4 only. On 2026-12-16 the Standard two-sided preview matched 33 BOM lines and 70 placements. All three trial quantities matched the same parts. The preview does not reserve stock or constitute assembly sign-off.

**A5.4.** U4 is now TCA9555PWR C465732. The PW package has 0.65 mm pitch, with 12 lands per row. Pin 1 appears at the upper left in the bottom preview. Generate the JLC file with [assembly.py](assembly.py) and review both sides on each import. Angles are the numbers in the CSV, including bottom-side components.

| References | Corrected CPL | Visual check |
|---|---|---|
| U1, U4, U5, U6 | 270° | Lead rows follow pads, pin 1 at upper left as viewed from mounting side |
| U3 | 0° | HTSSOP rows horizontal, first pin lower left |
| J1 | 180° | Marker only. Check the [mirrored mounting pattern](REVIEW.md#j1-orientation) and request explicit confirmation |
| D1–D6 | 0° | Cathode at left, toward K |
| C12 | 0° | Positive pad at left when looking from below |
| J2 | 90° | Opening faces the board edge, terminals face inward |
| U2 | X 27.000, Y 47.350, 0° | Pin-row datum. The earlier body-centre correction double-counted the antenna offset in the preview |

The five-board preview was reviewed on both faces. Batches of 10 and 20 matched the same 33 codes. **J1 (PJ-102A) showed a marker only.** For bottom manual assembly the opening must face out toward the same edge as J2. Check tip, sleeve and switched terminal against all three slots. Verify the harness keys and plug clearance on J3 before release. The visual preview cannot establish paste coverage, actual pin tolerances or enclosure fit.

Reviewed CPL SHA-256 `b8325940eab580fd04d7c402fad90eca7ff8af80ebe409f53810a1a9b6d29c0a`.

## USB identity

The [ESP32-C6 USB Serial/JTAG controller](https://docs.espressif.com/projects/esp-idf/en/release-v6.1/esp32c6/api-guides/usb-serial-jtag-console.html) is fixed-function. Its [VID:PID](https://docs.espressif.com/projects/esp-iot-solution/en/latest/usb/usb_overview/usb_device_const_COM.html) is 303A:1001, shared with other devices. Use serial number and a RigSwitch application handshake to identify the product. No custom USB PID is needed for A5.5. Reconsider if a later revision uses programmable USB.

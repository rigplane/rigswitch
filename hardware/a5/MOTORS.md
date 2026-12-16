# RigSwitch A5.2 · drive and harness

**Selected for the A5.2 prototype** · [StepperOnline 17HE08-1004S](https://files.omc-stepperonline.com/17HE08-1004S_Full_Datasheet.pdf). 23 mm body, 1 A per phase, nominal 3.6 Ω ±10% at 25 °C and 17 N·cm holding torque. See the current calculation below before energizing.

## Harnesses for the selected motor and board

| Harness | Terminations | Prototype target |
|---|---|---|
| H-MOT | PH 6-way at the motor, XH 4-way at J3 | 100 ±5 mm of free wire between housing exits, four stranded AWG26 wires. Add strip and crimp allowances separately |
| H-EN | XH 3-way at J4 to two isolated normally open contacts sharing the board return | Start with a [200 mm pigtail](https://www.adafruit.com/product/4873) for the bench. Cut after selecting exit, strain relief and external contacts |

The motor drawing lists a 1000 ±15 mm UL1007 AWG26 lead with a PH-6 end and an M20-1060400 end. Confirm the shipment includes it. Retain the PH end, dry-fit, shorten and crimp XHP-4 at J3. The original 2.54 mm end is incompatible with the 2.50 mm XH socket. A [pre-crimped 1 m lead](https://bc-robotics.com/shop/jst-ph-to-jst-xh-stepper-motor-cable/) is a bench alternative if replenished. Check pin order even on a ready-made lead.

| Motor PH position by manufacturer drawing | Phase | J3 pad |
|---|---|---|
| 1 | A+ | 3 |
| 3 | B+ | 1 |
| 4 | A− | 4 |
| 6 | B− | 2 |

Leave 2 and 5 empty. Use the drawing's indexed motor view. Confirm actual winding pairs with all power disconnected before crimping. At the loose J3 plug expect 3.24–3.96 Ω between 1–2 and 3–4 near 25 °C after lead compensation. Check for isolation between windings and to the case. A continuity test checks pairs only. Check direction unloaded. Never hot-plug.

Proposed route in housing XYZ (mm), with the motor header toward +Y. Assumed wire exits at J3 and the motor. The centreline below measures 61.94 mm. The 4 mm diameter swept bundle had no solid overlap with the A5 chassis, A5.1 lid study or 42.3 × 42.3 × 23 motor envelope. The 38 mm allowance, actual mating plugs, bend radii and cable retention still need a fit check. Keep slack out of both gears.

    (2,28,33) (2,28,27) (8,22,27) (12,21,26) (22,21,26)
    (26,27,26) (30,29.8,26) (41,29.8,26) (47,26,25.6) (50,26,25.6)

J4 pin 1 is RX_EXT, 2 GND and 3 EN_EXT. Both inputs must close to GND for motion. Leave open during initial disabled tests. No dedicated J4 housing exit has been validated. Sensor, LEDs and switches are on the PCB. External supply and USB service leads connect directly to J1 and J2. See [interfaces](README.md).

## Existing short motor, identification pending

Use a bipolar two-phase motor. The photo shows a six-position motor header without a cable. The short motor marking is consistent with 17HS4023. Its manufacturer and winding variant are unconfirmed. The four populated positions below come from the [SM-17HS4023 drawing, page 2](https://cdn.webshopapp.com/shops/304271/files/349266523/sm-17hs4023.pdf). Never use a wire colour to establish continuity. The drawing itself shows two colour conventions.

### SM-17HS4023 drawing only

**View from the shaft end, shaft pointing at the observer, connector at the bottom.** Count the six locations from left to right **in that drawing view only**. These are local position indices. Looking into the loose plug can mirror the order. Use J3 pad numbers, with pad 1 identified by the PCB, when terminating the other end.

| Motor location | Drawing | J3 pad | A5.2 bridge output |
|---|---|---|---|
| 1 | A | 3 | A1 |
| 2 | vacant | — | — |
| 3 | B | 1 | B1 |
| 4 | A return | 4 | A2 |
| 5 | vacant | — | — |
| 6 | B return | 2 | B2 |

- Motor end per drawing, JST S6B-PH-K, 2.00 mm pitch, 10.0 mm between the outer pins. Use one [PHR-6](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf) with four SPH-002T-P0.5S contacts.
- J3 end, 2.50 mm XH pattern. Trial-fit one [XHP-4](https://www.jst.com/wp-content/uploads/2021/01/eXH-new.pdf) with four SXH-001T-P0.6 contacts to the selected Megastar header. Use four stranded AWG26 conductors compatible with both crimp and insulation ranges. Pair by winding. Establish length, bend radius and restraint on the assembled enclosure. Do not plug a 2.54 mm unshrouded cable into J3 by assumption.
- Power completely off, cable removed at both ends. Check all 15 motor contact pairs with an ohmmeter, compensating for lead resistance. Expect two isolated pairs (1–4 and 3–6). The [Olimex variant](https://www.olimex.com/Products/Robot-CNC-Parts/StepperMotors/SM-17HS4023/) should read 3.6–4.4 Ω each near room temperature. Two isolated triplets indicate possible centre taps. Stop and identify the winding diagram in that case. Check for isolation to the frame.
- After crimping, verify from the disconnected PCB end. The only low-resistance pairs must be J3 1–2 and 3–4. Never hot-plug. Establish direction uncoupled, using the controller's direction setting. Never infer alignment from a connector photo alone.

## Motor candidates

Catalog snapshot on 2026-12-16. Prices exclude shipping, taxes and harness changes. These are mechanical procurement items outside the PCB assembly BOM.

| Motor and drawing | Body / depth left | Phase rating / R / L | Holding | Nominal geared holding estimate | Single / five motors |
|---|---|---|---|---|---|
| [SM-17HS4023](https://www.olimex.com/Products/Robot-CNC-Parts/StepperMotors/SM-17HS4023/) | 23 / 2.6 mm | 0.7 A / 4 Ω / 3.2 mH | 14 N·cm | 29.4 N·cm | €10 / €50 |
| [17HE08-1004S](https://files.omc-stepperonline.com/17HE08-1004S_Full_Datasheet.pdf) | 23 / 2.6 mm | 1 A / 3.6 Ω / 4 mH | 17 N·cm | 35.7 N·cm | $4.43 / $21.25 |
| [17HS08-1004S](https://files.omc-stepperonline.com/17HS08-1004S_Full_Datasheet.pdf) | 21.5 / 4.1 mm | 1 A / 3.7 Ω / 4.5 mH | 16 N·cm | 33.6 N·cm | $7.99 / $38.05 |

Selected motor [17HE08-1004S](https://www.omc-stepperonline.com/e-series-nema-17-bipolar-1-8deg-17ncm-24-07oz-in-1a-42x42x23mm-4-wires-17he08-1004s) has a PH-6 connection and a long lead requiring retermination. The [shorter alternative](https://www.omc-stepperonline.com/nema-17-bipolar-1-8deg-16ncm-22-6oz-in-1a-3-7v-42x42x20mm-4-wires-17hs08-1004s) has flying leads. Both were listed in US stock, with respective local surcharges of $0.41 and $3.54 per motor over the displayed base price. Confirm the quote for the chosen warehouse. Do not transfer the SM pin table blindly to other parts.

The A5 mounting plane is X = 40 mm, inner wall X = 65.6 mm. The available 25.6 mm excludes wiring. A [40 mm 17HS4401S](https://www.handsontec.com/dataspecs/17HS4401S.pdf) exceeds the budget by 14.4 mm. Route the connector sideways. The nominal 11.45 mm side gap to a 42.3 mm body is before posts and wire bends. Test with the lid fitted. Measure actual shaft engagement. The SM drawing says 22 ±0.5 mm and the specifications say 21 mm. Both StepperOnline shafts are Ø5 × 20 ±1 mm with a 4.5 ±0.1 mm flat dimension and a 31 mm mounting pattern. Verify M3 depth separately (3.0 and 2.5 mm minimum tapped depths respectively). Check free rotation and actual screw engagement through the 6 mm wall.

The Gear18 reference mesh spans X = 19.0 to 37.4 mm. With the motor face at 40.0 mm the bore starts 2.6 mm from the face. A 20 ±1 mm shaft engages 16.4–18.4 mm of the 18.4 mm bore. A 21 mm shaft reaches the end. A 22 ±0.5 mm shaft would protrude 0.5–1.5 mm. Check for contact with the other gear before turning under power. A flat starting 4–5 mm from the face leaves 1.4–2.4 mm of round shaft inside the entry. A D-bore starting at the rear face may bind. Check the actual entry relief and retention method.

## Electrical and mechanical qualification

With 1.8° steps and the 3:1 reduction, one output step is 0.6°. At 1/8 microstepping this becomes 0.075° per STEP pulse or 4800 pulses per revolution. Use measured AS5600 detent angles. Microstep resolution does not specify positioning accuracy.

The table multiplies rated holding torque by 3 and an assumed 70% gearbox efficiency. These are screening estimates at catalog excitation. Actual torque under acceleration and at reduced current will differ. With a 50 mm arm, multiply tangential pull in grams-force by 0.04903 to get N·cm. Measure peak breakaway in both directions for every detent without RF. Require measured available moving output torque at the intended current and speed to exceed twice the worst breakaway torque. Test both switches separately and confirm the CX-5 assembly stays stable.

[TMC2226 current setting, section 9](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2226_datasheet_rev1.09.pdf). Nominal external sense 0.10 Ω, analog scaling enabled, VSENSE = 0, 5VOUT = 5 V, VREF = 5 × 2 / 12 = 0.833 V.

    Irms = (IRUN + 1)/32 × (0.325 / (0.10 + 0.020)) × (0.8333 / 2.5) / sqrt(2)

| IRUN | RMS | Sine peak | Estimated two-phase copper loss at 4 Ω |
|---|---|---|---|
| 18 | 0.379 A | 0.536 A | 1.15 W |
| 31 | 0.638 A | 0.903 A | 3.26 W |

Use 18 only as a conservative first unloaded test after verifying UART register readback and measured VREF. Keep ENN high until then. Do not assume the 0.7 A rating permits the maximum peak. Verify actual waveforms and temperatures. Turning off analog scaling invalidates these calculations. Never apply 12 V directly across a winding.

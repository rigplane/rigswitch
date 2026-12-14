# Building the v0.6 fit prototype

Use a disconnected switch. Do all initial motion tests by hand with the motor electrically disconnected. Keep fingers away from the gear mesh. Never turn against a detent stop. Do not transmit or operate remotely with this prototype.

## Bill of materials

| Qty | Item | Fit assumptions |
|---:|---|---|
| 1 | NEMA 17 motor | 42.3 mm square × 40 mm body, 31 mm screw pitch, Ø22 × 2 boss, Ø5 × 24 exposed shaft |
| 1 | Gear18 pinion | Ø5.20 bore. Check with the gauge before using |
| 1 | Gear54 wheel | 10.34 mm hex bore across flats |
| 1 each | Deck, MotorPlate, Shell, Tray | 119 × 64 × 51 mm housing, 15.45 mm additional depth to cup edge |
| 1 pair | Output + Thrust **or** OutputAlt + ThrustAlt | 1.6 mm standard or 1.2 mm relief. The shorter spindle goes with the thinner washer |
| 1 each | Socket, Cap and selected Cup | 15 mm output hex, 15.4 socket, 47 mm outside diameter |
| 4 | M3 × 10 motor screws | 6 mm plate, check permitted thread depth on your motor |
| 6 | M3 × 12 screws | Two motor plate fasteners and four enclosure screws from below |
| 1 each | M3 × 10, Ø14 × 1 washer for M3 | Top wheel retainer |
| 1 | M3 × 8 countersunk screw | Bottom centre retainer. Finish the countersink flush |
| 2 | M3 × 14 low head screws | Cup to socket through cap, verify clearance to panel |
| 1 | M3 × 5 grub screw | Trial radial lock, requires drilling and tapping off the motor |
| 2 | M2.5 × 6 screws | Removable electronics tray |
| Optional | XIAO-sized dummy and narrow insulating strap | 21 × 17.8 × 5 mm reserved, check actual board, USB plug and antenna |

Screw sizes are candidates. Check engagement, head height and blind-hole depths before assembly. M3 pilot holes are 2.56 mm nominal, M2.5 pilots 2.04 mm. Finish to suit your tap and material. Fasteners, wires, connectors and the driver are omitted from the model. The motor is a simplified envelope. A connector on the rear of a longer motor may need additional space.

## Print

Use the **Print** folder in hardware/v06 in the package. Assembly STLs retain world coordinates and include reference bodies. Print only from Print. PLA is for cold fit trials. A starting point is a 0.4 mm nozzle, 0.20 mm layers, 3 walls and 15% gyroid for gauges. Use 0.16 mm, 4 walls and 35% gyroid for the gear test. Verify adhesion and slicer preview. The shell is roof down with a 14 mm USB window bridge. The plate has two transverse 2.56 mm pilots. No dedicated supports are planned. Do not scale the complete assembly to compensate for a single tight bore.

| Plate | Contents |
|---|---|
| Fit10 | Two v0.4 frame gauges, six marked knob coupons, motor plate, gauge block |
| KnobFit | Only the six marked coupons, included in Fit10 |
| MotorFit | Motor plate, gauge, pinion and both paired outputs. Omit previously printed duplicates |
| Drive | Deck, cover, tray and wheel |
| Coupling | Socket, cap and two candidate slot widths. Use one cup only |

The gauge block reads Ø5.00, 5.10, 5.20 then hex 10.34 from the round-hole end. Select an easy sliding fit. Record the motor shaft flat and available length. Do not press the pinion on. Confirm the grip height over the skirt at every position. A thin gauge passing does not establish full-depth cup clearance.

## Hand bench v0.5

The seven parts on the separate bench plate are independent of v0.6. Start with Spacer40 on the post, wheel teeth up. Slide the hand shaft through the upright from outside, fit Axial30 between the upright and pinion, then slide on the pinion with the narrow end toward the wheel. Support the wheel centre lightly. Three input turns should produce one output turn. Try ten output revolutions each way. If tight, replace Spacer40 with Spacer36. Never stack the two. Record lift, binding and reverse play. The bench does not prove load capacity.

## Cartridge assembly

1. Check the journal slides freely through the deck. Tap the pilot in the output from both ends. Fit the output from underneath, then the matching thrust washer and Gear54, teeth up. Secure the wheel with the wide washer and M3 screw. Check free rotation and nominal 0.25 mm end float. Never shim the wheel into a bind.
2. Fit the 3.8 mm socket over the bottom hex and secure the cap through its centre to the output. Countersink the cap from below until the screw head is flush. Attach one cup with the two outer screws. The two engagement screws must clear the panel. Remove the cup for bench testing as needed.
3. Check the motor faceplate and shaft separately. The cylindrical pinion hub spans 4.4 mm behind the taper. With the part removed and supported, drill a radial 2.5 mm pilot midway along that band, 2.2 mm from the wide back face, and tap M3. Deburr. The starting axial gap from the motor face to the pinion rear is 2.6 mm, leaving 0.6 mm beyond the assumed boss. Verify actual boss and shaft length. The trial grub screw must bear securely without interfering with the plate. Stop if the hub cracks or slips.
4. Slide the plate over the installed pinion, fasten to the motor, mesh gently and secure the plate from under the deck. Support the deck by its edges so the lower hex is free. Use the hand bench results to choose a spacer pair. Never force the teeth together.
5. If needed, secure a board dummy to the tray through both slots. Mount under the roof, USB facing the end window. Check connector reach. Route the motor cable through the side notch without pinching it. Secure the cover from the underside. Two underside screws release the motor cartridge once the cover is removed.

A future removable frame must react motor torque, clear the underside screw heads and keep the axes aligned. The four spare deck holes are at X = −16 and +18, Y = ±24 mm relative to the switch axis. They are for that interface. The v0.4 gauges do not attach to them.

## Regenerate

Extract RigSwitch-0.6.zip. Run from hardware/v06 with Python 3.11 or later in a clean virtual environment. Use a working copy because output files are regenerated.

```sh
python3 -m pip install -r requirements.txt
python3 build.py
python3 fit.py
python3 world.py
python3 exchange.py
python3 render.py
python3 audit.py
c++ -O3 -std=c++17 check.cpp -o gearcheck
./gearcheck
```

The build source records the assumed motor, shaft, board, bore and shim dimensions. Recheck related dimensions when changing them. The tooth test targets the supplied 18/54 pair only. The optional RigSwitch folder is a Fusion script for opening Assembly as separate mesh components in a new document. It leaves saving to the operator. The script and faceted STEP have not been verified in Fusion. Earlier scripts in v01–v04 use the Fusion API and should be run only in a separate working copy with the script folder named RigSwitch. v05 uses Python standard library geometry scripts.

## Report a fit result

Include switch revision, case width, panel-to-grip height, knob offset from two edges, grip length and width at the top and base, chosen coupon, clearance at each detent, shaft diameter and exposed length, motor length, connector direction, material and print settings. Record breakaway torque separately before choosing drive current. A slipping hub, lifting wheel, binding cup or skipped detent is a failed test.

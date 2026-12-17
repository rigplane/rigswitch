# A5.5 fit samples

Engineering samples for dry fitting. The shared case takes either the A5.5 or A5.6 board, the existing drive and one model-specific adapter. The two stand parts stay on the bench. All dimensions below are in millimetres. No physical fit or retention test has been completed on this revision.

From this directory, in a Python 3.13 virtual environment, run the following commands. Keep assertions enabled.

~~~sh
python -m pip install numpy trimesh manifold3d networkx
python dfm.py --out /tmp/a55-fit
~~~

The A5.6 electronics reuse the four A5.5 meshes without modification. The four STL files are already oriented for slicing. Use a flat bed, with the lid roof facing down. For initial fit use 0.2 mm layers, three walls and 10% infill. Inspect bridges at the port openings. Verify the screw pilots on scrap before assembly.

## Case

1. Base-A55 has four reinforced PCB supports. Dry fit the bare board first, with the encoder facing the gear and the service ports facing the short wall with openings. Seat H3 and H4 over the round and relieved locators on the motor side. Their axes are 54.8 apart. Check that all four seats touch without bending the board.
2. Install two M3 × 10 screws at H1 and H2 by the ports. The nominal pilots are Ø2.8, depth 11.4. Use heads no larger than Ø6.2 × 3. Tighten only until seated. These pilots are for testing thread formation directly in plastic. Do not heat-set into them.
3. Lower Lid-A55 vertically. Two rings under the roof limit board lift to 0.20 nominal on a 1.6 board. Retain all four case screws. Reject a lid that presses on the board, touches a component or obstructs a key. Check all six keys, LED sight lines, movement at the ports during plug insertion, cable bend, shaft travel and gap after repeated assembly. Revert to four board screws if retention fails.

## Reusable stand

1. Place Tester-A55 on a flat surface. Fit a diametrically magnetized Ø3.98 × 1.98 magnet into the Ø4.10 × 2 recess of Rotor-A55, flush or slightly below the lip. Verify magnetization and secure it before use. The loose pocket has a Ø2 removal hole accessible with the wheel off the stand.
2. Place the rotor on the Ø9 journal with the magnet facing up. Check for free rotation. Fit the board as above using the two screws, with J1 and J2 at the left and the thumb wheel exposed at the right. Turn it slowly by hand and confirm clearance before powering. Nominal gap from magnet face to sensor package is 1.02. Measure the actual gap and axial play.
3. Follow the [station procedure](../bench/README.md#station) with the motor disconnected. Check for board rocking and changes in angle when pressing buttons.

The generator tests manifold integrity, the nominal board outline and mounting pattern, 71 simplified part envelopes, seven lid heights and the swept rotor envelope. Leads, solder, tolerances, flex and cable routing require a physical check. The drive and model-specific adapters are separate from these four parts.

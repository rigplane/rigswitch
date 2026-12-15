# RigSwitch

A removable, 3D-printable actuator for manual coaxial antenna switches. The stock knob stays on. A slotted cup fits over its raised grip, and a horizontal NEMA 17 turns it through a 3:1 bevel pair. The goal is to lift off the entire module and immediately return to manual operation.

## v0.8 · Alpha Delta DELTA-4 fit

[Сборка и примерка](V08.md) · [English instructions](V08.md#english) · [Six printed parts](Delta08.3mf) · [Source, STL, STEP and Fusion script](Delta08-source.zip)

A lift-off frame with adjustable side guides for a 153 mm case and a one-piece cup for the original 20 mm tall knob. Reuse the v0.7 gearbox. Check the knob profile, four feet and axial clearance by hand with the motor and RF disconnected. This version is for physical fitting only.

![Removable guides and cup on a simplified switch](Delta08.png)

## v0.7 · Guided output shaft

**Optional hand-test retainer** — If your small washer drops through the wheel, put the [printed Ø16 washer](TopWasher16.stl) directly on top of the wheel, then the small steel washer and M3 screw. [Section view](WasherStack07.png) · [Source](top_washer.py)

**0.7.1 fit update** — Check the shaft flat before drilling Gear18. Earlier instructions may place the screw on the transition. The gears and motor plate are unchanged. [Updated instructions](V07.md) · [Marking fixture](PinionGuide07.3mf) · [Результаты примерки](Fit10-RU.md)

The new bench keeps the 3:1 tooth geometry and adds a 14 mm replaceable guide, a wider thrust ring and a retained wheel. Check it by hand with the motor disconnected and the switch off the station. The two guides are alternatives. Final switch clips, feedback, drive electronics and transmit interlocking are still pending.

![Bench for checking wheel tilt with a horizontal NEMA 17](Stand07.png)

[Сборка на русском и разрез](V07.md) · [English build guide](V07.md#english) · [Full bench](Full07.3mf) · [Reuse the Fit10 motor plate](Stand07.3mf) · [STEP assembly](RigSwitch07.step) · [All seven generations and editable source](RigSwitch-0.7.1.zip)

The v0.7 generator and tests are in hardware/v07 in the archive. Loose source files at the repository root still reproduce v0.6.

## v0.6 · Switch and motor fit

**Unpowered mechanical prototype.** The motor cartridge and two candidate cups are ready for fit tests. The switch-specific retaining clips, final electronics, position feedback and transmit interlock are still under development. Do not use this prototype on a live RF path.

![Open motor cartridge with the 54-tooth wheel, 18-tooth pinion and motor envelope](Open.png)

[Fit plate](Fit10.3mf) · [Exploded view](Exploded.png) · [Closed cover](Closed.png) · [Assembly STEP](RigSwitch06.step) · [Assembly instructions](BUILD.md) · [Русская инструкция](RU.md)

## Start with fit, not a powered test

1. Isolate the switch from the station. Leave the knob installed.
2. Print **Fit10.3mf** at 100% in millimetres. It contains six marked gauges, two loose fitting frames, a motor faceplate and a shaft gauge. Slice for your own machine.
3. Test the actual grip in every detent. Check clearance for cables, screws and the switch panel. The frames are dimensional gauges only. They cannot carry the drive.
4. Try the [manual gear bench](RigSwitch_05_Bench.3mf) independently of the radio. Check for lift, backlash and tight spots in both directions.
5. Read [BUILD.md](BUILD.md) before printing the cartridge. Report measurements, print settings and test results in [Issues](https://github.com/rigplane/rigswitch/issues).

| Target | Candidate slots, mm | Gauge identification |
|---|---|---|
| OPEK CX-5 | 10 / 12 / 14 | 1 / 2 / 3 holes on one side |
| Alpha Delta DELTA-4 | 13 / 15 / 17 | Same code plus one hole opposite |

All slots are 39 mm long. Identical one-hole groups on opposite sides mean 13 mm. Dimensions are provisional. No part requires removing the original knob or opening a switch.

## Design files

The editable v0.6 source is in [build.py](build.py) and [gears.py](gears.py). The [complete source package](RigSwitch-0.6.zip) includes six generations, print-oriented STL files, neutral 3MF plates, assembly meshes, scripts for Fusion and test results. The STEP assembly contains faceted solids. Change dimensions in the generator, then rebuild.

| Revision | What it tests |
|---|---|
| 0.1–0.3 | Initial dimensions, spur gears and grip trials. Historical designs only. |
| 0.4 | Three horizontal layouts on both switch bodies and two fit gauges. |
| 0.5 | Hand-driven bevel bench with two spacer options. |
| 0.6 | Motor plate, enclosure, paired output shafts and washers, knob cups and removable XIAO tray. |

## Validation

For each v0.6 spacer the nominal tooth phase cleared 181 sampled positions over one tooth period. Both deliberately misaligned controls intersected at all 181 positions. This is a numerical surface test. Torque, fit, heat, wear, RF compatibility and print tolerances remain unverified. The suggested ESP32 module is a mechanical allowance only. No driver, PCB or firmware is included.

## Open hardware

Copyright 2026 RigSwitch contributors. Licensed under [CERN-OHL-S-2.0](LICENSE). This covers the mechanical design, its source generators, drawings and accompanying build information. Source location is <https://github.com/rigplane/rigswitch>. Keep the notices and identify any modifications when redistributing. Independent amateur radio project, unaffiliated with the switch manufacturers. No warranty.

# Rebuilding RigSwitch

[Print-ready files](../print/) · [STEP exports](../cad/) · [Historical packages](../archive/)

Use Python 3.11 or later in a virtual environment. Run the commands below from the repository root. The two generator directories are self-contained so each can be used separately. They share the same Python dependencies.

```sh
python3 -m pip install -r source/v07/requirements.txt
(
  cd source/v07
  python3 build.py
  python3 top_washer.py
  python3 pinion_guide.py
  python3 cx5_fit.py
  python3 delta_fit.py
  python3 world.py
  python3 audit.py
  python3 exchange.py
)
(
  cd source/v08
  python3 delta08.py
  python3 world.py
  python3 audit08.py
  python3 exchange.py
  python3 deep.py
  python3 export.py
)
```

| Design | Edit | Generated files |
|---|---|---|
| Gearbox 0.7 | [build.py](v07/build.py), [gears.py](v07/gears.py) | Full07, Stand07 and RigSwitch07.step |
| Optional retainer and marking fixture | [top_washer.py](v07/top_washer.py), [pinion_guide.py](v07/pinion_guide.py) | TopWasher16 and PinionGuide07 |
| DELTA-4 grip gauge | [delta_fit.py](v07/delta_fit.py) | D4_13 from Fit10 |
| CX-5 grip gauges | [cx5_fit.py](v07/cx5_fit.py) | CX5Fit with the original 12 and 14 mm gauges |
| DELTA-4 frame | [delta08.py](v08/delta08.py) | Frame08, original Delta08 and Delta08.step |
| DELTA-4 cups 0.8.2 | [deep.py](v08/deep.py), [export.py](v08/export.py) | Deep14, Relief10, CupPair082 and CupPair082.step |

Each script writes into its own working directory. Local **Print** folders include development parts. Publish current builds in [print](../print/), reusable gauges in [calibration](../calibration/) and pending trials in [experiments](../experiments/). The original CX5 width gauge is from hardware/v04 in the [0.7.1 snapshot](../archive/). The v0.8 assembly uses the original short cup as a reference. Compare the replacement cups in [CupPair082.step](../cad/CupPair082.step).

Run world.py before using the corresponding RigSwitch script in Fusion. The generated **Assembly** folders include reference objects in assembly coordinates. Keep these separate from printable meshes. STEP files are faceted solids. The Fusion scripts and STEP imports have not been verified in Fusion.

For the C++ mesh checks, see the [gearbox test instructions](../docs/gearbox.md#rebuild). The [archived v0.7.1 reports](../docs/validation/v07/) predate the extra washer and CX-5 gauges. From the repository root, verify the tracked files with `shasum -a 256 -c SHA256SUMS`.

## Controller and sensor mounts 0.9

Run from [source/v09](v09/) after the v0.8 assembly build above. The bridge check uses those assembly meshes. The plate builder reuses the repository's neutral 3MF writer.

```sh
cd source/v09
python3 -m pip install -r requirements.txt
python3 magnet_cap.py
python3 mounts.py
python3 verify_fit.py
python3 plates.py
```

For the optional [Letter template](../docs/Controller09.pdf), set `RIGSWITCH_FONT` to the path of a Cyrillic TrueType font and run `python3 template.py`. For the [encoder assembly sheets](../docs/EncoderAssembly09.pdf), also set `RIGSWITCH_BOLD` to a bold Cyrillic TrueType font and run `python3 encoder_guide.py`. Find the generated PDF in `Print/`. See [assembly and assumptions](../docs/controller.md).

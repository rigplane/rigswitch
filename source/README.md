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
| CX-5 grip gauges | [cx5_fit.py](v07/cx5_fit.py) | CX5Fit with the original 12 and 14 mm gauges |
| DELTA-4 frame | [delta08.py](v08/delta08.py) | Frame08, original Delta08 and Delta08.step |
| DELTA-4 cups 0.8.2 | [deep.py](v08/deep.py), [export.py](v08/export.py) | Deep14, Relief10, CupPair082 and CupPair082.step |

Each script writes into its own working directory. Local **Print** folders include development parts. Publish only selected plates and individual STLs in [print](../print/). The original CX5 width gauge is from hardware/v04 in the [0.7.1 snapshot](../archive/). The v0.8 assembly uses the original short cup as a reference. Compare the replacement cups in [CupPair082.step](../cad/CupPair082.step).

Run world.py before using the corresponding RigSwitch script in Fusion. The generated **Assembly** folders include reference objects in assembly coordinates. Keep these separate from printable meshes. STEP files are faceted solids. The Fusion scripts and STEP imports have not been verified in Fusion.

For the C++ mesh checks, see the [gearbox test instructions](../docs/gearbox.md#rebuild). The [archived v0.7.1 reports](../docs/validation/v07/) predate the extra washer and CX-5 gauges. From the repository root, verify the tracked files with `shasum -a 256 -c SHA256SUMS`.

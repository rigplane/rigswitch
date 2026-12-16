# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Derive candidate JLC assembly files from the catalog snapshot and placement."""

from design import *
import csv
from collections import defaultdict

# JLCPCB library zero angles, checked visually on both faces on 2026-12-16.
# Corrections are relative to the design rotations and tied to these exact parts.
# A changed LCSC part, orientation or mounting side requires another preview.
jlc_offsets = {
    499458: -90,   # AS5600
    705366: -90,   # TMC2226
    465732: -90,  # TCA9555
    311983: -90,   # TPS54302
    7519: -90,     # USBLC6
    7840: 180,     # OR gate
    10425: 180,    # Schmitt trigger
    2286: -90,     # red LED
    165948: 180,   # USB-C receptacle
    2836437: 180,  # polarized bulk capacitor
}

buy = defaultdict(list)
for a in parts.values():
    if a.code:
        buy["C" + str(a.code)].append(a)
with open("sourcing.csv") as f:
    spec = {row["LCSC"]: row for row in csv.DictReader(f)}
assert set(spec) == set(buy)
with open("BOM.csv", "w") as f, open("CPL.csv", "w") as g, open("THT.csv", "w") as h:
    bom, pos, manual = [csv.writer(x, lineterminator="\n") for x in (f, g, h)]
    bom.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
    pos.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
    manual.writerow(["Designator", "MPN", "LCSC Part #", "Side", "Process"])
    for key, group in buy.items():
        data = spec[key]
        assert len(group) == int(data["Per board"])
        assert int(data["JLC stock"]) >= 5 * len(group)
        a = group[0]
        package = {
            "U1": "SOIC8",
            "U2": "WROOM-1",
            "U3": "HTSSOP28-EP",
            "U4": "TSSOP24",
            "U5": "SOT23-6",
            "U6": "SOT23-6",
            "U7": "SC70-5",
            "U8": "SC70-5",
            "J1": "PJ-102A",
            "J2": "TYPE-C-31-M-12",
            "J3": "XH-4",
            "J4": "XH-3",
            "U9": "SC70-5",
            "U10": "SC70-5",
            "D9": "SOD-523",
            "D10": "SOD-523",
            "L1": "0530",
            "F1": "1812",
            "C12": "D6.3",
            "D7": "SMB",
            "D8": "SMB",
            "R9": "1206",
            "R10": "1206",
            "C17": "0805",
            "C22": "0805",
            "C23": "0805",
            "C20": "0805",
            "C21": "0805",
        }.get(a.ref, "6x6-SMD" if a.ref.startswith("SW") else "0603")
        bom.writerow([data["MPN"], ",".join(t.ref for t in group), package, key])
        for t in group:
            # JLC locates C6034714 by the pin-row datum. Its preview already
            # offsets the WROOM body toward the antenna by about 3.05 mm.
            side = "Bottom" if t.side else "Top"
            angle = (t.rot + jlc_offsets.get(t.code, 0)) % 360
            pos.writerow([t.ref, f"{t.x:.3f}mm", f"{63.6 - t.y:.3f}mm", side, angle])
            if data["Mode"] == "manualWeld":
                manual.writerow(
                    [
                        t.ref,
                        data["MPN"],
                        key,
                        side,
                        "JLC manual assembly or fit after reflow",
                    ]
                )
print(len(buy), "lines,", sum(map(len, buy.values())), "placements")

with open("BOM.csv") as f, open("CPL.csv") as g, open("THT.csv") as h:
    bom_rows = list(csv.DictReader(f))
    refs = [name for row in bom_rows for name in row["Designator"].split(",")]
    positions = list(csv.DictReader(g))
    placed = [row["Designator"] for row in positions]
    expected = {
        "U1": 270, "U2": 0, "U3": 0, "U4": 270, "U5": 270, "U6": 270,
        **{f"U{i}": 180 for i in range(7, 11)},
        **{f"D{i}": 0 for i in range(1, 7)},
        "C12": 0, "J2": 90,
    }
    angles = {r["Designator"]: int(r["Rotation"]) for r in positions}
    assert expected.items() <= angles.items(), "Repeat JLC placement review"
    module = next(r for r in positions if r["Designator"] == "U2")
    assert (module["Mid X"], module["Mid Y"], module["Layer"]) == (
        "27.000mm", "47.350mm", "Top"
    )
    assert (
        sorted(refs)
        == sorted(placed)
        == sorted(a.ref for a in parts.values() if a.code)
    )
    assert sorted(row["Designator"] for row in csv.DictReader(h)) == ["J1", "J3", "J4"]
    for row in bom_rows:
        for name in row["Designator"].split(","):
            assert row["LCSC Part #"] == "C" + str(parts[name].code)
            if name in ("C17", "C22", "C23"):
                assert row["Footprint"] == "0805"

with open("drawings.csv") as f:
    index = list(csv.DictReader(f))
    assert len(index) == len(buy) == 36 and len(positions) == 89
    assert {r["LCSC"] for r in index} == set(buy)
    for row in index:
        key = row["LCSC"]
        assert row["MPN"] == spec[key]["MPN"], key
        assert sorted(row["Designators"].split(",")) == sorted(a.ref for a in buy[key]), key
    assert sum(row["Layer"] == "Bottom" for row in positions) == 23

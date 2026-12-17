# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Build a quotation-only package from the KiCad 10 output of verify.sh."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED


def require(ok, what):
    if not ok:
        raise ValueError(what)


def build(base):
    cam = base / "gerbers"
    job = json.loads((cam / "RigSwitch-job.gbrjob").read_text())
    g = job["GeneralSpecs"]
    require((g["ProjectId"]["Revision"], g["LayerNumber"], g["BoardThickness"],
             g["Finish"]) == ("A5.8", 4, 1.6, "ENIG"), "Fabrication defaults changed")
    stack = [x["Thickness"] for x in job["MaterialStackup"]
             if x["Type"] in ("Copper", "Dielectric")]
    require(stack == [.035, .2104, .0152, 1.065, .0152, .2104, .035], "Check 7628 stack")
    # The job file reports plotted stroke bounds. Use the profile centreline.
    edge = (cam / "RigSwitch-Edge_Cuts.gm1").read_text()
    xy = re.findall(r"^X(-?\d+)Y(-?\d+)D0[12][*]", edge, re.M)
    bounds = [(min(axis), max(axis)) for axis in zip(*(map(int, p) for p in xy))]
    require(bounds == [(0, 66000000), (0, 63600000)], "Check edge origin and size")
    # Verify filled/capped flags survived the KiCad save, then check drill coordinates.
    pcb = (base / "RigSwitch.kicad_pcb").read_text()
    vias = re.findall(r"(?ms)^\t\(via\s.*?^\t\)$", pcb)
    vip = {("48.35", "47.95"), ("48.35", "49.25"), ("49.65", "47.95"), ("49.65", "49.25")}
    found = set()
    for v in vias:
        if "(capping yes)" in v or "(filling yes)" in v:
            require(all(s in v for s in ['(net "GND")', '(drill 0.3)', '(capping yes)',
                                         '(filling yes)']), "VIPPO mismatch")
            x, y = map(float, re.search(r"\(at ([\d.]+) ([\d.]+)\)", v).groups())
            found.add((f"{x-100:.2f}", f"{128.6-y:.2f}"))
    require(len(vias) == 174 and found == vip, "Check U3 thermal array")
    drill = (cam / "RigSwitch-PTH.drl").read_text()
    require("T1C0.300" in drill, "Check via tool")
    points = re.findall(r"^X([\d.]+)Y([\d.]+)$", drill.split("\nT1\n")[1].split("\nT")[0], re.M)
    require(len(points) == 174 and vip.issubset(points), "Missing VIPPO drill")
    notes = Path("traveler.txt").read_text()
    require(all(f"({x},{y})" in notes for x,y in vip), "Traveler coordinates")
    require(all(s in notes for s in ["VIPPO", "ENIG", "Bottom SMT first", "Top SMT second",
              "exactly one", "235-250", "hand solder J1, J3, C12"]), "Process instructions")
    with open("CPL.csv", newline="") as stream:
        cpl = list(csv.DictReader(stream))
    manual = {"J1", "J3", "C12"}
    with open("THT.csv", newline="") as stream:
        parts = list(csv.DictReader(stream))
    require({p["Designator"] for p in parts} == manual and len(parts)==3 and
            all(p["Process"]=="Hand solder after both SMT passes" for p in parts),
            "Manual placement process")
    require(len(cpl)==len({p["Designator"] for p in cpl})==74, "Duplicate/missing part")
    notes += "\nPLACEMENT GROUPS FOR CROSS-CHECK ONLY\n"
    for layer, ext, count in [("Bottom","gbp",12), ("Top","gtp",59)]:
        selected = {r["Designator"] for r in cpl if r["Layer"] == layer}
        require(selected & manual == (manual if layer=="Bottom" else set()), "Manual side")
        smt = selected - manual
        paste = next(cam.glob("*."+ext)).read_text()
        require(set(re.findall(r"%TO.C,([^*]+)",paste)) == smt and len(smt)==count,
                "CPL / paste mismatch on "+layer)
        require(("U2" in smt) == (layer=="Top"), "Module reflow order")
        notes += f"{layer} SMT ({count})  " + " ".join(sorted(smt)) + "\n"
    notes += "Bottom manual (3)  C12 J1 J3\n"
    files = [cam / x["Path"] for x in job["FilesAttributes"]]
    require(len(files)==11 and {p.suffix for p in files} ==
            set(".gtl .g1 .g2 .gbl .gts .gbs .gto .gbo .gtp .gbp .gm1".split()),
            "Wrong CAM layers")
    files += [cam / ("RigSwitch-"+k+".drl") for k in ("PTH", "NPTH")]
    out = base / "review"
    out.mkdir(exist_ok=True)
    payload = out / "RigSwitch-A58-R1-Gerber.zip"
    with ZipFile(payload,"w",ZIP_DEFLATED) as z:
        for p in files:
            require(p.stat().st_size > 100, p.name)
            z.write(p,p.name)
    with ZipFile(payload) as z:
        require(z.testzip() is None and len(z.namelist())==13, "Invalid CAM archive")
    for f in ("BOM.csv", "CPL.csv"):
        (out/f).write_bytes(Path(f).read_bytes())
    (out/"Process-HOLD.txt").write_text(notes)
    manifest = [payload, out/"BOM.csv", out/"CPL.csv", out/"Process-HOLD.txt"]
    (out/"SHA256SUMS").write_text("".join(sha256(p.read_bytes()).hexdigest()+
                                        "  "+p.name+"\n" for p in manifest))
    print("Review only. ENIG, 7628, four capped vias and assembly groups checked.")


if __name__ == "__main__":
    build(Path(sys.argv[1]))

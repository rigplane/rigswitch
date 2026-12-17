# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Independent dimensional and connectivity invariants for A5."""

from design import *
from itertools import combinations
from math import hypot


def gap(a, b):
    x = abs(a.x - b.x) - (a.w + b.w) / 2
    y = abs(a.y - b.y) - (a.h + b.h) / 2
    return hypot(max(x, 0), max(y, 0)) if x > 0 or y > 0 else max(x, y)


for a in parts.values():
    a.w, a.h = a.size
for a, b in combinations(parts.values(), 2):
    if a.side == b.side or "H" in (a.ref[0], b.ref[0]):
        assert gap(a, b) >= 0, (a.ref, b.ref)
    for p in a.pads:
        for q in b.pads:
            if a.side == b.side or p.dr or q.dr:
                assert gap(p, q) >= 0.15, (a.ref, b.ref)
for ref, x, y in [
    ("U1", 46, 31.8),
    ("H1", 8.5, 54.3),
    ("H2", 8.5, 9.3),
    ("H3", 62, 59.2),
    ("H4", 62, 4.4),
    ("SW6", 56, 49.8),
] + [(f"SW{i + 1}", 8 + 12 * i, 32.8) for i in range(5)]:
    assert (parts[ref].x, parts[ref].y) == (x, y)


def pin(ref, n):
    return parts[ref].pads[n - 1].net


assert [pin("U1", i) for i in (1, 2, 4, 6, 7, 8)] == [V, V, G, "SDA", "SCL", G]
assert [pin("U2", i) for i in (18, 17, 13, 14, 3, 4, 15)] == [
    "ENN",
    "STEP",
    "DM",
    "DP",
    "SDA",
    "PANEL_INT",
    "VM_ADC",
]
assert pin("U3", 2) == pin("U2", 18) == pin("R13", 1) == "ENN"
assert pin("R13", 2) == V and parts["R13"].val == "4k7"
assert "J4" not in parts
assert (parts["U2"].code, parts["U3"].code) == (2934560, 2150710)
for n, r, name in [(16, 4, "DIR"), (4, 2, "PANEL_INT"), (8, 3, "BOOT")]:
    ref = f"R{r}"
    assert pin("U2", n) == pin(ref, 1) == name
    assert pin(ref, 2) == V and parts[ref].val == "10k"
assert pin("U2", 6) == pin("R8", 1) == "TMC_TX"
assert pin("U2", 5) == pin("R8", 2) == pin("U3", 14) == "TMC_RX"
assert pin("U4", 10) == pin("U3", 11) == "DIAG"
assert pin("U2", 10) == pin("U3", 20) == "STDBY"
assert pin("U2", 7) == pin("U4", 22) == pin("R6", 1) == pin("U1", 7) == "SCL"
assert pin("R6", 2) == V and parts["R6"].val == "4k7"
assert pin("U2", 16) == pin("U3", 19) == "DIR"
assert pin("R29",1)==M and pin("R29",2)==pin("R30",1)==pin("C29",1)==pin("U2",15)
assert pin("C29",2)==pin("R30",2)==G
assert [parts[r].val for r in ("R29","R30","C29")]==["100k","10k","100n"]
assert 15.0 * 10.1 / (99 + 10.1) < 1.4
assert all(pin("U2", i) == G for i in range(19, 28))
assert [pin("U3", i) for i in range(1, 30)] == [
    "B2", "ENN", G, "CP0", "CP1", "VCP", G, "V5", G, G, "DIAG", "", G,
    "TMC_RX", V, "STEP", "VREF", G, "DIR", "STDBY", "A2", M, "RA", "A1", "", "B1", "RB", M, G
]
assert [(p.x, p.y) for p in parts["U3"].pads[::7]] == [
    (47.5, 17.5), (51.5, 16.5), (50.5, 12.5), (46.5, 13.5), (49, 15)
]
assert all(abs(abs(x - 49) - .65) < 1e-6 and abs(abs(y - 15) - .65) < 1e-6
           for x, y in thermal_vias)
# XUNPU DC-005-A200, centre pin 4 on drawing, pad 1 in project.
jack = parts["J1"]
assert jack.side == 1 and jack.rot == 180
assert [(p.name, p.net, p.x, p.y) for p in jack.pads] == [
    ("TIP", "RAW", 12.8, 19.8), ("SLEEVE", G, 6.6, 19.8), ("NC", "", 10.1, 15.1)
]
assert [p.dr for p in jack.pads] == [[0.8, 3], [0.8, 3], [3, 0.8]]
# Contact 4 on the supplier circuit is project pad 1. Bottom reflects Y.
assert [(round(p.x + 1, 2), round(19.8 - p.y, 2)) for p in jack.pads] == [
    (13.80, 0), (7.60, 0), (11.10, 4.70)
]
assert pin("F1", 1) == "RAW" and pin("F1", 2) == pin("D7", 2) == "FUSED"
assert pin("D7", 1) == M
assert [pin("J3", i) for i in range(1, 5)] == ["B1", "B2", "A1", "A2"]
assert {a.ref for a in parts.values() for p in a.pads if p.net == "VBUS"} == {
    "U6",
    "J2",
    "C16",
}
assert (parts["U4"].val, parts["U4"].code) == ("TCA9555PWR(UMW)", 42420608)
assert [pin("U4", i) for i in (1, 2, 3, 12, 21, 22, 23, 24)] == [
    "PANEL_INT", G, G, G, G, "SCL", "SDA", V
]
assert all(not pin("U4", i) for i in (11, 19, 20))
assert pin("U5", 4) == pin("R27", 1) == pin("R28", 1) == "FB"
assert pin("R27", 2) == V and pin("R28", 2) == G
assert (parts["C28"].val, parts["C28"].code) == ("47p", 1671)
assert [pin("C28", i) for i in (1, 2)] == ["FB", V]
assert (parts["R27"].val, parts["R27"].code) == ("100k", 25803)
assert (parts["R28"].val, parts["R28"].code) == ("22k", 31850)
assert 3.30 < 0.596 * (1 + 100 / 22) < 3.31
for i in range(1, 7):
    assert pin("U4", i + 3) == pin(f"SW{i}", 1) == pin(f"SW{i}", 2) == f"K{i}"
    assert pin("U4", i + 12) == pin(f"D{i}", 2) == f"L{i}"
from collections import Counter

counts = Counter(p.net for a in parts.values() for p in a.pads if p.net)
assert all(count >= 2 for count in counts.values()), counts
assert counts["ENN"] == 4
assert [pin(f"TP{i}",1) for i in range(11,15)] == ["ENN", "STEP", G, M]
assert pin("TP11",1)==pin("U3",2) and pin("TP12",1)==pin("U3",16)
assert pin("TP14",1)==pin("D7",1)
for n, tp, name in [(11, 8, "UART_RX"), (12, 9, "UART_TX")]:
    assert pin("U2", n) == pin(f"TP{tp}", 1) == name and counts[name] == 2
assert pin("TP10", 1) == G and pin("TP5", 1) == "TMC_RX"
assert parts["C7"].val == "22n" and parts["C7"].code == 77571
assert parts["C8"].val == "100n"
assert pin("U3", 29) == G and len(set(thermal_vias)) == 4
assert all(abs(x - 49) <= 1.5 and abs(y - 15) < 0.66 for x, y in thermal_vias)
routes = [l.split() for l in Path("copper.txt").read_text().splitlines()]
assert (VIA_DIAMETER, VIA_DRILL) == (0.60, 0.30)
assert sum(row[1] == "v" for row in routes) + len(thermal_vias) == 174
for phase in ["A1", "A2", "B1", "B2", "RA", "RB", M]:
    assert min(float(r[-1]) for r in routes if r[0] == phase and r[1] != "v") >= 0.30
assert sum(1 for r in routes if r[:2] == [M, "1"] and float(r[-1]) >= 1.05) >= 6
assert sum(1 for r in routes if r[:2] == [M, "v"]) >= 6

# Match both Type-C branches. Each net includes one equal-length mirror link.
def usb_length(*names):
    return sum(hypot(int(r[2])-int(r[4]), int(r[3])-int(r[5])) / 10
               for r in routes if r[0] in names and r[1] != "v")


dp = usb_length("USBP", "DP")
dm = usb_length("USBM", "DM")
assert abs(dp - dm) < 0.10, (dp, dm)
for name, x, y in [("USBP", 147, 307), ("USBM", 152, 294)]:
    assert [name, "1", str(x), "426" if x == 147 else "438", str(x), str(y), "0.26"] in routes
    vias = [(int(r[2]), int(r[3])) for r in routes if r[:2] == [name, "v"]]
    assert len(vias) == 1
    u, v = vias[0]
    assert sum(hypot(u-int(r[2]), v-int(r[3])) <= 16
               for r in routes if r[:2] == [G, "v"]) >= 2
print(f"USB copper length difference {abs(dp-dm):.3f} mm")
for ref in ("J3",):
    pp = parts[ref].pads
    assert all(q.x - p.x == 2.5 for p, q in zip(pp, pp[1:]))
    assert all(p.dr == [1, 1] for p in pp)
for ref in ("D7", "D8"):
    assert parts[ref].size == (3.9, 7.0)
assert parts["C12"].code == 122240 and parts["C12"].side == 1
assert [(p.net, p.x, p.y, p.dr) for p in parts["C12"].pads] == [
    (M, 42.1, 14.7, [1, 1]), (G, 39.6, 14.7, [1, 1])
]
assert jack.code == 720557
# All plated via drills generated by the router must clear exposed SMD pads.
# Only the separate, explicitly capped thermal array may be in-pad.
for n, layer, *row in routes:
    x, y = [int(i) / 10 for i in row[:2]]
    if layer == "v":
        for a in parts.values():
            for p in a.pads:
                if not p.dr:
                    assert (
                        hypot(
                            max(abs(x - p.x) - p.w / 2, 0),
                            max(abs(y - p.y) - p.h / 2, 0),
                        )
                        >= VIA_DRILL / 2
                    ), (a.ref, x, y)
    if n != G and layer in ("1", "v"):
        u, v = (x, y) if layer == "v" else [int(i) / 10 for i in row[2:4]]
        radius = VIA_DIAMETER / 2 if layer == "v" else float(row[-1]) / 2
        # Sample at most 0.05 mm apart, leaving one interval as margin.
        steps = max(1, int(hypot(u - x, v - y) * 20) + 1)
        for i in range(steps + 1):
            X, Y = x + (u - x) * i / steps, y + (v - y) * i / steps
            assert (
                hypot(max(abs(X - 49) - 1.75, 0), max(abs(Y - 15) - 1.75, 0))
                > radius + 0.05
            ), (n, X, Y)
# Drawing-based dimensions are checked independently of the library generator.
import silk

for a in parts.values():
    if not a.ref.startswith(("H", "TP")):
        labels = silk.back if a.side else silk.front
        assert sum(text[0] == a.ref for text in labels) == 1, a.ref
for i in range(1, 7):
    sw = parts[f"SW{i}"].pads
    assert all((p.w, p.h) == (1.45, 1.0) for p in sw)
    assert round(sw[1].x - sw[0].x, 3) == 7.95
    assert round(sw[2].y - sw[0].y, 3) == 4.5
    led = parts[f"D{i}"].pads
    assert round(led[0].x - led[1].x, 3) == 1.4
    assert all((p.w, p.h) == (0.7, 0.7) for p in led)
for ref, width, height, pitch in [
    ("D7", 2.8, 2.4, 4.6), ("D8", 2.8, 2.4, 4.6),
    ("F1", 1.78, 3.15, 5.23), ("L1", 2, 2.5, 5),
]:
    p, q = parts[ref].pads
    assert (p.w, p.h) == (q.w, q.h) == (width, height)
    assert round(hypot(p.x - q.x, p.y - q.y), 3) == pitch
for ref, count in [("J1", 3), ("J2", 4)]:
    slots = [p.dr for p in parts[ref].pads if p.dr and p.dr[0] != p.dr[1]]
    assert len(slots) == count and all(max(s) >= 2 * min(s) for s in slots)
# C165948, TYPE-C-31-M-12. Datum is the peg axis, x grows into the PCB.
j = parts["J2"]
assert (j.code, j.side, j.rot) == (165948, 1, 270)
lands, stakes, pegs = j.pads[:12], j.pads[12:16], j.pads[16:]
assert [p.name for p in lands] == "A1B12 A4B9 B8 A5 B7 A6 A7 B6 A8 B5 B4A9 B1A12".split()
assert [p.net for p in lands] == [G,"VBUS","","CC1","USBM","USBP","USBM","USBP","","CC2","VBUS",G]
assert len(pegs)==2 and all(p.dr == [.65,.65] and p.x==5.306 for p in pegs)
datum = pegs[0].x
assert all(round(abs(p.y-j.y),3)==2.9 for p in pegs)
assert round((.65-.50)/2 - abs(5.80-5.78)/2,3)==.065
assert {round(p.x-datum,3) for p in stakes}=={.50,-3.68}
assert all(round(abs(p.y-j.y),3)==4.325 and p.net==G for p in stakes)
assert [p.dr for p in stakes]==[[1.7,.75],[1.5,.75]]*2
# Tail root at 7.35 - 6.28, free end 0.40 +/-0.10 beyond root.
# Both nominal longitudinal extremes fit, even with a 0.10 mm relative shift.
for p, off in zip(lands,[3.2,2.4,1.75,1.25,.75,.25,-.25,-.75,-1.25,-1.75,-2.4,-3.2]):
    assert round(p.y-j.y,3)==off
    assert p.h==(.6 if abs(off)>2 else .3) and p.w==1.3
    assert round(p.x-datum,3)==1.268
    assert p.x-p.w/2 < datum+7.35-6.28-.10
    assert p.x+p.w/2 > datum+7.35-6.28+.50+.10
assert round(6.28-datum,3)==.974
print("A5.8 geometry, nets, motor, UART, J1, J2 and panel checks passed")

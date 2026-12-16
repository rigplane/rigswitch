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
assert [pin("U2", i) for i in (8, 9, 13, 14, 20, 21, 27)] == [
    "RUN_N",
    "STEP",
    "DM",
    "DP",
    "SDA",
    "SCL",
    "DIR",
]
assert (
    pin("U3", 5) == pin("U8", 4) == "ENN" and pin("U7", 4) == pin("U8", 1) == "STOP_N"
)
assert [pin("U7", 1), pin("U7", 2), pin("U8", 2)] == ["RUN_N", "RX_OK_N", "ALLOW_N"]
assert [pin("J3", i) for i in range(1, 5)] == ["B1", "B2", "A1", "A2"]
assert {a.ref for a in parts.values() for p in a.pads if p.net == "VBUS"} == {
    "U6",
    "J2",
    "C16",
}
assert 3.25 < 0.596 * (1 + 1500 / 330) < 3.35
for i in range(1, 7):
    assert pin("U4", i + 3) == pin(f"SW{i}", 1) == pin(f"SW{i}", 2) == f"K{i}"
    assert pin("U4", i + 12) == pin(f"D{i}", 1) == f"L{i}"
print("A5 geometry, control signals, input permissions and panel checks passed")

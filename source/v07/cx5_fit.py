"""Reproduce the two v0.6 CX-5 grip gauges that passed the initial width test.
RigSwitch contributors, CERN-OHL-S-2.0. The hole count identifies each width.
"""
from build import add, disk, keyway, plate, slab

if __name__ == "__main__":
    for width, holes in [(12, 2), (14, 3)]:
        marks = [disk(i * 4, 14, 1.12, 18) for i in range(holes)]
        add(f"CX_{width}", slab(disk(0, 0, 23.5, 96), 0, 2, [keyway(width)] + marks))
    plate("CX5Fit", [["CX_12", "CX_14"]])

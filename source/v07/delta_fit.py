"""Rebuild the narrow DELTA-4 Fit10 gauge. RigSwitch, CERN-OHL-S-2.0."""
from build import add, disk, keyway, slab

if __name__ == "__main__":
    marks = [disk(0, y, 1.12, 18) for y in (14, -14)]
    add("D4_13", slab(disk(0, 0, 23.5, 96), 0, 2, [keyway(13)] + marks))

"""RigSwitch 0.7 bench accessory. CERN-OHL-S-2.0.
Run beside the 0.7 build.py, gears.py and output.py after installing the
requirements. The optional printed washer belongs on top of Gear54.
The lower thrust ring stays in place. Unpowered hand tests only.
"""
from math import cos, pi
from build import disk, slab, HUB
from output import add

OUTSIDE = 16.0
BORE = 3.4
THICKNESS = 2.4

if __name__ == '__main__':
    # The polygon's apothem determines the minimum overlap at a hex corner.
    overlap = OUTSIDE / 2 * cos(pi / 96) - HUB / (2 * cos(pi / 6))
    assert overlap > 2.0
    assert BORE * cos(pi / 72) > 3.0
    part = slab(disk(0, 0, OUTSIDE / 2, 96), 0, THICKNESS,
                [disk(0, 0, BORE / 2, 72)])
    add('TopWasher16', part)
    print(f'Nominal minimum corner overlap: {overlap:.3f} mm')

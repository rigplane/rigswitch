"""RigSwitch v0.9 dry-fit fixtures, mm, CERN-OHL-S-2.0.
Print the arm and lid flat and TWO identical posts upright. No supports.
All carrier coordinates refer to the top view with USB on the left.
"""
from pathlib import Path

import manifold3d as md
import numpy as np
import trimesh

M = md.Manifold
OUT = Path("Print")
PITCH = 2.54
COLS, ROWS = 32, 20
L, W, H = 108, 68, 41.6
WALL, FLOOR, PCB, LID = 2.4, 3.6, 9.6, 2.4
X0, Y0 = 5, (W - ROWS * PITCH) / 2
BOARD_HOLES = [(X0 + (c + .5)*PITCH, Y0 + (r + .5)*PITCH)
               for c in (1, COLS-2) for r in (1, ROWS-2)]
LID_HOLES = [(x, y) for x in (4.3, L-4.3) for y in (4.3, W-4.3)]
LEADS = (16, 34, 52)
SENSOR_PITCH = 17.0   # estimated, make a paper check first
POST_X, POST_Y = -26, 24
DECK, ARM_Z = 4, 35
ARM_T = 4


def block(x, y, z, dx, dy, dz):
    return M.cube((dx, dy, dz)).translate((x, y, z))


def pin(x, y, bottom, top, d):
    return M.cylinder(top-bottom, d/2, quality=64).translate((x, y, bottom))


def rounded(x, y, z, dx, dy, dz, r):
    return M.batch_hull([pin(a, b, z, z+dz, 2*r)
                         for a in (x+r, x+dx-r) for b in (y+r, y+dy-r)])


def box():
    part = rounded(0, 0, 0, L, W, H, 4.3)
    part -= rounded(WALL, WALL, FLOOR, L-2*WALL, W-2*WALL, H, 1.9)
    for x, y in LID_HOLES:
        part += pin(x, y, FLOOR-.4, H, 7.6)
        part -= pin(x, y, H-12, H+1, 2.56)
    for x, y in BOARD_HOLES:
        part += pin(x, y, FLOOR-.4, PCB, 6.4)
        part -= pin(x, y, 1.4, PCB+1, 2.05)
    # Open edge notches close with the lid tongues. Seat all leads before closing.
    part -= block(-1, W/2-10, 8, WALL+2, 20, H)
    for y in LEADS:
        part -= block(L-WALL-1, y-6, 6, WALL+2, 12, H)
        # One narrow tie loop per cable. Recess the outside of the loop.
        for sy in (-5, 5):
            part -= block(93, y+sy-1, -1, 4.4, 2, FLOOR+2)
        part -= block(92.8, y-6.5, -1, 4.8, 13, 2.4)
    for x in range(16, 83, 6):
        for y in (6, W-17):
            part -= rounded(x, y, -1, 2.6, 11, FLOOR+2, 1.2)
    return part


def lid():
    # z=0 is the outside face, printed on the bed.
    part = rounded(0, 0, 0, L, W, LID, 4.3)
    for x, y in LID_HOLES:
        part -= pin(x, y, -1, LID+1, 3.5)
    part += block(0, W/2-9.6, LID-.4, WALL, 19.2, H-26+.4)
    for y in LEADS:
        part += block(L-WALL, y-5.6, LID-.4, WALL, 11.2, H-16+.4)
    for x in range(12, 99, 6):
        for y in (11, 37):
            part -= rounded(x, y, -1, 3.0, 20, LID+2, 1.4)
    return part


def post():
    # Replaces one M3x10 under its head with M3x12 into Left16.
    # Top of flange + 3 mm screw head is below the 11.6 mm wheel floor.
    part = rounded(-31, -4, 0, 19.0, 8, 2.4, 3.5)
    part += rounded(-31, -4, 0, 10, 8, ARM_Z-DECK, 2)
    part -= pin(-16, 0, -1, 4, 3.5)
    return part - pin(POST_X, 0, ARM_Z-DECK-11, ARM_Z-DECK+1, 2.56)


def arm():
    ends = [pin(POST_X, s*POST_Y, 0, ARM_T, 10) for s in (-1, 1)]
    part = M.batch_hull(ends + [rounded(-12.5, -12.5, 0, 25, 25, ARM_T, 2)])
    for s in (-1, 1):
        part -= pin(POST_X, s*POST_Y, -1, ARM_T+1, 4.6)
        for t in (-1, 1):
            part -= pin(s*SENSOR_PITCH/2, t*SENSOR_PITCH/2, -1, ARM_T+1, 1.65)
    # J1 solder / straight header opening, centred on the +Y side.
    part -= block(-6.9, 3.8, -1, 13.8, 5.6, ARM_T+2)
    for y in (-8, 8):
        for x in (-22, -16):
            part -= block(x-1, y-1.8, -1, 2, 3.6, ARM_T+2)
    return part


def clear(solid, other, label):
    overlap = (solid ^ other).volume()
    assert overlap < 1e-5, (label, overlap)


def check(base, cover, leg, bridge):
    fitted = cover.mirror((0, 0, 1)).translate((0, 0, H+LID))
    clear(base, fitted, 'lid')
    board = block(X0, Y0, PCB, COLS*PITCH, ROWS*PITCH, 1.6)
    for item in [base, fitted]:
        clear(item, board, 'carrier')
        clear(item, block(5, 24, PCB+1.6, 22, 20, 11), 'XIAO')
        clear(item, block(30, 8.6, PCB+1.6, 23, 21, 28), 'driver')
        clear(item, block(28, 31.5, PCB+1.6, 47, 24, 23), 'converter allowance')
    plate = bridge.translate((0, 0, ARM_Z))
    for y in (POST_Y, -POST_Y):
        upright = leg.translate((0, y, DECK))
        clear(upright, plate, 'arm')
        clear(upright, pin(0, 0, 11.6, 20, 55), 'wheel sweep')
    clear(plate, block(-11.5, -11.5, ARM_Z-1.6, 23, 23, 1.6), 'encoder')
    clear(plate, block(-6.4, 5, ARM_Z-1.6, 12.8, 3, 12), 'header')
    clear(plate, block(16, -11, 14, 24, 22, 23), 'shaft')
    assert np.isclose(ARM_Z - 1.6 - 1.75 - (18.25 + 2.4 - 2 + 12), 1.0)


def write(name, solid):
    data = solid.to_mesh()
    mesh = trimesh.Trimesh(data.vert_properties[:, :3], data.tri_verts)
    mesh.apply_translation(-mesh.bounds[0])
    path = OUT / (name + ".stl")
    mesh.export(path)
    mesh = trimesh.load(path)
    assert mesh.is_volume and len(mesh.split()) == 1, name
    print(name, mesh.extents.round(2), round(mesh.volume/1000, 2), 'cm3')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    parts = dict(ControllerBase=box(), ControllerLid=lid(),
                 EncoderPost=post(), EncoderBridge=arm())
    check(*parts.values())
    for name, solid in parts.items():
        write(name, solid)

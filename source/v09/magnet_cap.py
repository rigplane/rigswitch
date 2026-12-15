"""RigSwitch 0.9 fit trial for the Ø16 retainer. CERN-OHL-S-2.0.
Run from this directory. Z=0 is the wide rim on the bed. Dimensions in mm.
"""
from pathlib import Path
import numpy as np
import trimesh

MAGNET_D = 3.98
MAGNET_H = 1.98
DIAMETRAL_ALLOWANCE = 0.22
POCKET_R = (MAGNET_D + DIAMETRAL_ALLOWANCE) / 2
DEPTH = 2.00
EJECT_R = 1.00
TOP = 12.00
FLOOR = TOP - DEPTH
SKIRT_R = 8.10
SEAT = 2.00
# Preserve the original cone angle and contact with the Ø16 washer.
SLOPE = 6.70 / 6.50
THROAT = SEAT + (8 - EJECT_R) * SLOPE
START = SEAT - (SKIRT_R - 8) * SLOPE
N = 128


def make_cap():
    # The self-centering cone rests on the printed washer. The sloped
    # bore clears the separate metal washer and the head of the M3 screw.
    profile = [
        (9.55, 0), (9.8, 0.25), (9.8, 3), (5.5, 8.4), (5.5, TOP),
        (POCKET_R + 0.25, TOP), (POCKET_R, TOP - 0.25),
        (POCKET_R, FLOOR), (EJECT_R, FLOOR), (EJECT_R, THROAT),
        (SKIRT_R, START), (SKIRT_R, 0.3),
        (SKIRT_R + 0.3, 0), (9.55, 0)
    ]
    return trimesh.creation.revolve(np.array(profile), sections=N)


def check(mesh):
    assert mesh.is_volume and mesh.euler_number == 0 and len(mesh.split()) == 1
    assert np.allclose(mesh.extents, [19.6, 19.6, TOP])
    assert 0 < START < SEAT and 8 < SKIRT_R and SEAT < 2.4
    assert THROAT - START >= SKIRT_R - EJECT_R
    assert FLOOR - THROAT >= 0.6
    assert EJECT_R + 0.9 <= MAGNET_D / 2 < POCKET_R
    assert 0 <= DEPTH - MAGNET_H <= 0.05
    # Conservative envelopes above upper washer face: Ø7.2 x 0.8 washer,
    # then Ø5.6 x 3.0 screw head, as in the 0.7 section drawing.
    for h, r in [(0.8, 3.6), (3.8, 2.8)]:
        bore = np.interp(SEAT + h, [SEAT, THROAT], [8, EJECT_R])
        assert bore * np.cos(np.pi/N) > r + 0.5
    # Inspect the exported mesh. Each slice contains the inner and outer rings.
    for z, radius in [(1, SKIRT_R), (SEAT, 8.0), ((THROAT + FLOOR) / 2, EJECT_R), (FLOOR + 0.01, POCKET_R),
                      (TOP - 0.26, POCKET_R)]:
        cut = mesh.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
        assert len(cut.discrete) == 2
        radii = np.linalg.norm(cut.vertices[:, :2], axis=1)
        assert np.isclose(radii.min(), radius, atol=0.003)
        print(f"z={z:.2f}  bore Ø{2*radii.min():.3f}")


if __name__ == "__main__":
    path = Path("Print/MagnetCap420.stl")
    path.parent.mkdir(exist_ok=True)
    make_cap().export(path)
    check(trimesh.load(path))

# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Four releasable detents and end guides. Same 4 mm parting plane as A55."""
from panel4b import M, box, pin

CENTERS = (-16, 24)
GAP = .30
OVERLAP = .35
WALL = 32.60
T = 1.60

def rib(x, half, points):
    return M.batch_hull([box(x-half,x+half,y0,y1,z,z+.02) for y0,y1,z in points])

def latch(x):
    outer = WALL-GAP
    inner = outer-T
    # Broad root, constant flex section, short retaining ramp and longer entry ramp.
    root = rib(x, 4, [(inner-1.2, outer, 3.8),(inner,outer,5.4)])
    flex = box(x-4,x+4,inner,outer,5.3,16.02)
    nose = rib(x,4,[(inner,outer,14.7),(inner,WALL+OVERLAP,15.4),
                    (inner,WALL+OVERLAP,15.68),(inner,outer-.55,17.2)])
    pocket = rib(x,4.6,[(32.4,32.61,14.08),(32.4,33.4,14.9),
                        (32.4,33.4,16.1),(32.4,32.61,16.94)])
    return root+flex+nose,pocket

def engage(base,lid):
    for x in CENTERS:
        finger,pocket = latch(x)
        assert (finger ^ lid).volume() > .4
        for axis in [(0,1,0),None]:
            f = finger.mirror(axis) if axis else finger
            recess = pocket.mirror(axis) if axis else pocket
            lid -= recess
            base += f
            # Inward clearance at maximum cam deflection including 0.10 print allowance.
            assert (f.translate((0,.45 if axis else -.45,0)) ^ lid).volume()<1e-5
    # Pair of guides at each end, clear of motor body and screw towers.
    for y in (-16,16):
        for x,sign in [(-47.6,1),(65.6,-1)]:
            def step(d,z):
                a,b=sorted([x+sign*d, x+sign*1.9])
                return box(a,b,y-4,y+4,z,z+.02)
            base += M.batch_hull([step(.3,3.8),step(.3,6.6),step(1.3,7.6)])
    return base,lid

def samples(base,lid):
    # Reproduce the full root and pocket at the same print orientations.
    crop = box(-26,-6,26,36,-1,21)
    # A temporary flange keeps the thin socket upright on the print bed.
    return base ^ crop,(lid ^ crop) + box(-26,-6,26,35,19.4,21)

def check_motion(base, lid):
    # Isolate the compliant fingers. All rigid guides must clear throughout insertion.
    rigid = base
    for x in CENTERS:
        for y in [-31,31]:
            rigid -= box(x-4.1,x+4.1,y-2.5,y+2.5,4,18)
    for i in range(56):
        z = i*.25
        assert (rigid ^ lid.translate((0,0,z))).volume() < .0001, z
    for x in CENTERS:
        f,_ = latch(x)
        for sign in (-1,1):
            finger = f if sign==1 else f.mirror((0,1,0))
            # Conservative rigid translation of the hook only, no force prediction.
            tip = finger ^ box(x-5,x+5,-35,35,14.6,18)
            assert (tip ^ lid.translate((0,0,3))).volume()>.4
            flexed = tip.translate((0,-sign*(OVERLAP+.1),0))
            assert (flexed ^ (base - finger)).volume()<.0001
            for i in range(56):
                assert (flexed ^ lid.translate((0,0,i*.25))).volume()<.0001
    print('Rigid guides and four deflected hooks clear at 56 insertion heights.')

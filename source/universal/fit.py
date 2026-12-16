"""RigSwitch A1, M3 fit revision. Unpowered fit only. mm. CERN-OHL-S-2.0.
Run from source/universal. Deck underside is Z=0. Motor is on +X.
"""
from pathlib import Path
from itertools import product
import sys
import numpy as np
import trimesh
import manifold3d as md

HERE = Path(__file__).resolve().parent
assert HERE == Path.cwd()
sys.path[:0] = [str(HERE.parent / i) for i in ('v08','v09')]
from mounts import pin, block, rounded, write, OUT
from magnet_cap import make_cap
from build import hexagon
import deep
import output

M = md.Manifold
SIGNS = (-1,1)
LEFT, RIGHT, WIDTH, TOP = -50, 85, 70, 53
WALL, FLOOR, STAND = 2.4, 4, 35.6
LID = list(product((-44,78),(-30,30)))
PCB = list(product((-39.5,-25),(-22.5,22.5)))
MOUNT = list(product((-29,29),(-23,23)))
AXIS = 25.6
PILOT = 2.80  # candidate for a plain M3 machine screw, test on printed coupon first
TRIALS = (2.70, 2.75, 2.80, 2.85, 2.90)
LEAD = 0.4

def pilot(x, y, entry, depth, direction=1, diameter=PILOT):
    """Bore plus short 45-degree lead at the screw entry, in print coordinates."""
    assert direction in (-1, 1)
    tool = pin(0,0,-1,depth,diameter)
    tool += M.cylinder(LEAD, diameter/2 + LEAD, diameter/2, quality=64)
    if direction < 0:
        tool = tool.mirror((0,0,1))
    return tool.translate((x,y,entry))

def gauges():
    # Left edge marked by a single notch. Top pilots simulate upright posts.
    # Bottom pilots are shifted to a separate row to reproduce bed-side entry.
    base = rounded(0,0,0,62,24,9,2)
    strap = rounded(0,0,0,62,10,5,2)
    base -= pin(0,12,-1,11,6)
    strap -= pin(0,5,-1,7,4)
    for i,d in enumerate(TRIALS):
        x = 7 + i*12
        base -= pilot(x,6,9,7.8,-1,d)
        base -= pilot(x,18,0,7.8,1,d)
        strap -= pin(x,5,-1,6,3.5)
    return base,strap

def gearbox_pilots():
    # Keep old printed sets reproducible. Recut the existing dry-fit geometry.
    def part(name):
        return as_solid(trimesh.load(HERE.parent/'v08'/'Assembly'/(name+'.stl')))
    guide = part('Guide')
    for x,y in product((-12,12),repeat=2):
        guide -= pilot(x,y,4,7)
    spindle = part('Output')
    lo,hi = spindle.bounding_box()[2::3]
    spindle -= pilot(0,0,lo,hi-lo+1)
    spindle -= pilot(0,0,hi,hi-lo+1,-1)
    return guide.rotate((180,0,0)),spindle

def as_solid(mesh):
    t = M(md.Mesh(np.array(mesh.vertices,np.float32),np.array(mesh.faces,np.uint32)))
    assert t.status() == md.Error.NoError
    return t

def side_bore(y,z,d):
    return pin(0,0,0,10,d).rotate((0,90,0)).translate((32,y,z))

def chassis():
    p = rounded(LEFT,-35,0,RIGHT-LEFT,WIDTH,FLOOR,7)
    p -= pin(0,0,-1,5,20.4)
    for x,y in list(product((-12,12),repeat=2)) + LID:
        p -= pin(x,y,-1,5,3.5)
    for x,y in PCB:
        p += pin(x,y,3.5,33.4,7)
        p -= pilot(x,y,33.4,11.4,-1)
    for x,y in MOUNT:
        p += pin(x,y,3.5,9,7.6)
        p -= pilot(x,y,0,7.8)
    # Open saddle admits the pilot and the installed pinion from above.
    p += block(34,-26,3.5,6,52,43.6)
    p -= side_bore(0,AXIS,22.6) + block(32,-11.3,AXIS,10,22.6,24)
    for y,z in product((-15.5,15.5),repeat=2):
        p -= side_bore(y,AXIS+z,3.5)
    for s in SIGNS:
        y = 26*s
        p += M.batch_hull([block(34,y-1.2,3.5,6,2.4,32),
                           block(25,y-1.2,3.5,6,2.4,2)])
    # Tie points for a short power pigtail at the left end.
    for y in (-6,6):
        p -= rounded(-43,y-1.2,-1,5,2.4,6,1)
    return p

def hood():
    # Outside face on the bed. Pillars anchored to roof and side walls.
    h = TOP-FLOOR
    p = rounded(LEFT,-35,0,RIGHT-LEFT,WIDTH,h,7)
    p -= rounded(LEFT+WALL,-35+WALL,WALL,RIGHT-LEFT-2*WALL,WIDTH-2*WALL,h,7-WALL)
    for x,y in LID:
        p += pin(x,y,1,h,8.6)
        p -= pilot(x,y,h,12,-1)
    for x in (51,56,61,66,71):
        p -= rounded(x,-16,-1,2.5,32,5,1.24)
    # Rim slot, wide enough to lift cover without disconnecting the pigtail.
    p -= block(LEFT-1,-5,h-9,6,10,11)
    return p

def shoe(clear, delta):
    # Print mounting face on bed. Turn over to fit the underside.
    half = clear/2
    p = rounded(-36,-30,0,72,60,5,5)
    p += rounded(-half-3.6,-14,0,2*half+7.2,28,5,3)
    p -= pin(0,0,-1,7,51)
    for x,y in MOUNT:
        p -= pin(x,y,-1,6,3.6)
    for s in SIGNS:
        p += rounded(s*(half+1.8)-1.8,-14,0,3.6,28,STAND+13,1.4)
        for t in SIGNS:
            x,y,a = (32,10,7.4) if delta else (18,23.3,5)
            p += rounded(s*x-a/2,t*y-a/2,4.5,a,a,STAND-4.5,1.15)
    # One witness hole for Delta, two for CX. Both front and rear open.
    for y in ([0] if delta else [-4,4]):
        p -= pin(-32,y,-1,7,3.2)
    return p

def board():
    p = rounded(-46,-26,0,58,52,1.6,2)
    for x,y in LID:
        if x < 0:
            p -= pin(x,y,-1,3,10)
    for x,y in PCB:
        p -= pin(x,y,-1,3,3.5)
    return p - pin(0,0,-1,3,4)

def lever():
    # Removable torque gauge, bare cup only, no gearbox. Hole radius 50 mm.
    p = pin(0,0,0,5,25) + rounded(-6,0,0,12,56,5,5)
    p += md.CrossSection([hexagon(15)]).extrude(3.9).translate((0,0,4.6))
    return p - pin(0,0,-1,10,3.5) - pin(0,50,-1,7,4)

def cx_cup():
    # Same stepped attachment as 0.8.2 with a short 12.6 mm grip.
    old = deep.WIDTH
    try:
        deep.WIDTH = 12.6
        tris = deep.deep_cup(6.2)
    finally:
        deep.WIDTH = old
    mesh = trimesh.Trimesh(np.array(tris).reshape(-1,3),np.arange(len(tris)*3).reshape(-1,3))
    return as_solid(mesh)

def clear(a,b,msg):
    volume = (a ^ b).volume()
    assert volume < 0.001, (msg,volume)

def check_holes(parts):
    # GO / NO-GO checks on nominal CAD. Separate from printer tolerance.
    def check(name,x,y,z0,z1,d):
        p = parts[name]
        clear(p,pin(x,y,z0,z1,d-.015),(name,x,y,'too small'))
        assert (p ^ pin(x,y,z0,z1,d+.015)).volume() > .001, (name,x,y,'too large')
    for x,y in MOUNT:
        check('CoreA1M3',x,y,.45,7.7,PILOT)
        for shoe_name in ('D4A1','CX5A1'):
            check(shoe_name,x,y,0,5,3.6)
    for x,y in PCB:
        check('CoreA1M3',x,y,22.1,32.9,PILOT)
        check('BoardA1M3',x,y,0,1.6,3.5)
        clear(parts['HoodA1M3'].mirror((0,0,1)).translate((0,0,TOP)),
              pin(x,y,35,39,6.2),'PCB screw head')
    for x,y in LID:
        check('CoreA1M3',x,y,0,4,3.5)
        check('HoodA1M3',x,y,37.1,48.5,PILOT)
    for i,d in enumerate(TRIALS):
        x = 7 + 12*i
        check('M3Gauge',x,6,1.3,8.5,d)
        check('M3Gauge',x,18,.5,7.7,d)
        check('M3Strap',x,5,0,5,3.5)
    for x,y in product((-12,12), repeat=2):
        check('GuideM3',x,y,-9.9,-4.5,PILOT)
    check('SpindleM3',0,0,-7.6,17.38,PILOT)
    print('Pilot bores and clearances OK')

def verify(parts):
    fixed = {'chassis':parts['CoreA1M3'], 'cover':parts['HoodA1M3'].mirror((0,0,1)).translate((0,0,TOP)),
             'board':parts['BoardA1M3'].translate((0,0,33.4)),
             'AS5600':block(-3.25,-2.5,31.65,6.5,5,1.75),
             'cap':as_solid(make_cap()).translate((0,0,18.65))}
    # Existing parts in world coordinates, rectangular 40 mm NEMA 17 included.
    ref = {}
    for name in ['Guide','Gear54','Gear18','REF_Motor','REF_Shaft','Thrust','Output','Retainer']:
        ref[name] = as_solid(trimesh.load(HERE.parent/'v08'/'Assembly'/(name+'.stl')))
    for name,p in fixed.items():
        for other,q in ref.items():
            clear(p,q,(name,other))
        ref[name] = p
    for key in ['D4A1','CX5A1']:
        s = parts[key].mirror((0,0,1))
        for other,q in ref.items():
            clear(s,q,(key,other))
        clear(s,pin(0,0,-33.3,-4.3,47),'cup sweep')
        for x,y in MOUNT:
            clear(s,pin(x,y,-65,-5.01,8),'driver access')
        for x,y in LID:
            clear(s,pin(x,y,-65,-.01,7),'lid screw')
    for y,z in product((-15.5,15.5),repeat=2):
        clear(fixed['chassis'],pin(0,0,0,95,6.4).rotate((0,90,0)).translate((-61,y,z+AXIS)),'motor driver')
    for k in ('CoreA1M3','HoodA1M3'):
        clear(fixed['chassis' if k=='CoreA1M3' else 'cover'],pin(0,0,11.6,19.56,54.6),'wheel sweep')
    for mesh in [parts['CupCXA1'],as_solid(trimesh.load('../../print/stl/delta-4/Deep14.stl')).translate((-23.5,-23.5,0))]:
        clear(parts['Lever50'],mesh.translate((0,0,5)),'gauge hex')
    print('Nominal reference, swept envelopes and screwdriver checks OK')

if __name__ == '__main__':
    parts = dict(CoreA1M3=chassis(), HoodA1M3=hood(), BoardA1M3=board(),
                 D4A1=shoe(154.2,True), CX5A1=shoe(91.2,False),
                 CupCXA1=cx_cup(), Lever50=lever())
    verify(parts)
    parts['M3Gauge'],parts['M3Strap'] = gauges()
    parts['GuideM3'],parts['SpindleM3'] = gearbox_pilots()
    check_holes(parts)
    for name,p in parts.items():
        write(name,p)
        tri=output.load(OUT/(name+'.stl'))
        output.meshes[name]=(tri,np.ptp(np.array(tri).reshape(-1,3),axis=0))
    output.plate('ShellA1M3',[['CoreA1M3','CX5A1'],['HoodA1M3','BoardA1M3','Lever50'],
                            ['D4A1','CupCXA1']])

    output.plate('M3Fit',[['M3Gauge'],['M3Strap']])
    output.plate('DriveM3',[['GuideM3','SpindleM3']])

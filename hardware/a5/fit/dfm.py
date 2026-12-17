# SPDX-License-Identifier: CERN-OHL-S-2.0
"""RigSwitch A5.8 fit samples. Coordinates in mm. Writes no G-code."""
import sys, argparse, math
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as md
import panel4b as p
import fascia5, retention
from panel4b import pin, box, rect, M

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from design import parts, outline

h = [(parts['H'+str(i)].x-46,round(31.8-parts['H'+str(i)].y,4)) for i in range(1,5)]
assert set(h)==set(p.PCB)
# Seat height above fixture base. Keep the same sensor clearance as the actuator.
SEAT = 19.2
FLOOR = 3.2
MAGNET_TOP = SEAT-2.77
WHEEL_R = 26.6
def peg(x,y,z):
    # Round datum and relieved second pin. Relieve only the pitch direction.
    t = pin(x,y,z-.3,z+1.20,2.96)
    t += M.cylinder(.4,1.48,1.08,quality=64).translate((x,y,z+1.20))
    if y>0:
        t ^= box(x-2,x+2,y-1.12,y+1.12,z-.5,z+2)
    return t

def housing():
    base = p.chassis()
    lid = fascia5.check()
    for i in range(1,7):
        a=parts[f'D{i}']
        hole=pin(a.x-46,31.8-a.y,49,54,2.4)
        assert (hole^lid).volume()>10
        lid -= hole
    for x,y in h:
        if x < 0: continue
        # Close old blind pilot before adding the integral locator.
        base += pin(x,y,p.B-12,p.B,4.4)+peg(x,y,p.B)
        # Printed against the inside of the roof. 0.20 mm nominal lift allowed.
        lid += pin(x,y,p.BT+.20,51.1,7.2)-pin(x,y,p.BT,51.2,4.2)
    return retention.engage(base,lid)

def fixture():
    stand = rect(-46,20,-34,34,0,FLOOR,4)
    stand += pin(0,0,3,8.7,9)
    stand -= pin(0,0,-1,10,3)
    for x,y in h:
        stand += pin(x,y,3,SEAT,8)
        if x>0: stand+=peg(x,y,SEAT)
        else: stand-=p.pilot(x,y,SEAT,11.4)
    # Rotate by the exposed right rim. Small radial scallops provide grip.
    wheel=pin(0,0,FLOOR,FLOOR+4,2*WHEEL_R)
    for i in range(48):
        a=i*math.pi/24
        wheel-=pin(27*math.cos(a),27*math.sin(a),3,8,1.8)
    # One face recess for a diametric magnet. Through hole for removal off stand.
    wheel+=pin(0,0,6.9,MAGNET_TOP+.02,12.5)
    wheel-=pin(0,0,3,9.2,9.46)
    wheel-=M.cylinder(3.73,4.73,1,quality=64).translate((0,0,9.19))
    wheel-=pin(0,0,3,18,2)
    wheel-=pin(0,0,MAGNET_TOP-1.98,18,4.10)
    wheel-=pin(19,0,3,8,3.6)
    return stand,wheel

def board(z):
    pts=np.array([(x-46,31.8-y) for x,y in outline])
    b=md.CrossSection(pts).extrude(1.6).translate((0,0,z))
    for x,y in h:b-=pin(x,y,z-1,z+2,3.5)
    assert 3700<b.volume()/1.6<4200
    return b

def bodies(z):
    yield 'pcb',board(z)
    for x,y in h:
        if x < 0: yield 'screw',pin(x,y,z+1.6,z+4.6,6.2)
    for a in parts.values():
        if not a.code: continue
        x,y=a.x-46,31.8-a.y
        w,d=[n/2 for n in a.size]
        if a.ref in ['J1','J2']:
            s=p.connectors()['dc' if a.ref=='J1' else 'usb'][0].translate((0,0,z-p.B))
        elif a.ref.startswith('SW'):
            s=box(x-3,x+3,y-3,y+3,z+1.6,z+5.5)+pin(x,y,z+5.5,z+8.6,3.6)
        else:
            height={'C12':9.5,'U1':1.75,'U2':3.2,'U3':1.0,'J3':7,'L1':3.2,'D7':2.5,'D8':2.5}.get(a.ref,1.8)
            bot=z-height if a.side else z+1.6
            s=box(x-w,x+w,y-d,y+(13.1 if a.ref=='U2' else d),bot,bot+height)
        yield a.ref,s

def clear(a,b,what):
    overlap=(a^b).volume()
    assert overlap<.0001,(what,overlap)

def check_usb(base,lid):
    # C165948. Plug body can advance to the mouth, even off axis.
    j=parts['J2']
    front=j.pads[16].x-46-6.28
    cy=31.8-j.y
    cz=p.B-3.26/2
    assert abs(front+46.974)<.001
    # A conservative rectangular prism with rounded edges includes every
    # translation of the 12.4 x 6.5 R1.5 gauge by +/-0.4 mm on either axis.
    body=p.xrect(-75,front+.30,cy,cz,13.2,7.3,1.5)
    tip=p.xrect(-75,front+6.6,cy,cz,9.3,3.4,1.2)
    for name,solid in [('lid',lid),('base',base)]:
        clear(body,solid,('USB plug overmould',name))
        clear(tip,solid,('USB plug shell',name))
    print('USB full depth through wall, mouth x',round(front,3))

def verify(dest):
    base,lid=housing()
    check_usb(base,lid)
    retention.check_motion(base,lid)
    stand,wheel=fixture()
    clear(stand,wheel,'bearing')
    clear(base,lid,'lid')
    clear(base,pin(0,0,11.6,19.56,55.2),'gear')
    top=pin(0,0,FLOOR,FLOOR+4,2*WHEEL_R)+pin(0,0,FLOOR,MAGNET_TOP+.02,12.5)
    for label,item in bodies(SEAT):
        clear(item,stand,('stand',label))
        clear(item,top,('wheel rotation',label))
    for label,item in bodies(p.B):
        clear(item,base,('base',label))
        for lift in (0,1,4,9,16,32,48):
            clear(item,lid.translate((0,0,lift)),('lid',label,lift))
    for x,y in h:
        if x<0:clear(lid,pin(x,y,p.BT,p.BT+3,6.2),'screw head')
    for x,y in p.LID:
        clear(base,pin(x,y,-1,5,3.4),'case screws')
    assert abs(SEAT-1.75-MAGNET_TOP-1.02)<.00001
    dest.mkdir(exist_ok=True,parents=True)
    a,b=retention.samples(base,lid)
    for name,m in [('Clip',a),('Socket',b.mirror((0,0,1))),('Base',base),('Lid',lid.mirror((0,0,1))),('Tester',stand),('Rotor',wheel)]:
        mesh=p.mesh(m)
        mesh.apply_translation(-mesh.bounds[0])
        rev = 'A55' if name in ('Tester','Rotor') else 'A57'
        out=dest/f'{name}-{rev}.stl'
        mesh.export(out)
        chk=trimesh.load(out)
        assert chk.is_volume and len(chk.split())==1, name
        print(name,chk.extents.round(3),round(chk.volume))
    print('PCB, 74 fitted envelopes, housing and test stand passed. Nominal sensor gap 1.02 mm.')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=Path('build/fit'))
    verify(ap.parse_args().out)

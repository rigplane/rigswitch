"""RigSwitch DELTA-4 cup for the 0.8 stand, mm. CERN-OHL-S-2.0.
Revision 0.8.2, smaller neck facing the bracket. Grip profiles unchanged from 0.8.1.
"""
from delta08 import (DECK_H, KNOB, R, dense, disk, rect, hexagon, shape, face,
                     side, clean, add, plate, rail, cup)
from gears import strip
from build import flat as plane
import numpy as np
import trimesh
from pathlib import Path

MOUNT = 4.3
FLOOR = 10.2
EXTRA = 10.0
TIP = 19.0 + EXTRA
LAND = 4.2 + EXTRA
WIDTH = 13.4
NECK = 19.5
HUB_Z = 4.0
BLEND_Z = 8.4
def deep_cup(land=LAND):
    assert 0 < land < TIP-FLOOR
    z = round(FLOOR+land, 4)
    outer = disk(0,0,R,120)
    hx = dense(hexagon(15.5))
    bridge1 = dense(rect(-5,-2.5,5,2.5),.4)
    bridge2 = dense(rect(-1.9,-1.9,1.9,1.9),.32)
    pilot = disk(0,0,1.75,48)
    head = disk(0,0,3.5,64)
    slot = shape(WIDTH,7.8,20.1)
    mouth = shape(17.6,19.8,20.5)
    f=[]
    neck=disk(0,0,NECK,120)
    face(f,neck,[hx],0)
    side(f,neck,0,HUB_Z)
    strip(f,plane(neck,HUB_Z),plane(outer,BLEND_Z))
    side(f,outer,BLEND_Z,TIP)
    for profile,lo,hi in [(hx,0,3.8),(bridge1,3.8,4),(bridge2,4,4.2),
                          (pilot,4.2,6.8),(head,6.8,FLOOR),(slot,FLOOR,z),(mouth,z,TIP)]:
        side(f,profile,lo,hi)
    for a,b,h in [(hx,bridge1,3.8),(bridge1,bridge2,4),(bridge2,pilot,4.2),
                  (head,pilot,6.8),(slot,head,FLOOR),(mouth,slot,z),(outer,mouth,TIP)]:
        face(f,a,[b],h)
    return clean(f)

def validate(name,land):
    m=trimesh.load(Path('Print')/(name+'.stl'))
    assert m.is_volume and len(m.split())==1 and m.euler_number==0
    assert np.allclose(m.extents,[47,47,TIP])
    def faces_at_root(t):
        return {tuple(sorted(tuple(round(float(v),4) for v in p) for p in tri))
                for tri in t if max(p[2] for p in tri)<=FLOOR and max(np.hypot(*p[:2]) for p in tri)<17}
    t=m.triangles-[R,R,0]
    assert faces_at_root(t)==faces_at_root(cup())
    levels=np.unique(t[:,:,2])
    assert np.allclose(levels,[0,3.8,4,4.2,6.8,BLEND_Z,FLOOR,FLOOR+land,TIP])
    assert np.isclose(TIP-FLOOR,18.8)
    print(name,'bounds',m.extents,'volume cm3',round(m.volume/1000,3))
    print('Unchanged hex, screw and floor. Depth',round(TIP-FLOOR,2),'straight slot',land,'relief',round(TIP-FLOOR-land,2))
    print('At nominal frame height: lip above panel',round(DECK_H-MOUNT-TIP,2),
          'ceiling above knob',round(DECK_H-MOUNT-FLOOR-KNOB,2),
          'shoulder above panel',round(DECK_H-MOUNT-FLOOR-land,2))
    assert 7-MOUNT < HUB_Z and BLEND_Z-HUB_Z > R-NECK
    assert np.allclose(np.linalg.norm(t[t[:,:,2]==0,:2],axis=1).max(),NECK)
    assert np.allclose(np.linalg.norm(t[np.isclose(t[:,:,2],HUB_Z),:2],axis=1).max(),NECK)
    for x in (16,18):
        T=np.array(rail(x))
        for offset in [0,-2]:
            # Translate rail 2 mm inward to check the 18 mm rail in the 16 mm location.
            for lo,hi,r in [(MOUNT,7,NECK),(7,MOUNT+TIP,R)]:
                B=T[(np.ptp(T[:,:,2],axis=1)>0)&(T[:,:,2].min(axis=1)<hi)&(T[:,:,2].max(axis=1)>lo)]
                a=B[:,:,:2]+[offset,0];u=np.roll(a,-1,axis=1)-a
                b=np.clip(-(a*u).sum(axis=2)/np.maximum((u*u).sum(axis=2),1e-12),0,1)
                dist=np.linalg.norm(a+u*b[:,:,None],axis=2).min()
                assert dist-r > 3.4
                print('Rail',x,'offset',offset,'z',lo,hi,'sweep clearance',round(dist-r,3),'mm')
def make(name,land):
    add(name,deep_cup(land))
    validate(name,land)

if __name__=='__main__':
    make('Deep14',LAND)
    make('Relief10',10.2)
    plate('CupPair082', [['Deep14','Relief10']])

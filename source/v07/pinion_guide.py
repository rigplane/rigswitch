"""RigSwitch Gear18 bench marking guide. CERN-OHL-S-2.0.
Run beside v0.7 build.py, gears.py and output.py with v0.7 requirements.
All dimensions in mm. Test fit off the motor. No teeth are changed.
"""
from build import disk, side, rect, face, solid, add, plate
import numpy as np
import trimesh
from math import pi,cos,sin
from pathlib import Path

# Seat on the back face at z=3. The narrow socket centres the 14.8 mm hub.
SEAT=3.0
HEIGHT=12.
OFFSET=5.0
CENTER=SEAT+OFFSET
PILOT=2.7
NECK=3.0
CLEAR_R=10.4
WALL_X=18.
HUB_R=7.6
# Make one flat for the transverse guide at x=10.2, beyond pinion OD.
def guide():
 f=[]
 o=rect(-13,-13,WALL_X,13)
 h=disk(0,0,4.0,72)
 b=disk(0,0,HUB_R,96)
 lip=SEAT+NECK
 c=[(10.2,2.2)]+[(x,y) for x,y in disk(0,0,CLEAR_R,96) if x<10.1]+[(10.2,-2.2)]
 assert CENTER-PILOT/2>lip and CENTER+PILOT/2<HEIGHT
 face(f,o,[h],0)
 face(f,b,[h],SEAT)
 face(f,c,[b],lip)
 face(f,o,[c],HEIGHT)
 side(f,h,0,SEAT)
 side(f,b,SEAT,lip)
 side(f,o,0,HEIGHT,[2])
 side(f,c,lip,HEIGHT,[0])
 bore=disk(0,CENTER,PILOT/2,48)
 face(f,rect(-13,0,13,HEIGHT),[bore],WALL_X,0)
 face(f,rect(-2.2,lip,2.2,HEIGHT),[bore],10.2,0)
 for j in range(len(bore)):
  f.append([(x,*bore[i]) for x,i in [(10.2,j-1),(10.2,j),(WALL_X,j),(WALL_X,j-1)]])
 return solid(f)
if __name__=='__main__':
 T=guide()
 add('PinionGuide07',T)
 plate('PinionGuide07',[['PinionGuide07']])
 m=trimesh.load('Print/PinionGuide07.stl')
 assert m.is_volume and len(m.split())==1 and min(m.area_faces)>1e-8
 gear=trimesh.load('Print/Gear18.stl')
 v=gear.vertices.copy()
 v[:,:2]-=(v[:,:2].min(axis=0)+v[:,:2].max(axis=0))/2
 radius=np.linalg.norm(v[:,:2],axis=1)
 assert radius.max()<10.2 and radius.max()<CLEAR_R*cos(pi/96)
 hub=v[:,2] < 4.401
 assert radius[hub].max()<HUB_R*cos(pi/96)
 assert all(t[:,2].min()>=4.399 or max(np.linalg.norm(t[:,:2],axis=1))<7.401 for t in v[gear.faces])
 # First tooth zone starts at 7.4 from the rear. Bound the complete M3 thread.
 tooth_start=v[radius>7.401,2].min()
 assert abs(tooth_start-7.4)<.001
 assert OFFSET+1.5<tooth_start
 assert 2.6+OFFSET-1.5>5.0
 print('Nominal M3 axial band from face',2.6+OFFSET-1.5,2.6+OFFSET+1.5)
 print('Distance to start of tooth zone',round(tooth_start-OFFSET-1.5,2))
 print('Volume and nominal clearance checks passed. No check of actual shaft, printed fit or thread strength.')

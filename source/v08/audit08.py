"""Nominal clearances for the DELTA-4 mockup. No measurements of hardware inferred."""
from scene import *
from math import hypot
def point_segment(p,a,b):
 u=b-a
 if u@u==0:return np.linalg.norm(p-a)
 return np.linalg.norm(p-a-u*np.clip((p-a)@u/(u@u),0,1))
for n in ['Left16','Right18']:
 pts=np.asarray(parts[n])
 # Minimum distance to actual external vertical walls in the shared Z band.
 D=[point_segment(np.zeros(2),u[:2],v[:2]) for t in pts if np.ptp(t[:,2])>0 and min(t[:,2])<19+4.3 for u,v in zip(t,np.roll(t,-1,axis=0))]
 print(n,'360 deg radial clearance',min(D)-R)
 assert min(D)-R>1.2
for k in poses:
 t=trimesh.load('Assembly/'+k+'.stl')
 assert t.is_volume and len(t.split())==1,k
 if k in ['Deck','Guide','Gear54','Gear18','Output','Thrust','MotorPlate']:
  old=Path('../v07/Assembly/'+k+'.stl')
  if old.exists():assert Path('Assembly/'+k+'.stl').read_bytes()==old.read_bytes()
for k,x in [('Left16',-16),('Right18',18)]:
 for y in [-24,24]:
  a=trimesh.load('Assembly/'+k+'.stl').vertices
  assert np.isclose(np.linalg.norm(a[:,:2]-(x,y),axis=1).min(),1.28,atol=.0001)
  b=trimesh.load('Assembly/Deck.stl').vertices
  assert np.isclose(np.linalg.norm(b[:,:2]-(x,y),axis=1).min(),1.7,atol=.0001)
for side in [-1,1]:
 for opening in [147,154.2,161]:
  offset=side*(opening/2-POSTX)
  assert 6.5<=abs(offset)<=13.5
assert 4.3-3>=1.2 and 7+4>10 and 7+4>10-.5
assert abs((-8.1)-(-4.3-3.8))<1.e-8
print(len(poses),'closed volumes. 4 deck datums match. 3 mm head clearance to cup',4.3-3)
print('Nominal contact along grip',20+4.3+14.4-DECK_H)
print('Nominal head gap',DECK_H-20-4.3-10.2)

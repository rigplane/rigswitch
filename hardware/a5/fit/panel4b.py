"""RigSwitch A4B  |  mechanical study only  |  mm  |  CERN-OHL-S-2.0
Dependencies: numpy, trimesh, manifold3d. Shared geometry for dfm.py.
The switch axis is x=y=0. +X goes towards the motor, +Y towards ANT.
"""
from itertools import product
import numpy as np, trimesh, manifold3d as md
M=md.Manifold
LID=list(product((-44,61),(-30,30)))
PCB=[(-37.5,-22.5),(-37.5,22.5),(16,-27.4),(16,27.4)]
KEYS=[(x,-1) for x in (-38,-26,-14,-2,10)]
TOP=53
BT=46.4
B=BT-1.6
DY=12
UY=-13
DZ=B-6.5
UZ=B-1.65
def pin(x,y,a,b,d):
 return M.cylinder(b-a,d/2,quality=64).translate((x,y,a))
def rect(l,r,a,b,z0,z1,rad):
 return M.batch_hull([pin(x,y,z0,z1,2*rad) for x in (l+rad,r-rad) for y in (a+rad,b-rad)])
def box(l,r,a,b,z0,z1):return M.cube((r-l,b-a,z1-z0)).translate((l,a,z0))
def xrect(l,r,y,z,w,h,radius):
 return rect(-z-h/2,-z+h/2,y-w/2,y+w/2,l,r,radius).rotate((0,90,0))
def bore(l,r,y,z,d):return pin(0,0,l,r,d).rotate((0,90,0)).translate((0,y,z))
def pilot(x,y,z,depth,down=True):
 t=pin(0,0,-1,depth,2.8)+M.cylinder(.4,1.8,1.4,quality=64)
 if down:t=t.mirror((0,0,1))
 return t.translate((x,y,z))
def insert(x,y,z,down):
 t=pin(0,0,-1,7,4)+M.cylinder(.35,2.35,2,quality=64)
 if down:t=t.mirror((0,0,1))
 return t.translate((x,y,z))
def spindle():
 def hx(w,z,h):
  return M.cylinder(h,w/np.sqrt(3),quality=6).translate((0,0,z))
 a=hx(15,-8.10,4)+M.cylinder(15.7,6,quality=60).translate((0,0,-4.1))+hx(10,11.6,6.28)
 return a-pin(0,0,-10,20,3.4)-insert(0,0,17.88,True)-insert(0,0,-8.1,False)
def chassis():
 p=rect(-50,68,-35,35,0,4,7)-pin(0,0,-1,5,20.4)
 for x,y in LID+list(product((-12,12),repeat=2)):p-=pin(x,y,-1,5,3.5)
 for x,y in PCB:
  p+=pin(x,y,3.5,B,8)
  direction=1 if x>0 else -1
  p+=M.batch_hull([pin(x,y,3.5,4.2,10),pin(x,y,7.9,8,8)])
  p+=M.batch_hull([box(x-1,x+1,y-1.2,y+1.2,3.5,31),box(x+direction*7-1,x+direction*7+1,y-1.2,y+1.2,3.5,5)])
  p-=pilot(x,y,B,11.4)
 for x,y in product((-29,29),(-23,23)):
  p+=pin(x,y,3.5,9,9.6)
  p-=insert(x,y,0,False)
 p+=box(34,40,-26,26,3.5,47.1)
 p-=bore(32,42,0,25.6,22.6)+box(32,42,-11.3,11.3,25.6,49.6)
 for y,z in product((-15.5,15.5),repeat=2):p-=bore(32,42,y,25.6+z,3.5)
 for y in [-26,26]:
  p+=M.batch_hull([box(34,40,y-1.2,y+1.2,3.5,35.5),box(25,31,y-1.2,y+1.2,3.5,5.5)])
 return p
def marks():
 # Engrave the five symbols 0.4 mm into the face. Separate ink geometry is for rendering only.
 paths=[[[(-1,1),(.3,2),(.3,-2)],[(-1,-2),(1.5,-2)]],
 [[(-1.5,1),(-.8,2),(.8,2),(1.5,1),(1.4,.4),(-1.5,-2),(1.5,-2)]],
 [[(0,2),(0,0)],[(-2,0),(2,0)],[(-1.25,-1.25),(1.25,-1.25)],[(-.55,-2.5),(.55,-2.5)]],
 [[(-1.4,2),(1.4,2),(0,0),(1,0),(1.5,-.8),(1.1,-1.6),(.5,-2),(-1,-2),(-1.5,-1.6)]],
 [[(.8,-2),(.8,2),(-1.6,-.7),(1.6,-.7)]]]
 p=M()
 for (x,y),symbol in zip(KEYS,paths):
  for path in symbol:
   for a,b in zip(path,path[1:]):
    p+=M.batch_hull([pin(x+i,y+10+j,52.6,53.1,.79) for i,j in (a,b)])
 return p
def lid():
 # Roof face down. Interior bevel follows the exterior 3x45 bevel.
 p=M.batch_hull([rect(-50,68,-35,35,3,49,7),rect(-47,65,-32,32,0,.01,4)])
 p-=M.batch_hull([rect(-47.6,65.6,-32.6,32.6,4,50,4.6),rect(-46,64,-31,31,2.4,2.42,3)])
 for x,y in LID:
  p+=pin(x,y,2.39,49,8.6)
  p-=pilot(x,y,49,12)
 for x in (44,48,52,56,60):p-=rect(x-1.25,x+1.25,-16,16,-1,5,1.24)
 p=p.mirror((0,0,1)).translate((0,0,53))
 for x,y in KEYS:
  p-=rect(x-3.55,x+3.55,y-3.55,y+3.55,49,54,1.4)
  p-=rect(x-4.3,x+4.3,y-4.3,y+4.3,49,51.75,1.1)
 return p-marks()-bore(-52,-45,DY,DZ,13.6)-xrect(-52,-45,UY,UZ,17,9.6,3.3)
def board():
 p=rect(-46,20,-31.8,31.8,B,BT,2)
 for x,y in LID:p-=pin(x,y,B-1,BT+1,11)
 for x,y in PCB:p-=pin(x,y,B-1,BT+1,3.5)
 return p
def connectors():
 # Bottom-side connector envelopes. No terminals, solder tails or contacts in this model.
 dc=box(-47,-32.6,DY-4.5,DY+4.5,B-11,B)-bore(-48,-36,DY,DZ,6.4)
 center=bore(-46,-36,DY,DZ,2)
 usb=xrect(-47,-39.65,UY,UZ,9.2,3.3,1.52)-xrect(-48,-40,UY,UZ,8.6,2.7,1.3)
 tongue=xrect(-46,-40,UY,UZ,6.5,.7,.3)
 return {'dc':(dc,'172632'),'center':(center,'D8B46E'),'usb':(usb,'B6C4D2'),'tongue':(tongue,'14202A')}
def switches():
 for i,(x,y) in enumerate(KEYS):
  yield 'key'+str(i),rect(x-3,x+3,y-3.3,y+3.3,BT,BT+4.85,.45),'293540'
  yield 'stem'+str(i),rect(x-2.25,x+2.25,y-2.25,y+2.25,BT+4.85,BT+6.4,.25),'ECE9DD'
  yield 'lit'+str(i),rect(x-2.9,x+2.9,y-2.25,y+2.25,BT+6.4,BT+7.2,.25),'FF9F21' if i==1 else 'E8EFED'
def cap():
 top=BT-23
 throat=2+7*6.7/6.5
 start=2-.1*6.7/6.5
 profile=[(9.55,0),(9.8,.25),(9.8,3),(5.5,8.4),(5.5,top),(2.325,top),(2.075,top-.25),(2.075,top-2),(1,top-2),(1,throat),(8.1,start),(8.1,.3),(8.4,0),(9.55,0)]
 return trimesh.creation.revolve(np.array(profile),sections=128)
def mesh(obj):
 a=obj.to_mesh()
 t=trimesh.Trimesh(vertices=a.vert_properties[:,:3],faces=a.tri_verts)
 assert t.is_volume and len(t.split())==1
 return t

"""RigSwitch 0.8 • Alpha Delta dry fit. Dimensions in mm. CERN-OHL-S-2.0.
Run in this directory with the accompanying v0.7 generators. Z grows from deck toward radio.
"""
from build import disk,rect,hexagon,slab,solid,face,side,shift,add,plate,assembly
from math import pi,cos,sin,atan2,sqrt,hypot
from pathlib import Path
import numpy as np
import trimesh
WIDTH,KNOB=153.,20.
DECK_H=35.6
R=23.5
TAP=1.28
POSTX=WIDTH/2-9.5
HALF=WIDTH/2+.6
SY=13
def slot(a,b,y,r):
 return [(x+r*cos(t),y+r*sin(t)) for x,t0 in [(b,-pi/2),(a,pi/2)] for t in [t0+i*pi/24 for i in range(25)]]
def clean(f):
 def area(a,b,c):
  return abs((a[0]-b[0])*(c[1]-b[1])-(a[1]-b[1])*(c[0]-b[0]))
 return solid([t for t in f if len(t)!=3 or area(*t)>1e-7])
def dense(a,step=1.25):
 from math import ceil
 pts=[]
 for (x,y),(u,v) in zip(a,a[1:]+a[:1]):
  n=ceil(hypot(u-x,v-y)/step)
  pts.extend((x+(u-x)*i/n,y+(v-y)*i/n) for i in range(n))
 return [(round(x,9),round(y,9)) for x,y in pts]
def rail(m):
 # Lands for existing 3.4 mm holes in the deck. Keep motor fasteners accessible.
 f=[];L=POSTX+4.5
 u=[(25,0),(25,20),(15,20),(12,23),(12,27),(14,29),(30,29),(32,27),(32,18),
    (L-2,18),(L,16),(L,10),(L-2,8),(36,8),(34,6),(34,0)]
 # Triangulate with collinear points at the ends of the symmetry line removed.
 p=u[1:-1]+[(x,-y) for x,y in u[-2:0:-1]]
 pilots=[disk(m,y,TAP,40) for y in (-24,24)]+[disk(POSTX,y,TAP,40) for y in (-SY,SY)]
 p=dense(p)
 if m==16:pilots.append(disk(29.5,0,2.2,48))
 # Corner of each pad must be on the arm rather than its edge.
 pads=[dense(rect(28.5,y-3.8,35.5,y+3.8)) for y in (-SY,SY)]
 face(f,p,pilots,0);face(f,p,pilots+pads,7)
 for a in [p]+pilots:side(f,a,0,7)
 for a in pads:
  side(f,a,7,DECK_H);face(f,a,[],DECK_H)
 return clean(f)
def jaw():
 f=[];h=4;bottom=DECK_H+17-7
 sl=[slot(-13.5,-6.5,y,1.8) for y in (-SY,SY)]
 # Seat on bed, full-height blade flush at its outer end.
 p=[(-18,-18),(0,-18),(3.6,-18),(3.6,18),(0,18),(-18,18)]
 p=dense(p);face(f,p,sl,0);face(f,dense(rect(-18,-18,0,18)),sl,h)
 side(f,p,0,h)
 for a in sl:side(f,a,0,h)
 lip=dense(rect(0,-18,3.6,18))
 side(f,lip,h,bottom);face(f,lip,[],bottom)
 return clean(f)
def shape(w,r,end):
 # Rectangular grip with a circular skirt relief and rounded-off ends
 b=w/2;x=sqrt(r*r-b*b);a=atan2(b,x)
 top=[(end,b-2),(end-2,b)]+[(r*cos(t),r*sin(t)) for t in [a+i*(pi-2*a)/36 for i in range(37)]]+[(-end+2,b),(-end,b-2)]
 return dense(top+[(-x,-y) for x,y in top])
def cup(w=13.4):
 # From bed up: female hex, two short bridge steps, M3, recessed cap screw,
 # deep parallel flats, then flared mouth. One piece, no lateral screw heads.
 p=disk(0,0,R,120);f=[]
 a=dense(hexagon(15.5));b=dense(rect(-5,-2.5,5,2.5),.4);c=dense(rect(-1.9,-1.9,1.9,1.9),0.32)
 d=disk(0,0,1.75,48);e=disk(0,0,3.5,64)
 g=shape(w,7.8,20.1);j=shape(17.6,19.8,20.5)
 assert max(hypot(*q) for q in j)<R-1.8
 face(f,p,[a],0);side(f,p,0,19)
 for q,h,k in [(a,0,3.8),(b,3.8,4),(c,4,4.2),(d,4.2,6.8),(e,6.8,10.2),(g,10.2,14.4),(j,14.4,19)]:
  side(f,q,h,k)
 for o,i,z in [(a,b,3.8),(b,c,4),(c,d,4.2),(e,d,6.8),(g,e,10.2),(j,g,14.4),(p,j,19)]:
  face(f,o,[i],z)
 return clean(f)
def kit():
 return dict(Left16=rail(16),Right18=rail(18),JawA=jaw(),JawB=jaw(),D4Cup=cup(),
             Thin14=slab(disk(0,0,15,96),0,1.4,[disk(0,0,6.3,72)]))
def pose(k,x,y,z):
 if k=='Thin14':return x,y,z+10
 if k=='D4Cup':return x,-y,-4.3-z
 s=1 if k in ('Right18','JawB') else -1
 if k.startswith('Jaw'):x+=HALF;z+=7
 return s*x,-s*y,-z
rows=[['Left16','Right18','D4Cup'],['JawA','JawB','Thin14']]
if __name__=='__main__':
 K=kit()
 for k,t in K.items():
  add(k,t)
  v=trimesh.load('Print/'+k+'.stl')
  assert v.is_volume and len(v.split())==1 and v.euler_number=={'D4Cup':0,'Thin14':0,'JawA':-2,'JawB':-2,'Left16':-8,'Right18':-6}[k]
 plate('Delta08',rows)
 # Keep the current frame printable separately from the alternative knob cups.
 plate('Frame08', [['Left16','Right18'],['JawA','JawB','Thin14']])
 assert 6.5 < HALF-POSTX <13.5
 assert DECK_H-KNOB-4.3-10.2>0.9
 print('Width range',2*(POSTX+6.5),2*(POSTX+13.5),'Initial',2*HALF)
 print('Headroom',DECK_H-KNOB-4.3-10.2,'engagement',4.3+19-DECK_H+KNOB)

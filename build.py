"""RigSwitch v0.6. FDM test assembly in mm. Regenerate in a working copy.
CAD source under CERN-OHL-S-2.0. PLA for unpowered fit, qualify other materials separately.
"""
from math import pi, sin, cos
from pathlib import Path
import struct
import numpy as np
from scipy.spatial import Delaunay
from gears import solid, strip, loop, bevel
from output import add,plate

# Origin on the output axis at underside of deck. Motor towards +X.
MOTOR_LENGTH=40
SHAFT_LENGTH=24
SHAFT_D=5
PILOT_D=22
PITCH=31
AXIS=25.6
FACE=40
BORE=5.2
POST_R=6
PAD=10
HUB=10.34
SHIM=1.6  # 1.2 or 1.6, match with corresponding output spindle
PCB_L,PCB_W=21,17.8
LEFT,RIGHT,WIDTH=-34,FACE+MOTOR_LENGTH+5,64
TOP=51
BASE=4
Y=WIDTH/2
POSTS=[(x,y) for x in (LEFT+5,RIGHT-5) for y in (-Y+5,Y-5)]
MOUNT=[(FACE-3,y) for y in (-24.5,24.5)]
CARD=[(-19,y) for y in (-14,14)]
WZ=PAD+SHIM
assert SHIM in (1.2,1.6) and 9<FACE-SHAFT_LENGTH<=19
assert 0<=AXIS-14-WZ<=.401 and MOTOR_LENGTH>=35
assert PCB_L<=22 and PCB_W<=19

def rect(x,y,a,b):
 return [(x,y),(a,y),(a,b),(x,b)]
def disk(x,y,r,n=60):
 return [(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n)) for i in range(n)]
def hexagon(af):
 return [(x,y) for x,y,_ in loop(af/2,0,6,True)]
def flat(p,z):
 return [(x,y,z) for x,y in p]
def inside(x,y,p):
 c=False
 for (u,v),(a,b) in zip(p,p[1:]+p[:1]):
  if (v>y)!=(b>y) and x<(a-u)*(y-v)/(b-v)+u:c=not c
 return c
def face(f,p,holes,z,axis=2):
 pts=p+sum(holes,[])
 def lift(i):
  t=list(pts[i]);t.insert(axis,z);return tuple(t)
 for t in Delaunay(pts).simplices:
  x,y=np.mean([pts[i] for i in t],axis=0)
  if inside(x,y,p) and not any(inside(x,y,h) for h in holes):f.append(tuple(lift(i) for i in t))
def side(f,p,a,b,skip=()):
 for i in range(len(p)):
  if i not in skip:f.append(flat([p[i-1],p[i]],a)+flat([p[i],p[i-1]],b))
def slab(p,a,b,holes=()):
 f=[]; holes=list(holes)
 for z in [a,b]:face(f,p,holes,z)
 for u in [p]+holes:side(f,u,a,b)
 return solid(f)
def stepped(profile,hole=None):
 f=[]
 for (p,z),(q,w) in zip(profile,profile[1:]):strip(f,flat(p,z),flat(q,w))
 a,b=profile[0][1],profile[-1][1]
 for p,z in [profile[0],profile[-1]]:face(f,p,[hole] if hole else [],z)
 if hole:side(f,hole,a,b)
 return solid(f)
def deck():
 f=[];p=rect(LEFT,-Y,RIGHT,Y);pad=disk(0,0,13);bore=disk(0,0,POST_R+.20)
 holes=[disk(x,y,1.75,32) for x,y in POSTS+MOUNT]
 # Two extra pairs for the future clip-on base
 holes += [disk(x,y,1.7,32) for x in (-16,18) for y in (-24,24)]
 face(f,p,[bore]+holes,0);face(f,p,[pad]+holes,BASE)
 for q in [p]+holes:side(f,q,0,BASE)
 side(f,pad,BASE,PAD);face(f,pad,[bore],PAD);side(f,bore,0,PAD)
 return solid(f)
def bracket():
 # Local extrusion along X. Print with large motor face on bed.
 f=[];p=rect(-28,BASE,28,AXIS+21.5);a,b=FACE-6,FACE
 holes=[disk(0,AXIS,PILOT_D/2+.3,96)]+[disk(i*PITCH/2,AXIS+j*PITCH/2,1.75,36) for i in (-1,1) for j in (-1,1)]
 for x in (a,b):face(f,p,holes,x,0)
 for i,h in enumerate([p]+holes):
  for j in range(len(h)):
   if i==0 and j==1:continue
   strip1=[(x,*h[k]) for x,k in [(a,j-1),(a,j),(b,j),(b,j-1)]]
   f.append(strip1)
 pilots=[disk(x,y,1.28,32) for x,y in MOUNT]
 face(f,rect(a,-28,b,28),pilots,BASE)
 for h in pilots:
  side(f,h,BASE,BASE+12);face(f,h,[],BASE+12)
 return solid(f)
def cover():
 # Roof is printed on bed. USB cutout on -X, side cable notch on -Y.
 f=[];a,b=LEFT,RIGHT;c,d=a+2.4,b-2.4;t=TOP-2.4
 p=rect(a,-Y,b,Y)
 u=Y-2.4
 q=[(c,-u+7),(c+7,-u+7),(c+7,-u),(d-7,-u),(d-7,-u+7),(d,-u+7),
    (d,u-7),(d-7,u-7),(d-7,u),(c+7,u),(c+7,u-7),(c,u-7)]
 # Edge notches to the open rim allow the cover to lift off without unplugging.
 def notch(x1,x2,lo,hi,ht):
  return [(x1,BASE),(lo,BASE),(lo,ht),(hi,ht),(hi,BASE),(x2,BASE),(x2,t),(x1,t)]
 # Build walls directly, with window in X end and motor wire exit in negative Y.
 win=rect(-7,37.2,7,46.2)
 for x,span,z in [(a,Y,TOP),(c,u-7,t)]:face(f,rect(-span,BASE,span,z),[win],x,0)
 for i in range(4):f.append([(x,*win[j]) for x,j in [(a,i-1),(a,i),(c,i),(c,i-1)]])
 lo,hi=b-23,b-11
 for y,x1,x2,z in [(-Y,a,b,TOP),(-u,c+7,d-7,t)]:
  n=notch(x1,x2,lo,hi,21);n[-2:]=[(x2,z),(x1,z)]
  face(f,n,[],y,1)
 for (x,z),(xx,zz) in zip(n[1:4],n[2:5]):f.append([(x,-Y,z),(xx,-Y,zz),(xx,-u,zz),(x,-u,z)])
 side(f,p,BASE,TOP,[0,1]);side(f,q,BASE,t,[0,3])
 face(f,p,[],TOP)
 pads=[disk(x,y,3.3,40) for x,y in CARD]
 face(f,q,pads,t)
 for (x,y),r in zip(CARD,pads):
  h=disk(x,y,1.02,28)
  side(f,r,39,t);face(f,r,[h],39);side(f,h,39,46);face(f,h,[],46)
 holes=[disk(x,y,1.28,32) for x,y in POSTS]
 # Continuous bottom rim with a gap for the motor lead
 rim=[(hi,-Y),*p[1:],p[0],(lo,-Y),(lo,-u),*q[2::-1],*q[:2:-1],(hi,-u)]
 face(f,rim,holes,BASE)
 for h in holes:side(f,h,BASE,BASE+11);face(f,h,[],BASE+11)
 return solid(f)
def spindle(sh):
 # Hex drive to cup, journal, reduced hex into wheel. Through pilot for tapping.
 w=PAD+sh;f=[]
 a=hexagon(15);b=disk(0,0,POST_R);c=hexagon(10);h=disk(0,0,1.28,36)
 top=w+6.28
 for p,l,r in [(a,-4.25,-.25),(b,-.25,w),(c,w,top),(h,-4.25,top)]:side(f,p,l,r)
 for p,q,z in [(a,h,-4.25),(a,b,-.25),(b,c,w),(c,h,top)]:face(f,p,[q],z)
 return solid(f)
def shift(T,fn):return [[fn(*v) for v in t] for t in T]
def keyway(w):return [(i*1.5,-w/2) for i in range(-13,14)]+[(19.5,w*i/12) for i in range(-5,6)]+[(i*1.5,w/2) for i in range(13,-14,-1)]+[(-19.5,w*i/12) for i in range(5,-6,-1)]
def adapter(slot=15):
 # Cup mates over the switch knob. Hex keys torque, centre screw retains.
 bolts=lambda r:[disk(0,y,r,32) for y in (-16,16)]
 rim=disk(0,0,23.5,96)
 return {'Socket':slab(rim,-4.25,-.45,[hexagon(15.4)]+bolts(1.28)),
         'Cap':slab(rim,-7.45,-4.25,[disk(0,0,1.7)]+bolts(1.75)),
         'Cup':slab(rim,-15.45,-7.45,[keyway(slot)]+bolts(1.75))}
def coupons():
 for prefix,sizes in [('CX',(10,12,14)),('D4',(13,15,17))]:
  for width in sizes:
   # Distinguish by one, two or three small holes on one side. Delta has another opposite.
   n=sizes.index(width)+1
   marks=[disk(i*4,14,1.12,18) for i in range(n)]
   if prefix=='D4':marks.append(disk(0,-14,1.12,18))
   add(prefix+'_'+str(width),slab(disk(0,0,23.5,96),0,2,[keyway(width)]+marks))
 plate('KnobFit',[['CX_10','CX_12','CX_14'],['D4_13','D4_15','D4_17']])

def assembly():
 parts={'Deck':deck(),'MotorPlate':bracket(),'Shell':cover(),
 'Output':spindle(SHIM),'Thrust':slab(disk(0,0,10),PAD,WZ,[disk(0,0,6.3)]),
 'Gear54':shift(bevel(54,flat=HUB),lambda x,y,z:(x,-y,WZ+14-z)),
 'Gear18':shift(bevel(18,bore=BORE),lambda x,y,z:(z,y,AXIS-x)),
 'Tray':slab(rect(-31,-17.8,-6,17.8),37,39,[disk(x,y,1.4,32) for x,y in CARD]+[rect(-24,y-1,-21,y+1) for y in (-10.6,10.6)]),
 'REF_XIAO':slab(rect(-31,-PCB_W/2,-31+PCB_L,PCB_W/2),39,44),
 'REF_Motor':shift(slab(rect(-21.15,-21.15,21.15,21.15),FACE,FACE+MOTOR_LENGTH),lambda x,y,z:(z,x,y+AXIS)),
 'REF_Shaft':shift(stepped([(disk(0,0,SHAFT_D/2),FACE-SHAFT_LENGTH),(disk(0,0,SHAFT_D/2),FACE-2),(disk(0,0,PILOT_D/2),FACE-2),(disk(0,0,PILOT_D/2),FACE)]),lambda x,y,z:(z,x,y+AXIS)),
 'REF_Retainer':slab(disk(0,0,7),WZ+6.65,WZ+7.65,[disk(0,0,1.65)])}
 parts.update(adapter())
 return parts
if __name__=='__main__':
 from pathlib import Path
 parts=assembly()
 for k,T in parts.items():
  if k.startswith('REF'):continue
  if k in ['Shell','MotorPlate','Gear18']:
   T=shift(T,(lambda x,y,z:(x,-y,-z)) if k=='Shell' else (lambda x,y,z:(z,y,-x)))
  add(k,T)
 add('ThrustAlt',slab(disk(0,0,10),0,2.8-SHIM,[disk(0,0,6.3)]))
 add('OutputAlt',spindle(2.8-SHIM))
 add('Gauge',slab(rect(-28,-11,28,11),0,4,[disk(x,0,r,48) for x,r in [(-21,2.5),(-10,2.55),(1,2.60)]]+[[(x+16,y) for x,y in hexagon(HUB)]]))
 plate('MotorFit',[['MotorPlate','Gauge','Gear18'],['Output','Thrust','OutputAlt','ThrustAlt']])
 plate('Drive',[['Deck','Gear54'],['Shell','Tray']])

 add('CupCX',adapter(12)['Cup'])
 plate('Coupling',[['Socket','Cap','Cup','CupCX']])
 coupons()

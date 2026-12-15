from world import parts,poses
from math import *
from array import array
from pathlib import Path
import struct,zlib
def cross(a,b):return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))
def unit(v):return tuple(x/hypot(*v) for x in v)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
blue=(43,95,124);orange=(242,142,37);silver=(166,187,202);teal=(33,164,142)
col=dict(Guide=(205,157,69),Deck=blue,MotorPlate=blue,Gear54=orange,Gear18=(239,81,36),Thrust=silver,Output=teal,
 REF_Motor=(67,79,96),REF_Shaft=silver,Shell=(53,107,134),REF_Retainer=silver,Tray=teal,
 REF_XIAO=(24,76,72),Cap=silver,Socket=teal,Cup=blue)
def render(mode):
 offsets={"Deck":(0,0,0),'Shell':(0,0,163),'Tray':(0,0,77),'REF_XIAO':(0,0,96),'MotorPlate':(10,0,19),
 'REF_Motor':(42,0,19),'REF_Shaft':(42,0,19),'Gear18':(0,0,25),'Gear54':(0,0,29),
 'Guide':(0,0,11),'Thrust':(0,0,17),'REF_Retainer':(0,0,45),'Output':(0,0,-25),'Socket':(0,0,-42),
 'Cap':(0,0,-54),'Cup':(0,0,-66)}
 explode=mode=='Exploded'
 T=[]
 for n,pose in poses.items():
  if mode=='Open' and n in ['Shell','REF_XIAO','Tray']:continue
  dx,dy,dz=offsets[n] if explode else (0,0,0)
  for face in parts[n]:
   T.append((col[n],[(x+dx,y+dy,z+dz) for x,y,z in (pose(*p) for p in face)]))
 w,h=(1400,1840) if explode else (1640,1070)
 zbuf=array('f',[-1e4])*(w*h)
 buf=bytearray([241,245,249])*(w*h)
 eye=unit((-.5,-1,.70 if not explode else .34));right=unit(cross((0,0,1),eye));up=cross(eye,right)
 L=unit((-.35,-.5,1));R=unit((.8,.4,.65))
 def cam(v):return dot(v,right),-dot(v,up),dot(v,eye)
 bounds=list(zip(*(cam(p) for c,t in T for p in t)))
 s=min((w-135)/(max(bounds[0])-min(bounds[0])),(h-115)/(max(bounds[1])-min(bounds[1])))
 dx=w/2-s*(min(bounds[0])+max(bounds[0]))/2;dy=h/2-s*(min(bounds[1])+max(bounds[1]))/2
 for colr,face in T:
  a,b,c=face
  N=unit(cross(sub(b,a),sub(c,a)))
  if dot(N,eye)<1e-8:continue
  fac=.49+.53*max(0,dot(N,L))+.25*max(0,dot(N,R))
  rgb=bytes(min(255,int(v*fac+6)) for v in colr)
  (x,y,z),(u,v,j),(r,t,k)=[(p*s+dx,q*s+dy,l) for p,q,l in map(cam,face)]
  A=u-x;B=v-y;C=r-x;D=t-y;E=A*D-B*C
  if abs(E)<1.e-10:continue
  for i in range(ceil(min(y,v,t)),floor(max(y,v,t))+1):
   X=[]
   for x1,y1,x2,y2 in [(x,y,u,v),(u,v,r,t),(r,t,x,y)]:
    if min(y1,y2)<=i<=max(y1,y2) and y1!=y2:X.append(x1+(x2-x1)*(i-y1)/(y2-y1))
   if len(X)<2:continue
   for o in range(ceil(min(X)),floor(max(X))+1):
    q=i*w+o
    depth=z+(((o-x)*D-(i-y)*C)*(j-z)+((i-y)*A-(o-x)*B)*(k-z))/E
    if depth>zbuf[q]:buf[3*q:3*q+3]=rgb;zbuf[q]=depth
 for i in range(w*36,w*(h-36)):
  if zbuf[i]<-999:continue
  shade=0
  for r in [2,9,28]:
   for k in [r,-r,r*w,-r*w]:
    if zbuf[i+k]-zbuf[i]>r*1.6/s:shade+=1
  if shade:
   for q in range(3*i,3*i+3):buf[q]=int(buf[q]*(1-.042*shade))
 def chunk(k,v):return struct.pack('>I',len(v))+k+v+struct.pack('>I',zlib.crc32(k+v))
 Path(mode+'.png').write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>2I5B',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+buf[3*i*w:3*(i+1)*w] for i in range(h))))+chunk(b'IEND',b''))
for mode in ('Open','Closed','Exploded'):render(mode)

# Actual open test fixture, without the optional switch cup
from build import POSTS,foot
for k in ('Cap','Socket','Cup','Tray','REF_XIAO','Shell'):
 del poses[k]
for i,(x,y) in enumerate(POSTS):
 name='Foot'+str(i+1)
 parts[name]=foot(x,y)
 col[name]=teal
 poses[name]=poses['Deck']
render('Stand07')

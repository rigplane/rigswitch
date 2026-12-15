"""RigSwitch 0.6. Units mm. STL surfaces made from design dimensions, no input STL."""
from math import *
from collections import defaultdict
def solid(faces):
 T=[]
 for f in faces:
  for i in range(1,len(f)-1):T.append([f[0],f[i],f[i+1]])
 edge=defaultdict(list)
 for i,t in enumerate(T):
  for a,b in zip(t,t[1:]+t[:1]):edge[tuple(sorted((a,b)))].append((i,a<b))
 assert all(len(e)==2 for e in edge.values())
 flip={0:False}; todo=[0]
 for i in todo:
  t=T[i]
  for a,b in zip(t,t[1:]+t[:1]):
   for j,k in edge[tuple(sorted((a,b)))]:
    if i==j:continue
    rev=flip[i]^(k==(a<b))
    if j not in flip:flip[j]=rev;todo.append(j)
    assert flip[j]==rev
 assert len(flip)==len(T)
 for i,t in enumerate(T):
  if flip[i]:t.reverse()
 def det(a,b,c):return sum(a[i]*(b[j]*c[k]-b[k]*c[j]) for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
 if sum(det(*t) for t in T)<0:
  for t in T:t.reverse()
 return T
def strip(f,a,b):
 assert len(a)==len(b)
 for i in range(len(a)):f.append([a[i-1],a[i],b[i],b[i-1]])
def plane(r,z):return [(x,y,z) for x,y,_ in r]
def loop(r,z,n=96,hexagon=False):
 pts=[]
 for i in range(n):
  a=2*pi*i/n
  R=r/cos((a%(pi/3))-pi/6) if hexagon else r
  pts.append((R*cos(a),R*sin(a),z))
 return pts
def cap(f,r,c):
 for i in range(len(r)):f.append((c,r[i-1],r[i]))
def bevel(n,relief=.10, bore=5.2, flat=10.34):
 # Straight generatrices through a common pitch apex. Back cone involute approximation.
 large=n==54
 r=n/2; d=9 if large else 27
 L=hypot(r,d); c=d/L;s=r/L; k=1-7.3/L
 back=14 if large else 30
 front=7.35 if large else 19
 alpha=pi/9
 def angle(q):
  u=acos(min(1,r*cos(alpha)/(r+q*c)))
  return pi/(2*n)+(tan(alpha)-alpha-tan(u)+u)/c-relief/r
 qs=[-1.32,-.84,-.56,-.36,-.14,.08,.3,.5,.7,.92]
 F=[]; ends=[[],[]]; rim=[]
 for i in range(n):
  t=(2*i+(not large))*pi/n
  def point(q,side,k):
   a=t+side*angle(q);R=k*(r+c*q)
   return (R*cos(a),R*sin(a),k*(d-s*q))
  rows=[]
  for j,scale in enumerate([1,k]):
   seq=[(point(q,-1,scale),point(q,1,scale)) for q in qs]
   ends[j].extend(seq[0])
   for (a,b),(e,h) in zip(seq,seq[1:]):
    if not large and j==0:continue
    else:F.append((a,b,h,e))
   rows.append([a for a,b in seq]+[b for a,b in seq[::-1]])
  A,B=rows
  if not large:
   D=plane(A,back)
   E=[(7.4*cos(a),7.4*sin(a),33) for a in (t+angle(qs[0])*(2*j/19-1) for j in range(20))]
   rim.extend(E)
   for j in range(1,len(A)):F.append((D[j-1],E[j-1],E[j],D[j]))
   for j in range(1,len(A)):F.append((A[j-1],D[j-1],D[j],A[j]))
  for j in range(1,len(A)):F.append((A[j-1],B[j-1],B[j],A[j]))
 for i in range(0,2*n,2):F.append((ends[0][i-1],ends[0][i],ends[1][i],ends[1][i-1]))
 inn=[]
 for j,z in enumerate([back,front]):
  R=ends[j]
  base=plane(R,z)
  if large:hole=loop(flat/2,z,2*n,True)
  else:hole=[(bore/2*cos((i+.5)*pi/n),bore/2*sin((i+.5)*pi/n),z) for i in range(2*n)]
  for i in range(len(R)):
   if large or j or not i%2:F.append((R[i-1],R[i],base[i],base[i-1]))
  if not large and not j:
   for i in range(n):F.append((base[2*i-1],base[2*i],rim[20*i],rim[20*i-1]))
   top=plane(rim,37.4)
   strip(F,rim,top)
   hole=plane(hole,37.4)
   for i in range(n):
    a=20*i
    F.append((hole[2*i-1],top[a-1],top[a],hole[2*i]))
    for j2 in range(19):
     F.append((hole[2*i+(j2>=10)],top[a+j2],top[a+j2+1]))
    F.append((hole[2*i],top[a+10],hole[2*i+1]))
  else:strip(F,base,hole)
  inn.append(hole)
 strip(F,*inn)
 return solid(F)

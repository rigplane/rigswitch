from delta08 import *
from functools import partial
K=kit()
parts=assembly()
for k in ('Cup','Socket','Cap','Shell','REF_Retainer','REF_XIAO','Tray'):del parts[k]
parts['Retainer']=slab(disk(0,0,8),18.25,20.65,[disk(0,0,1.7)])
poses={k:lambda x,y,z:(x,y,z) for k in parts}
for k,v in K.items():
 if k=='Thin14':continue
 parts[k]=v;poses[k]=partial(pose,k)
z=-DECK_H
ref={'Case':slab(rect(-WIDTH/2,-25,WIDTH/2,63.9),z-31.75,z),
'Label':slab([(-58,54),(58,54),(58,37),(15,1),(-15,1),(-58,37)],z,z+.05),
'Handle':slab(rect(-19,-6.5,19,6.5),z+7,z+20),
'Base':slab(disk(0,0,18.5),z,z+7)}
for i in range(-2,3):
 ref['Jack'+str(i)]=shift(slab(disk(i*24,0,8),63.9,79,[disk(i*24,0,6.5)]),lambda x,y,w:(x,w,z-y-15))
for k,v in ref.items():parts[k]=v;poses[k]=lambda x,y,z:(x,y,z)

"""AP214 faceted solids from the design, in assembly coordinates."""
from deep import deep_cup, LAND
parts={"Deep14":deep_cup(LAND),"Relief10":deep_cup(10.2)}
poses={"Deep14":lambda x,y,z:(x,y,z),"Relief10":lambda x,y,z:(x+60,y,z)}
from math import hypot
from pathlib import Path
import re
lines=[]
def emit(value):
 lines.append('#%d=%s;'%(len(lines)+1,value))
 return '#'+str(len(lines))
def nums(a):return '('+','.join('%.10f'%x for x in a)+')'
def unit(v):
 r=hypot(*v)
 return tuple(x/r for x in v)
def sub(b,a):return tuple(y-x for x,y in zip(a,b))
def cross(a,b):return tuple(a[j]*b[k]-a[k]*b[j] for j,k in ((1,2),(2,0),(0,1)))
def solid(name,tri):
 pts={p:emit("CARTESIAN_POINT('',"+nums(p)+")") for p in dict.fromkeys(p for t in tri for p in t)}
 assert len({nums(p) for p in pts})==len(pts)
 faces=[]
 for a,b,c in tri:
  n=unit(cross(sub(b,a),sub(c,a)))
  x=unit(sub(b,a))
  poly=emit("POLY_LOOP('',(%s,%s,%s))"%(pts[a],pts[b],pts[c]))
  bound=emit("FACE_OUTER_BOUND('',%s,.T.)"%poly)
  v=emit("DIRECTION('',"+nums(n)+")")
  u=emit("DIRECTION('',"+nums(x)+")")
  axes=emit("AXIS2_PLACEMENT_3D('',%s,%s,%s)"%(pts[a],v,u))
  plane=emit("PLANE('',%s)"%axes)
  faces.append(emit("FACE_SURFACE('',(%s),%s,.T.)"%(bound,plane)))
 shell=emit("CLOSED_SHELL('',("+','.join(faces)+"))")
 return emit("FACETED_BREP('%s',%s)"%(name,shell))
for item in [
"APPLICATION_CONTEXT('automotive design')",
"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#1)",
"PRODUCT_CONTEXT('',#1,'mechanical')",
"PRODUCT('RS08','RigSwitch 082 CupPair','',(#3))",
"PRODUCT_DEFINITION_FORMATION('1','',#4)",
"PRODUCT_DEFINITION_CONTEXT('part definition',#1,'design')",
"PRODUCT_DEFINITION('design','',#5,#6)",
"PRODUCT_DEFINITION_SHAPE('','',#7)",
"(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))",
"(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))",
"(NAMED_UNIT(*)SI_UNIT($,.STERADIAN.)SOLID_ANGLE_UNIT())",
"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-6),#9,'distance_accuracy_value','')",
"(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#12))GLOBAL_UNIT_ASSIGNED_CONTEXT((#9,#10,#11))REPRESENTATION_CONTEXT('','3D'))",
"CARTESIAN_POINT('',(0.,0.,0.))","DIRECTION('',(0.,0.,1.))","DIRECTION('',(1.,0.,0.))","AXIS2_PLACEMENT_3D('',#14,#15,#16)"]:emit(item)
refs=['#17']
for name,pose in poses.items():
 refs.append(solid(name,[[pose(*v) for v in t] for t in parts[name]]))
r=emit("FACETED_BREP_SHAPE_REPRESENTATION('RigSwitch 082',("+','.join(refs)+"),#13)")
emit("SHAPE_DEFINITION_REPRESENTATION(#8,%s)"%r)
for i,line in enumerate(lines,1):assert all(0<int(x)<i for x in re.findall(r'#(\d+)',line)[1:])
Path('CupPair082.step').write_text("""ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('RigSwitch 0.8.2 | DELTA-4 cup pair | mm'),'2;1');
FILE_NAME('CupPair082.step','2026-12-15T10:05:00',('RigSwitch'),('RigSwitch'),'RS08','RS08','');
FILE_SCHEMA(('AUTOMOTIVE_DESIGN'));
ENDSEC;
DATA;
"""+'\n'.join(re.sub(r'(.{90,115},)',r'\1\n',line) for line in lines)+'\nENDSEC;\nEND-ISO-10303-21;\n')
print(len(lines),'entities',len(refs)-1,'solids')

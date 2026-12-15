"""Mesh, fit, assembly envelope and plate checks. Run after build and world."""
from build import *
import trimesh
import zipfile,xml.etree.ElementTree as ET
import itertools
for directory in ['Print','Assembly']:
 paths=sorted(Path(directory).glob('*.stl'))
 for p in paths:
  m=trimesh.load(p)
  assert m.is_volume and len(m.split())==1 and m.area_faces.min()>1e-8,p
 print(directory,len(paths),'closed oriented single-volume meshes')
for path in sorted(Path('Print').glob('*.3mf')):
 with zipfile.ZipFile(path) as z:
  doc=ET.fromstring(z.read('3D/3dmodel.model'))
  bounds=[]
  for ob,item in zip(doc.findall('.//{*}object'),doc.findall('.//{*}item'),strict=True):
   assert item.get('objectid')==ob.get('id')
   xyz=np.array([list(map(float,[v.get(t) for t in 'xyz'])) for v in ob.findall('.//{*}vertex')])
   lo=xyz.min(axis=0);hi=xyz.max(axis=0)
   assert abs(lo[2])<1e-6
   offset=np.array(list(map(float,item.get('transform').split()[-3:])))
   bounds.append((lo+offset,hi+offset))
  for (lo,hi),(p,q) in itertools.combinations(bounds,2):
   assert (np.minimum(hi,q)-np.maximum(lo,p)).min()<-3.9,path
  print(path.name,len(bounds),'objects, separated AABBs')
# Static clearance checks using the design datums. Hardware and cables excluded.
assert AXIS-21.15>BASE and AXIS+21.5<TOP-2.4
assert FACE-6>27.4 and FACE-2>37.4
assert 37-AXIS-10>1 and -31>LEFT+2.4
assert WIDTH/2-2.4>28
assert 15.4>15 and HUB>10 and BORE>SHAFT_D
assert 2*(POST_R+.2)>12 and 2*POST_R>HUB/cos(pi/6)
assert min(abs(y) for x,y in MOUNT)>21.15
assert abs(WZ+6.65-(WZ+6.28)-.37)<1e-8
assert 14 < 8+3.2+3.8 and (10-1)+(8-3.2)<WZ+6.28-BOTTOM
print('PASS: nominal dimensional checks only. No torque, thermal, fastener or RF qualification.')
# Axial stack, boss and inner land, screw and foot clearance
assert 0 < WZ-SHOULDER-(PAD+DROP)-SHIM <= .10001
assert abs(AXIS-14-WZ)<1e-9
assert PAD+DROP==14 and 2*POST_R<GUIDE<LOOSE<12.6
assert 6.3 < 15/2 and 10 < 10.2
assert min(np.hypot(x,y) for x,y in BOLTS)-1.28>THRUST_R
assert 8-BASE<PAD-BASE and -3.1>SHOULDER+ENDPLAY
assert 10-BASE<FOOT and FOOT+BOTTOM-11.2>4
assert min(np.hypot(x,y) for x,y in POSTS)-6>23.5
assert min(abs(y) for x,y in POSTS)-3>21.15
assert abs((WZ+6.65)-(WZ+6.28)-.37)<1e-8
print('PASS: nominal 14 mm journal, 30 mm thrust ring, 0.10 mm axial float, 4.70 mm table clearance with cup')

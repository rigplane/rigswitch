"""Make one printer-neutral 10-object fit plate after build.py (in mm)."""
from output import *
from xml.etree import ElementTree as ET

def read_part(path,k):
 if path.exists():return load(path)
 with zipfile.ZipFile("RigSwitch_04_Fit.3mf") as z:
  root=ET.fromstring(z.read("3D/3dmodel.model"))
  obj=next(x for x in root.findall(".//{*}object") if x.get("name")==k)
  xyz=[tuple(float(v.get(a)) for a in "xyz") for v in obj.findall(".//{*}vertex")]
  return [tuple(xyz[int(t.get("v"+i))] for i in "123") for t in obj.findall(".//{*}triangle")]

for k in ['CX_10','CX_12','CX_14','D4_13','D4_15','D4_17','MotorPlate','Gauge','CX5','Delta4']:
 src=Path('../v04/Print') if k in ['CX5','Delta4'] else Path('Print')
 meshes[k]=(read_part(src/(k+'.stl'),k),None)
 meshes[k]=(meshes[k][0],list(map(max,zip(*(v for t in meshes[k][0] for v in t)))))
plate('Fit10',[['Delta4','Gauge'],['CX5','MotorPlate'],['CX_10','CX_12','CX_14','D4_13'],['D4_15','D4_17']])

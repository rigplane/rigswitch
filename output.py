from pathlib import Path
import struct,collections,zipfile,math
base=Path('.')
out=Path('Print')
out.mkdir(exist_ok=True)
meshes={}
def load(p):
 d=p.read_bytes()
 assert len(d)==84+50*struct.unpack_from('<I',d,80)[0]
 return [tuple(tuple(r[i:i+3]) for i in (3,6,9)) for r in struct.iter_unpack('<12fH',d[84:])]
def add(n,tri):
 lo=list(map(min,zip(*(v for t in tri for v in t))))
 tri=[tuple(tuple(struct.unpack('f',struct.pack('f',v[i]-lo[i]))[0] for i in range(3)) for v in t) for t in tri]
 edges=collections.Counter()
 vol=0
 data=bytearray(bytes(80)+struct.pack('<I',len(tri)))
 for a,b,c in tri:
  edges.update([(a,b),(b,c),(c,a)])
  normal=[(b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i]) for i,j in [(1,2),(2,0),(0,1)]]
  mag=math.hypot(*normal)
  assert mag>0,n
  vol+=sum(x*y for x,y in zip(a,normal))/6
  data.extend(struct.pack('<12fH',*[u/mag for u in normal],*a,*b,*c,0))
 assert vol>0 and all(count==1 and edges[b,a]==1 for (a,b),count in edges.items()),n
 dims=list(map(max,zip(*(v for t in tri for v in t))))
 print(n,*[round(a,2) for a in dims],round(vol/1000,3))
 meshes[n]=(tri,dims)
 (out/(n+'.stl')).write_bytes(data)

def plate(name,rows):
 xml='<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'
 build=''
 y=5
 i=0
 for row in rows:
  x=5
  for n in row:
   tri,(w,h,z)=meshes[n]
   i+=1
   v=dict.fromkeys(p for t in tri for p in t)
   v={p:j for j,p in enumerate(v)}
   xml+=f'<object id="{i}" type="model" name="{n}"><mesh><vertices>'+''.join('<vertex x="%.7f" y="%.7f" z="%.7f"/>'%p for p in v)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(v[p] for p in t) for t in tri)+'</triangles></mesh></object>'
   build+=f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x} {y} 0"/>'
   x+=w+5
  y+=max(meshes[n][1][1] for n in row)+5
  assert x<250 and y<250
 with zipfile.ZipFile(out/(name+'.3mf'),'w',8) as f:
  f.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  f.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  f.writestr('3D/3dmodel.model',xml+'</resources><build>'+build+'</build></model>')


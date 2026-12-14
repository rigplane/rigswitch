from build import *
import math,struct
parts=assembly()
poses={k:(lambda x,y,z:(x,y,z)) for k in parts}
folder=Path('Assembly')
folder.mkdir(exist_ok=True)
def write():
 for n,pose in poses.items():
  tri=parts[n]
  with (folder/(n+'.stl')).open('wb') as out:
   out.write(bytes(80)+struct.pack('<I',len(tri)))
   for face in tri:
    a,b,c=[pose(*p) for p in face]
    norm=[(b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i]) for i,j in [(1,2),(2,0),(0,1)]]
    r=math.hypot(*norm)
    out.write(struct.pack('<12fH',*[x/r for x in norm],*a,*b,*c,0))
if __name__=='__main__':write()

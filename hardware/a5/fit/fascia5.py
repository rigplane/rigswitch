"""RigSwitch A5 study, CERN-OHL-S-2.0. Requires panel4b from the same directory.
Recesses and a sixth SMT key. Verify actual plugs before committing to tooling."""
import panel4b as p
from panel4b import pin,rect,xrect,bore,UY,UZ,DY,DZ,M
CAL=(10,-18)
def cover():
 # Undo the five shallow legends for a universal flat silk-screen area.
 a=p.lid()+(p.marks().trim_by_plane((0,0,-1),-53))
 # Fill the earlier windows from inside, leaving 1.6 mm of external recess.
 a+=bore(-48.4,-47.6,DY,DZ,14.2)
 a+=xrect(-48.4,-47.6,UY,UZ,17.5,10.1,3.45)
 a-=bore(-52,-45,DY,DZ,7.3)
 # A57 port relief. A narrow throat used to stop the overmould 1.43 mm early.
 a-=xrect(-52,-45,UY,UZ,13.8,7.9,2.3)
 x,y=CAL
 a-=rect(x-3.55,x+3.55,y-3.55,y+3.55,49,54,1.4)
 a-=rect(x-4.3,x+4.3,y-4.3,y+4.3,49,51.75,1.1)
 return a
def button():
 for k,t,c in p.switches():
  if k.endswith('4'):yield k+'cal',t.translate((0,-17,0)),c
def check():
 lid=cover()
 p.mesh(lid)
 for solid in [p.chassis(),p.board(),*(t for k,t,c in list(button())+list(p.switches())),*(v[0] for v in p.connectors().values())]:
  assert (lid^solid).volume()<.001
 # Coarse recess gauges. dfm.py checks the full J2 mating depth.
 for gauge in [bore(-75,-48.41,DY,DZ,12),bore(-50,-47,DY,DZ,5.5),xrect(-75,-48.41,UY,UZ,15,8,2.5),xrect(-50,-47,UY,UZ,8.5,2.6,1.24)]:
  assert (lid^gauge).volume()<.001
 return lid

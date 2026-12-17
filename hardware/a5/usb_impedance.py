# SPDX-License-Identifier: CERN-OHL-S-2.0
"""Odd-mode electrostatic screening calculation, all distances in micrometres."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

def capacitance(width, step, gap, plane, er, mask=3.6, side=210):
    # Half cross-section. Grounded symmetry wall, substrate plane, coplanar ground.
    x,y=np.meshgrid(np.arange(0,1401,step), np.arange(0,plane+1100,step))
    copper=(y>=plane)&(y<=plane+35)
    strip=copper&(x>=gap/2)&(x<=gap/2+width)
    ground=(x==0)|(y==0)|(copper&(x>=gap/2+width+side))
    known=(ground|strip).ravel()
    v=strip.astype(float).ravel()
    xc,yc=x[:-1,:-1]+step/2,y[:-1,:-1]+step/2
    film=(yc<plane+20)|((yc<plane+45)&(((xc>gap/2-10)&(xc<gap/2+width+10))|(xc>gap/2+width+side-10)))
    eps=np.where(yc<plane,er,np.where(film,mask,1))
    h=np.pad(eps,((1,1),(0,0)))
    t=np.pad(eps,((0,0),(1,1)))
    g=np.r_[((h[1:]+h[:-1])/2).ravel(),((t[:,1:]+t[:,:-1])/2).ravel()]
    ind=np.arange(v.size).reshape(x.shape)
    a=np.r_[ind[:,:-1].ravel(),ind[:-1].ravel()]
    b=np.r_[ind[:,1:].ravel(),ind[1:].ravel()]
    K=coo_matrix((np.r_[g,g,-g,-g],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(v.size,v.size)).tocsr()
    free=~known
    v[free]=spsolve(K[free,:][:,free],-(K@v)[free])
    return (v@(K@v))*8.8541878128e-12

def estimate(w,pitch,h,er,side=210):
    a=capacitance(w,5,pitch-w,h,er,side=side)
    b=capacitance(w,5,pitch-w,h,1,1,side=side)
    return 2/(299792458*(a*b)**.5)

if __name__ == "__main__":
    for plane in (180, 200, 210):
        for side in (210, 500):
            print(f"plane={plane} um, side={side} um, Zdiff={estimate(260, 500, plane, 4.4, side):.2f} ohm")

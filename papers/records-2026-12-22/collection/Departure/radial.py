"""Closed scalar temperature and polarization projection, in comoving rulers."""
from numba import njit, prange, set_num_threads, config
import numpy as np
from math import sin,cos,sqrt
@njit
def row(f,z,n,top,lam,ci,zero,one):
    if z>top+25:
        f[0],f[1]=zero,one
        for l in range(1,top):
            f[l+1]=((2*l+1)*ci*f[l]-lam[l]*f[l-1])/lam[l+1]
        return top
    j=min(n,int(z+8*(z+1)**(1/3)+25))
    f[j+1]=0.
    f[j]=1.
    for l in range(j,0,-1):
        f[l-1]=((2*l+1)*ci*f[l]-lam[l+1]*f[l+1])/lam[l]
        # Miller's recurrence is homogeneous. Keep all computed entries on
        # one scale, including the ones still needed for future steps.
        if abs(f[l-1])>1.e120:
            scale=1./abs(f[l-1])
            for k in range(l-1,j+1):
                f[k]*=scale
    # The analytic order-one formula subtracts near-equals at small z.
    norm=zero/f[0] if z<1.e-4 or abs(zero)>abs(one) else one/f[1]
    for l in range(min(j,top)+1):
        f[l]*=norm
    return min(j,top)
@njit
def kernel(n,w,dist,src,lo,hi):
    b=sqrt(w*n*(n+2))
    lim=hi+int(8*(hi+30)**(1/3))+90
    lam=np.sqrt(np.maximum(0.,w*((n+1.)**2-np.arange(lim)**2)))
    f=np.empty(lim)
    d=b/sqrt(3.)
    d12=d*2*lam[2]/sqrt(15.)
    pol=np.zeros(lim)
    for l in range(2,hi+1):
        pol[l]=15./sqrt(120.)*sqrt((l-1.)*l*(l+1)*(l+2))/(b*lam[2])
    out=np.zeros((src.shape[1],hi-lo+1,2))
    for i in range(len(dist)):
        D=dist[i]
        S=sin(D*sqrt(w))/sqrt(w)
        ci=cos(D*sqrt(w))/S
        zero=sin(lam[0]*D)/(lam[0]*S)
        one=(ci*zero-cos(lam[0]*D)/S)/b
        last=row(f,b*S,n,hi,lam,ci,zero,one)
        for l in range(lo,last+1):
            fp=lam[l]*f[l-1]-(l+1)*ci*f[l]
            fpp=-2*ci*fp-(b*b-l*(l+1)/S**2)*f[l]
            f1=fp/d
            f2=(fpp+d*d*f[l])/d12
            fe=pol[l]*f[l]/S**2
            for j in range(src.shape[1]):
                out[j,l-lo,0]+=src[i,j,0]*f[l]+src[i,j,1]*f1+src[i,j,2]*f2
                out[j,l-lo,1]+=src[i,j,3]*fe
    return out
@njit(parallel=True)
def rays(ns,w,dist,src,lo,hi):
    out=np.empty((len(ns),src.shape[2],hi-lo+1,2))
    for i in prange(len(ns)):
        out[i]=kernel(ns[i],w,dist,src[i],lo,hi)
    return out
set_num_threads(min(5,config.NUMBA_NUM_THREADS))

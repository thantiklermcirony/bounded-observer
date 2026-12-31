"""Disjoint rotations. Energy equality is checked in integer gap coordinates."""
import numpy as np
from math import sqrt,cos,sin,log
r=sqrt(5)
a=(5-r)/20
b=.5-a

def evaluate(A,B,p,planes):
    # Axis order signal, reference, pointer, input band.
    eta=np.sqrt(p)
    V=np.zeros((len(A),len(p),2,2))
    V[:,:,0,0]=np.outer(A,eta)
    V[:,:,0,1]=np.outer(B,eta)
    used=set()
    for i,j,k,l,s in planes:
        assert (i,j,0) not in used and (k,l,1) not in used
        used.update([(i,j,0),(k,l,1)])
        assert 0<=s<=1
        V[k,l,1]=V[i,j,0]*s
        V[i,j,0]*=sqrt(1-s*s)
    T=V.reshape(-1,2)
    assert np.allclose(T.T@T,np.eye(2))
    X=np.einsum('ijkl,j->ikl',V,eta)
    fail=V-X[:,None,:,:]*eta[None,:,None,None]
    eps=np.sum(fail**2)/2
    D=np.sum(V[:,:,:,0]*V[:,:,::-1,1])
    return D,eps

A=np.sqrt([2*a,0,2*b,0])
B=np.sqrt([0,2*b,0,2*a])

def chain(m,t,uniform=False):
    idx=np.arange(m)
    z=np.floor(idx/r).astype(int)
    coords=np.stack([idx,-z],axis=1)
    q=idx-r*z
    assert np.all(q>=0) and np.max(q)<r
    if uniform:
        p=np.ones(m)/m
    else:
        p=t**((2.**idx-1)*2.**(2-m))
        p/=p.sum()
    E=np.array([[0,0],[1,0],[0,1],[1,1]])
    moves=[]
    for j in range(m-1):
        i=2*(z[j+1]-z[j])
        assert np.array_equal(E[i]+coords[j+1],E[1]+coords[j])
        s=t*sqrt(p[j]/p[j+1])/A[i]
        moves.append((i,j+1,1,j,s))
    d,e=evaluate(A,B,p,moves)
    assert abs(d-sqrt(2*b)*t*(1-p[-1]))<1e-12
    high=(t*t*p[-1]+t**4*np.sum(p[:-1]**2/p[1:])/(2*a))/2
    assert e<=high*(1+1e-7)+1e-32
    assert e>=.5*t*t*p[-1]*(1-p[-1])*(1-1e-7)-1e-32
    rate=1/(4-2.**(2-m))
    if m<=20:assert d<=2*(6.**(m-1)*e)**rate+e+1e-10
    return d,e

print("m    predicted power    finite log slope     deficit at t=0.001")
for m in range(2,11):
    seq=[chain(m,t) for t in [.1,.03,.01,.003,.001,.0003,.0001,3e-5]]
    d,e=seq[-1];v,w=seq[-2]
    slope=log(d/v)/log(e/w)
    power=1/(4-2.**(2-m))
    print("%2d      %.7f          %.7f           %.7e"%(m,power,slope,seq[4][1]))
    assert .2<slope<.37

print("m     t        uniform loss / t^4    contrast / t")
for m in [100,400,1600,6400,25600]:
    t=1/sqrt(m)
    d,e=chain(m,t,True)
    print("%5d  %.5f        %.8f         %.8f"%(m,t,e/t**4,d/t))
    assert e<3*t**4 and d>.8*t

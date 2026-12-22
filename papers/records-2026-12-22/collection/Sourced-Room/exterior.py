"""A smooth exterior for the s=1, a=w=1 minimum. All cuts are in area radius.
Checks two joins and the differential constraints, using 8 pi G=1.
"""
import numpy as np
from scipy.integrate import cumulative_simpson
import target

def down(x):
    t=np.clip(x,0,1)
    a=np.exp(-1/np.maximum(t,1e-6))
    b=np.exp(-1/np.maximum(1-t,1e-6))
    return b/(a+b)
def diff(x,h):
    d=np.gradient(x,h,edge_order=2)
    d[2:-2]=(8*(x[3:-1]-x[1:-3])-(x[4:]-x[:-4]))/(12*h)
    return d
def run(n):
    h=1/n
    r=np.linspace(0,3,3*n+1)
    x=r.copy()
    for _ in range(7):
        R,Y,p,_,_,_=target.metric(x,0.,1.)
        x-=(R-r)*Y/p
    R,Y,pl,_,_,_=target.metric(x,0.,1.)
    assert np.max(abs(R-r))<1e-12
    # Leave the minimizer at r=1. Taper to a scalar vacuum and an intrinsically
    # flat exterior by r=3, with zero scalar current at every radius.
    taper=down((r-1)/2)
    f=x*taper
    w=taper
    p=1+(pl-1)*taper
    grad=diff(f,h)
    rho=0.5*(w**2+(p*grad)**2)
    rho[0]=2
    rho[1:]+=(f[1:]/r[1:])**2+f[1:]**6/(18*r[1:]**4)
    mu=cumulative_simpson(r*r*rho,x=r,initial=0)
    M=mu[-1]
    assert abs(f[0])<1e-14 and f[-1]==0 and w[-1]==0
    assert abs(mu[n]-target.embedding(np.array([x[n]]),0.,1.)[3][0])<1e-8
    # Extend the p=1 vacuum collar, then switch off K smoothly.
    stop=int(np.ceil(M))+5
    tail=np.arange(3*n+1,stop*n+1)*h
    psi=down((tail-(stop-3))/2)
    e=np.sqrt(1-M*(1-psi**2)/tail)
    v=np.zeros_like(r)
    v[1:]=np.sqrt(((p[1:]-1)*(p[1:]+1)+mu[1:]/r[1:]))/r[1:]
    v[0]=np.sqrt(2/3+5/27)
    v=np.r_[v,psi*np.sqrt(M/tail**3)]
    r=np.r_[r,tail]
    p=np.r_[p,e]
    rho=np.r_[rho,np.zeros_like(tail)]
    k=v+r*diff(v,h)
    nonzero=r>0.05
    ham=(1-p*p-2*r*p*diff(p,h)+r*r*(v*v+2*k*v-rho))
    resid=np.max(abs(ham[nonzero]/r[nonzero]**2))
    geom=r*(1-p*p+(r*v)**2)
    assert np.max(abs(geom-np.r_[mu,np.full_like(tail,M)]))<1.e-10
    assert np.min(p)>0 and k[-1]==v[-1]==0
    assert abs(1-p[-1]**2-M/r[-1])<1e-12
    assert M>mu[n]>0
    return M,resid,np.min(p)
data=[run(n) for n in (256,512,1024)]
for i,row in enumerate(data):
    print("1/dr=%d exterior mu=%.8f maximum constraint residual %.2e min p=%.6f"%((256*2**i,)+row))
assert abs(data[2][0]-data[1][0])<1e-7
assert data[2][1]<1e-6 and data[2][1]<data[0][1]/30
print("Both joins pass. Total mass includes matter in the taper.")

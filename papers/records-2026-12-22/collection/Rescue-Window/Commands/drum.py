"""Radial Dirichlet modes in curvature -1. No eigenvalues fitted."""
import math
from math import pi,atanh,tanh,cosh,sinh,sqrt
def boundary(lam,m,rho,n=620):
    s=rho*rho
    a=total=1.0
    sm=cs=0.0
    for k in range(n):
        sm+=a
        cs+=sm
        a=-lam*cs/((k+1)*(m+k+1))
        total+=a*s**(k+1)
    return total
def root(f,lo,hi):
    left=f(lo)
    assert left*f(hi)<0,(lo,hi)
    for _ in range(49):
        mid=(lo+hi)/2
        if left*f(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def eig(m,rho,j=0):
    lo=0
    f=lambda x:boundary(x,m,rho)
    for u in range(1,500):
        hi=u/10
        if f(lo)*f(hi)<0:
            if j==0:return root(f,lo,hi)
            j-=1
        lo=hi
    raise ValueError("Root not covered")
def flatval(lam,m):
    a=total=1.0
    for k in range(1,65):
        a*= -lam/(4*k*(k+m));total+=a
    return total
def flat(m,j=0):
    f=lambda x: flatval(x,m)
    for k in range(130):
        if f(k)*f(k+1)<0:
            if j==0:return root(f,k,k+1)
            j-=1
def ladder(lam,R,m):
    a,b=0.,1.
    for i in range(1,m):
        a,b=b,-2*i/tanh(R)*b-(lam+i*(i-1))*a
    return b
def mode_cross(m,rho):
    return (-1)**m*ladder(eig(0,rho,1),2*atanh(rho),m)
def main():
    rho=.94
    R=2*atanh(rho)
    print("Poincare radius =",rho,"geodesic radius =",R)
    for name,f in [('flat, unit radius',flat),('hyperbolic, curvature -1',lambda m,n:eig(m,rho,n))]:
        print(name)
        modes=sorted((f(m,n),m,n) for m,n in [(i,0) for i in range(6)]+[(0,1)])
        for j,(v,m,n) in enumerate(modes):
            print(j+1,'|m|, n',m,n,'lambda %.8f relative %.8f'%(v,v/modes[0][0]))
        pos=next(i for i,(v,m,n) in enumerate(modes,1) if n==1)
        assert pos==(4 if name.startswith('flat') else 6)
    lam=eig(0,rho,1)
    print("signs at second radial zero. Negative iff earlier mode.")
    for i in range(1,6):
        x=(-1)**i*ladder(lam,R,i)
        print(i,round(x,7));assert (x<0)==(i<5)
    for m in (3,4):
        r=root(lambda z:mode_cross(m,z),.60,.94)
        assert abs(eig(m,r)-eig(0,r,1))<1e-7
        print("reordering |m|",m,"rho %.8f, R %.8f"%(r,2*atanh(r)))
if __name__=='__main__':main()

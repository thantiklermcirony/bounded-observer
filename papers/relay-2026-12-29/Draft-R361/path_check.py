"""Synthetic checks for R361. Python and NumPy. All RNG seeds fixed."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, asin, acos, cos, sin, pi
import numpy as np

rng = np.random.default_rng(361)
tau=(sqrt(5)-1)/2


def near(x,y,tol=2e-11):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol, (x,y)


def best(D):
    R=max(0,1-D)
    if R<=.5:
        return pi/2,0.,1.
    if R>=sqrt(tau):
        v=sqrt(1-R*R)
        return acos(R),acos(R),1-(1-v)**2/2
    lo,hi=tau,1/sqrt(2)
    for _ in range(60):
        v=(lo+hi)/2
        if (1-v*v)**1.5 > R*v:
            lo=v
        else:
            hi=v
    u=(1-v*v)/v
    d=acos(min(1,u))
    return asin(v)+d,asin(v)-d,1-(u-v)**2/2


def selector(angle):
    I=np.eye(2)
    H=np.array([[1,1],[1,-1]])/sqrt(2)
    Z=np.diag([1,-1])
    xi=pi/4-angle/2
    rot=np.array([[cos(xi),-sin(xi)],[sin(xi),cos(xi)]])
    U=np.block([[np.zeros((2,2)),H],[rot,np.zeros((2,2))]])
    near(U.T@U,np.eye(4))
    middle=U[:,0]
    p=np.sum(middle.reshape(2,2)**2,axis=0)
    plain=(U@middle).reshape(2,2)
    signed=(U@np.kron(I,Z)@middle).reshape(2,2)
    u=plain[:,1]@plain[:,1]
    v=signed[:,0]@signed[:,0]
    near(p[0]-p[1],sin(angle))
    near(u,v)
    near(u,(1-cos(angle))/2)
    return p,u


def relabel(P,Q):
    out=np.zeros((2,2,2,2))
    for i,j,k,x,y in product(range(2),repeat=5):
        a=(j*x)^(i*j)^k
        b=(i*y)^k
        out[x,y,a,b]+=P[x^i]*Q[y^j]/8
    return out


ds=np.linspace(0,.5,501)
qs=[]
for D in ds:
    a,b,q=best(D)
    assert -1e-11<=b<=a<=pi/2+1e-11
    qs.append(q)
    P,u=selector(a)
    Q,v=selector(b)
    near(u+v,D)
    out=relabel(P,Q)
    for x,y,l,r in product(range(2),repeat=4):
        near(out[x,y,l,r],(1+(-1)**(l+r+x*y)*q)/16)
    # Direct minimization over the angle of the first selector.
    first=np.linspace(0,acos(max(0.,1-2*D)),10001)
    other=np.arccos(np.clip(2*(1-D)-np.cos(first),-1,1))
    candidate=np.max(1-.5*(1-np.sin(first))*(1-np.sin(other)))
    near(q,candidate,2e-7)
assert np.max(np.diff(qs,n=2))<1e-10
print("501 budgets, 8016 full-table cells, direct angular search and repeated ticks")
m=1-sqrt(2-sqrt(2))
D=1-sqrt(1-m*m)
near(best(D)[2],1/sqrt(2))
print("Target bias %.12f combined error %.12f per lab %.12f"%(m,D,D/2))
print("Crossover D %.12f"%(1-sqrt(tau)))

for d in [2,3,7,10]:
    for _ in range(75):
        U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        V=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
        P=np.diag(np.arange(d)<d//2)
        sides=[P,np.eye(d)-P]
        # Shared local reference in matrix columns.
        M=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        M=M/np.linalg.norm(M)
        z=[[],[]]
        error=0
        for i,j in product(range(2),repeat=2):
            for b in range(2):
                z[b].extend(((-1)**(b*(i^j))*sides[j]@V@sides[b]@U@sides[i]@M).ravel())
            alt=np.eye(d) if i!=j else 2*P-np.eye(d)
            error+=np.linalg.norm(sides[j]@V@alt@U@sides[i]@M)**2
        L,R=map(np.array,z)
        near(np.linalg.norm(L-R)**2,error)
        p,t=np.linalg.norm(L)**2,np.linalg.norm(R)**2
        near(p+t,1)
        assert (p-t)**2+(1-error)**2<=1+1e-12
print("300 complex path tests with local references")

# Rational one-round and fixed-horizon certificates for Trial.md.
m,r=F(20,101),F(99,101)
assert m*m+r*r==1
slope=r*(1-m)/m
assert slope<=4 and (1-m)**2/4+slope*(1-r)/2>F(1,5)
mu=F(19,20)*F(9,64)*F(1,5)
assert mu==F(171,6400) and F(5,16)>=2*F(9,64)
alt=F(103,5000)
assert (1-2*alt*F(64,9))**2<F(1,2)
N,T=48000,1128
for factor,mean in [(F(7,8),mu),(F(8,7),alt)]:
    cap=(1-mean+mean*factor)**N/factor**T
    assert cap<F(1,10000)
    print("N=%d threshold=%d factor=%s bound=%.10f"%(N,T,factor,float(cap)))

"""Exact inverse algebra and sampled front controls for R109."""
from fractions import Fraction as F
from itertools import product
from math import exp,log,isclose
from random import Random
import numpy as np

rng=Random(109)
# Construct algebraic curvature tensors as signed sums of products of
# symmetric forms. Use a response-evaluation interface for reconstruction.
def add(x,y,sign=1):
    return tuple(a+sign*b for a,b in zip(x,y))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
count=0
for n in (2,3,4,5):
    forms=[]
    for j in range(3):
        A=[[rng.randint(-3,3) for k in range(n)] for l in range(n)]
        H=[[A[l][k]+A[k][l] for k in range(n)] for l in range(n)]
        forms.append((H,(-1)**j))
    def f(H,x,y):return sum(a*b*c for a,row in zip(x,H) for b,c in zip(row,y))
    def R(x,y,z,w):
        return sum(sign*(f(H,x,z)*f(H,y,w)-f(H,x,w)*f(H,y,z)) for H,sign in forms)
    C,V,g,k=F(7,3),F(3,5),F(4,3)**2,F(4,3)
    A=V**2*g
    def Q(x,y):
        area=dot(x,x)*dot(y,y)-dot(x,y)**2
        if area==0:return F(0)
        curvature=F(R(x,y,x,y),area)
        observed=k*A*(F(11,12)/C**2-g/3-V**2*curvature/3)
        return area*3/V**2*(F(11,12)/C**2-g/3-observed/(k*A))
    def L(x,z,y):return (Q(add(x,z),y)-Q(add(x,z,-1),y))/4
    def D(x,z,y,w):return (L(x,z,add(y,w))-L(x,z,add(y,w,-1)))/2
    basis=[tuple(int(k==j) for j in range(n)) for k in range(n)]
    for x,y,z,w in product(basis,repeat=4):
        assert (D(x,z,y,w)-D(x,w,y,z))/3==R(x,y,z,w)
        count+=1
print(count,"rational tensor components reconstructed across dimensions 2-5")

# Numerical check of smooth complementary fronts and their normal energy.
def Fstep(t):
    if t<=0:return 0.,0.
    if t>=1:return 1.,0.
    a,b=exp(-1/t),exp(-1/(1-t))
    return a/(a+b), a*b/(a+b)**2*(1/t**2+1/(1-t)**2)
nodes,weights=np.polynomial.legendre.leggauss(128)
def integral(f,lo,hi):
    return (hi-lo)/2*sum(w*f(lo+(hi-lo)*(1+x)/2) for x,w in zip(nodes,weights))
I=integral(lambda x:Fstep(x)[1]**2,0.,1.)
assert I>1
for duration in (2.,5.,20.):
    kT=4/3
    eps=kT*I/duration
    def partial(x):return kT/duration*integral(lambda u:Fstep(u)[1]**2,0.,x)
    cost=2/duration*integral(lambda x:exp(-partial(x))*Fstep(x)[1]**2,0.,1.)
    assert abs(cost-2*(1-exp(-eps))/kT)<1e-11
    assert cost>=2*(1-exp(-kT/duration))/kT
    print("width",duration,"load %.9f matched pair energy %.9f"%(eps,cost))
    for t in (0.,.25,2.,11.,100.):
        for x in np.linspace(-t-duration-1,t+duration+1,501):
            u,v=(t-x)/duration+1,(t+x)/duration+1
            f,du=Fstep(u)
            g,dv=Fstep(v)
            r=f+g-1
            assert du*dv==0. and abs(r-f*g)<1e-13
            if abs(x)<t:assert abs(r-1)<1e-13
            if abs(x)>t+duration:assert abs(r)<1e-13
            assert isclose((du+dv)**2,(-du+dv)**2)
            for sign in (-1,1):
                X=sign*r
                if r>.01:assert (-X-X**4/4)*sign<0
assert abs(exp(-log(4))*(1-exp(-log(4)))-.75*(1-.75))<1e-15
print("7515 seed positions, both signs and nonoverlap passed")

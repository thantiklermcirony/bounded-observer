"""Independent two-level numerical stress check of the quiet-clock bounds."""
from math import pi,sin,cos,sqrt
from cmath import exp
from random import Random
from itertools import product
I=(1,0,0,1)
def mul(a,b):
    x,y,z,w=a
    p,q,r,s=b
    return (x*p+y*r,x*q+y*s,z*p+w*r,z*q+w*s)
def adj(a):
    x,y,z,w=a
    return (x.conjugate(),z.conjugate(),y.conjugate(),w.conjugate())
def scalar(a,c):return tuple(c*x for x in a)
def phase(x,z,t):
    w=sqrt(x*x+z*z)
    if w==0:return I
    c,b=cos(w*t),-1j*sin(w*t)/w
    return (c+b*z,b*x,b*x,c-b*z)
def discrepancy(Z,u):
    return sqrt(sum(abs(a-b)**2 for a,b in zip(Z,scalar(I,exp(1j*u))))/8)
def defect(A):return max(0,1-abs(A[0]+A[3])**2/4)
def test(A,u,idle):
    assert discrepancy(A,u)+abs(u)*sqrt(idle)+1e-9>=abs(sin(u/2))
    assert sqrt(defect(A))+2*abs(u)*sqrt(idle)+1e-8>=abs(sin(u))
rng=Random(192)
for _ in range(5000):
    x,z,u=[rng.uniform(-9,9) for _ in range(3)]
    w=sqrt(x*x+z*z)
    U=phase(x,z,1)
    V=scalar(phase(x,z-u,1),exp(1j*u))
    test(mul(adj(U),V),u,.5-sin(2*w)/(4*w))
    M=rng.randint(1,32)
    A=F=I
    L=mul(U,scalar(phase(0,-u/M,1),exp(1j*u/M)))
    idle=0
    for j in range(M):
        idle+=defect(F)/M
        F=mul(U,F)
        A=mul(L,A)
    test(mul(adj(F),A),u,idle)
print("5000 simultaneous and 5000 split-step comparisons passed")
n=0
for m,s,t in product(range(1,13),(.2,.9,pi/2,pi,2*pi),range(1,101)):
    x=sqrt((2*pi*m)**2-s*s/4)
    U=phase(x,s/2,t)
    V=scalar(phase(x,-s/2,t),exp(1j*s*t))
    assert max(abs(a-b) for a,b in zip(U,I))<1e-10
    assert discrepancy(mul(adj(U),V),s*t)<1e-10
    n+=1
print(n,"sampled alias cases passed")
print("half-record source, u=pi, D up to 1%: dark probability at least", (1-pi*.1)**2)
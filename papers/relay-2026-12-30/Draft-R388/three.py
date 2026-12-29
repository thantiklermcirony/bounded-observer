"""Exact three-carrier exchange calculations and finite two-rate recovery."""
from fractions import Fraction as Q
from math import comb, factorial, cos
from itertools import product
import numpy as np

I=np.eye(2,dtype=object)
X=I[::-1]
Z=np.diag(np.array([1,-1],dtype=object))
E=np.eye(8,dtype=object)
def exchange(i,j):
    return E.reshape([2]*6).swapaxes(i,j).reshape(8,8)
p,q=exchange(1,2),exchange(0,2)
P=[E-p,E+q,E+p,E-q]     # twice the four projectors in chronological order

def mul3(a,b,c):
    return np.kron(a,np.kron(b,c))

def derivatives(a,b):
    # Remove (-i)^k and the common 8*4^4 denominator.
    H=mul3(a,I,I)+mul3(I,a,I)+mul3(I,I,b)
    J=[P[0]@P[0]]+[0*E for _ in range(6)]
    for R in P[1:]:
        Y=[x.copy() for x in J]
        for k in range(1,7):
            J=[H@x-x@H for x in J]
            for j in range(k,7):
                Y[j]+=comb(j,k)*J[j-k]
        J=[R@x@R for x in Y]
    return [x.trace() for x in J]

def orientation():
    for a,b,c in product(range(7),repeat=3):
        u=a*Z
        v=b*Z+c*X
        d=[Q(x-y,8*4**4*factorial(k)) for k,(x,y) in
           enumerate(zip(derivatives(u,v),derivatives(v,u)))]
        assert d[:6]==[0]*6 and -d[6]==(a*a-b*b-c*c)*a*a*c*c
    print("Orientation polynomial: all 343 integer triples exact through degree six.")


# Coefficients in basis 1,i,sqrt(3),i*sqrt(3). Use integer arrays and multiply
# each one-qubit propagator by two. No floating-point square roots here.
def multiply(A,B,fn):
    R=[0*fn(A[0],B[0]) for _ in range(4)]
    for k,x in enumerate(A):
        for j,y in enumerate(B):
            factor=(-1 if k&j&1 else 1)*(3 if k&j&2 else 1)
            R[k^j]+=factor*fn(x,y)
    return R

def event(A,B):
    U=multiply(multiply(A,A,np.kron),B,np.kron)
    V=[P[0],0*E,0*E,0*E]
    for R in P[1:]:
        V=[R@v for v in multiply(U,V,np.matmul)]
    adj=[((-1)**(k%2))*x.T for k,x in enumerate(V)]
    n=[v.trace() for v in multiply(adj,V,np.matmul)]
    assert n[1:]==[0,0,0]
    return Q(n[0],8*4**4*8**6)

def p6():
    A=[0*I,-Z,I,0*I]
    B=[I,0*I,0*I,-X]
    v=event(A,B),event(B,A)
    assert v==(Q(33,1024),Q(57,1024))
    print("Equal intervals pi/6 | Z twice:",v[0],"| 2X twice:",v[1])

def rates():
    rng=np.random.default_rng(388)
    for _ in range(100):
        a,b=rng.uniform(.3,1.2,2)
        c=rng.uniform(-.8,.8)
        dt=.2
        def overlap(t):
            return ((1+c)*cos((a-b)*t)+(1-c)*cos((a+b)*t))/2
        p=np.array([overlap(k*dt)**2 for k in range(4)])
        _,x,y,z=np.sqrt(p)
        y=(1+y)/2
        z=(z+3*x)/4
        r=(z-x*y)/(y-x*x)
        s=r*x-y
        v,w=np.sort(np.roots([1,-r,s]))
        minus,plus=np.arccos([w,v])/dt
        result=[(plus+minus)/2,(plus-minus)/2,2*(x-v)/(w-v)-1]
        assert np.max(np.abs(np.array(result)-[max(a,b),min(a,b),c]))<1e-6
    print("Three nonzero two-carrier delay settings: 100 noiseless inversions.")

if __name__=="__main__":
    orientation()
    p6()
    rates()

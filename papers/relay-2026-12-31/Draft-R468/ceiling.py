"""R468. Eleven-setting herald ceiling, including multiple accepted branches."""
from fractions import Fraction as Q
import numpy as np
from tick import I,S,g
# Each interpolation coefficient satisfies an inequality using rational endpoints.
lo=Q(70710678,10**8)
hi=Q(70710679,10**8)
assert lo*lo< Q(1,2) <hi*hi
C=Q(2)
for a,lim in [(-2,[1330,1206]),(-4,[1057,1045])]:
    for sign,L in zip([1,-1],lim):
        # absolute value of (1 - a/(sign*c))/2 decreases in c
        part=abs((1-a/(sign*lo))/2)
        rad=1+a*a+2*a*(lo if sign>0 else -hi)
        assert 2*part**2*rad/(a*a-1)**2<Q(L,1000)**2
        C+=2*Q(L,1000)
assert C<Q(282,25)
h=Q(1,100)
p=(Q(1,5)+Q(282,25)*h)**2/(1-h*h)
assert p<Q(98,1000)
print("Sum of rational coefficient ceilings",C,"< 11.28")
print("For conditional infidelity <= 0.0001 success at origin <= %.8f"%float(p))

# Exercise the vector telescoping identity for many synthetic amplitude blocks.
rng=np.random.default_rng(4686)
modes=np.moveaxis(np.indices((3,3,3)),0,-1).reshape(-1,3)-1
def point(j,t):
    return np.array([np.pi]*j+[t]+[0.]*(2-j))
for _ in range(100):
    data=rng.normal(size=(27,4,7))+1j*rng.normal(size=(27,4,7))
    def H(k):
        return np.einsum("n,nab->ab",np.exp(1j*modes@k),data)
    z=np.zeros(7,dtype=complex)
    penalty=0.
    for j,a in enumerate([0,-2,-4]):
        for t in ([np.pi/2] if a==0 else [np.pi/4,3*np.pi/4]):
            c,s=np.cos(t),np.sin(t)
            L=1 if a==0 else (1-a/c)/2
            for sign in [1,-1]:
                K=H(point(j,sign*t))
                W=(a+c)*K[j+1]-sign*s*K[0]
                z+=sign*L*W/(s*(a*a-1))
                A=np.zeros(4)
                A[0]=a+c
                A[j+1]=sign*s
                A/=np.linalg.norm(A)
                loss=np.linalg.norm(K-np.outer(A,A@K))
                penalty+=abs(L)*np.sqrt(1+a*a+2*a*c)*loss/(s*abs(a*a-1))
    d=H(np.zeros(3))[0]+H(np.full(3,np.pi))[0]/5
    assert np.linalg.norm(z-d)<1.e-10 and np.linalg.norm(d)<=penalty
print("100 complex degree-one systems with 7 success labels passed the vector identity.")
print("These random coefficient arrays test the algebra alone. They need not be unitary.")

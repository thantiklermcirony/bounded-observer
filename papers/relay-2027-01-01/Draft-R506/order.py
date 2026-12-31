"""Ordered, synthetic operations. No hardware input or fitted duration."""
from math import exp, log, prod, expm1, log1p
import numpy as np

def cubic(r):
    return r*(3-r*r)/2

print("An unchanging total visible contraction of one half, with uneven divisions.")
print("pieces    independent sum    shared sum    gain error")
for n in (1,2,4,16,64,256,1024):
    # Multiplicative signal changes. Index order suffices.
    r=[2**(-(2*i+1)/n**2) for i in range(n)]
    assert abs(prod(r)-.5)<2e-13
    F=[(1-x)**2/4 for x in r]
    shared=[(1-x)/4 for x in r]
    err=abs(prod(x*cubic(x) for x in r)-.5)
    assert err<=expm1(sum(log1p(24*f) for f in F))+1e-12
    assert 4*sum(F)<=max(1-x for x in r)*log(2)+1e-12
    assert sum(shared)>=.125-1e-14
    print("%6d         %.8f    %.8f    %.8f"%(n,sum(F),sum(shared),err))

# Noncommuting, control-dependent product laws. Test the reconstructed
# odd block of a two-slot operation and use an arbitrary nonuniform order.
rng=np.random.default_rng(506517)
I=np.eye(2)
X=I[::-1].copy()
Z=np.diag([1.,-1.])
Y=1j*X@Z
pauli=[I,X,Y,Z]
odd=[4*i+j for i in range(4) for j in range(4) if (i==2)!=(j==2)]
def step(r,a):
    U=np.cos(a)*I+np.sin(a)*(X@Z)
    def channel(M):
        return r*U@M@U.T+(1-r)*np.trace(M)*I/2
    G=np.array([[np.trace(Q@channel(P)).real/2 for P in pauli] for Q in pauli])
    y=G[2,2]
    f=(2-G[1,1]-G[3,3])/4
    G2=np.kron(G,G)[np.ix_(odd,odd)]
    return G2,G2*cubic(y),f*f
# To make chronology matter, change the dephasing axis between adjacent steps.
def dephase(p,V):
    G=np.array([[np.trace(Q@((1-p)*P+p*V@P@V.T)).real/2 for P in pauli] for Q in pauli])
    y=G[2,2]
    G2=np.kron(G,G)[np.ix_(odd,odd)]
    f=(2-G[1,1]-G[3,3])/4
    return G2,G2*cubic(y),f*f
for sample in range(120):
    rows=[]
    for j in range(12):
        if j%2: rows.append(step(1-.05*rng.random(),.2*rng.random()))
        else: rows.append(dephase(.05*rng.random(),X if j%4 else Z))
    A=B=C=np.eye(len(odd))
    for T,E,F in rows:
        assert np.linalg.norm(T-E,2)<=24*F+1e-13
        A=T@A
        B=E@B
        C=C@T
    assert np.linalg.norm(A-C,2)>1e-8
    assert np.linalg.norm(A-B,2)<=expm1(24*sum(f for _,_,f in rows))+1e-12
print("120 noncommuting ordered products passed the synthetic matrix checks.")
print("The norm checks here use the spectral norm of these particular transfer matrices.")

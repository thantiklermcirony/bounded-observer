"""One-axis sharp examples. Exact charge counts and unitary exchange checks."""
from fractions import Fraction as F
from collections import defaultdict
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def convolution(a,b):
    out=defaultdict(F)
    for j,p in a.items():
        for k,q in b.items():
            out[j+k]+=p*q
    assert sum(out.values())==1
    return dict(out)

def combine(laws):
    prob={0:F(1)}
    for law in laws:
        prob=convolution(prob,law)
    return prob

def amplitudes(support,law):
    return np.sqrt([float(law.get(j,0)) for j in support])

def check(P,choices):
    m=len(choices)
    Q=[{-1:1-w,1:w} for w in choices]
    R=[combine([P]*j+Q[j:]) for j in range(m+1)]
    for j in range(m):
        assert convolution(P,R[j])==convolution(Q[j],R[j+1])
    levels=np.arange(-m,m+1)
    assert set().union(*(set(d) for d in R))==set(levels)
    assert len(R[0])==m+1
    assert len([x for x in R[1] if (x-m)%2])==m
    # Incoming states -1,0,1 and receiving states -1,1 are disjoint.
    A=np.r_[amplitudes([-1,0,1],P),0.,0.]
    T=np.add.outer([-1,0,1,-1,1],levels).ravel()
    ref=amplitudes(levels,R[0])
    for j in range(m):
        B=np.r_[0.,0.,0.,amplitudes([-1,1],Q[j])]
        target=amplitudes(levels,R[j+1])
        source=np.kron(A,ref)
        dest=np.kron(B,target)
        U=np.eye(len(T))
        for energy in np.unique(T):
            v=source*(T==energy)
            w=dest*(T==energy)
            assert abs(v@v-w@w)<1e-12
            if v@v<1e-24:
                continue
            # Orthogonal, equal-norm vectors exchange by a reflection.
            U-=np.outer(v-w,v-w)/(v@v)
        assert np.linalg.norm(U.T@U-np.eye(len(T)))<1e-10
        assert np.linalg.norm(U*T[:,None]-U*T[None,:])<1e-12
        result=(U@source).reshape(5,len(levels))
        assert np.linalg.norm(result-np.outer(B,target))<1e-11
        ref=B@result
    return m

runs=steps=0
for m in range(1,9):
    for P in [{0:F(1)},{-1:F(1,5),0:F(1,2),1:F(3,10)}]:
        for qs in [[F(1,2)]*m,[F(j+1,m+2) for j in range(m)]]:
            steps+=check(P,qs)
            runs+=1
print("Single-axis models:",runs,"exact convolution and unitary transfers:",steps)
print("Mixed signs per model 1 to 8. Distinct reference levels always 2m+1.")
print("Equal and varying output probabilities. Incoming silent masses 1 and 1/2.")

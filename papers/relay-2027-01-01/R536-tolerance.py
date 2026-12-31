"""Verify the optimal success versus fidelity curve in a three-age conversion.
Independent of the origin.py exact-conversion linear programme.
"""
import numpy as np
from math import sqrt

def gram(x):return x.conj().T@x
def check(k,p):
    w=np.exp(2j*np.pi/3)
    t=(2/3)**k
    m=(1-t)/3
    a=1/6
    success=a/m
    assert success-1e-12<=p<=1.00000001
    scale=sqrt(a/m)
    other=sqrt((p-a)/(1-m))
    phase=np.array([1,w,w*w])
    # Target y_j^k, auxiliary e_j, and their joint vectors.
    q=np.array([7/9,1/9,1/9])**.5
    target=[]
    for j in range(3):
        x=q*phase**j
        y=x
        for n in range(1,k):y=np.kron(y,x)
        target.append(y)
    Y=np.array(target).T
    E=np.array([np.sqrt([0,.5,.5])*phase**j for j in range(3)]).T
    v=np.column_stack([np.kron(Y[:,j],E[:,j]) for j in range(3)])
    s=other*v+(scale-other)*v.mean(axis=1)[:,None]
    failure=np.array([np.sqrt([0,(1-p)/2,(1-p)/2])*phase**j for j in range(3)]).T
    np.testing.assert_allclose(gram(s)+gram(failure),1.25*np.eye(3)-.25,atol=2e-14,rtol=0)
    best=(sqrt(m*a)+sqrt((1-m)*(p-a)))**2/p
    for j in range(3):
        per=np.linalg.norm(Y[:,j].conj()@s[:,j].reshape(-1,3))**2
        assert abs(per/p-best)<3e-13 and abs(np.linalg.norm(s[:,j])**2-p)<3e-13
    return best

for k in [2,3,4,5]:
    p0=.5/(1-(2/3)**k)
    line=np.array([check(k,p) for p in np.linspace(p0,1,101)])
    assert np.all(np.diff(line)<0) and abs(line[0]-1)<1e-12
    print(f"{k} outputs. Exact success {p0:.9f}, optimal squared fidelity at full acceptance {line[-1]:.10f}, minimum infidelity {1-line[-1]:.10f}")
print("404 isometries. All input Gram entries, acceptance weights and individual target projections checked.")

"""Exact-cycle interpolation without a minimum-variance assumption."""
import numpy as np
from math import pi,sqrt
from stable import coef,nodes

def tick(e,cols,s):
    return (cols*np.exp(-1j*s*e))@cols.conj().T
def trial(p,rng):
    r=3
    delta=np.sort(rng.uniform(-.99*pi,.99*pi,size=r))
    center=rng.uniform(-3.,3.)
    e=(center+nodes(p)[:,None]+delta[None,:]/p).ravel()
    assert np.ptp(e)<2*pi
    def rand(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    basis=np.linalg.qr(rand(r))[0]
    cols=np.kron(np.exp(1j*np.outer(np.arange(p),nodes(p)))/sqrt(p),basis)
    # Full rank launch on the entire position-zero sector, including coherence.
    psi=rand(r)
    psi/=np.linalg.norm(psi)
    launch=np.vstack([psi,np.zeros(((p-1)*r,r))])
    U=tick(e,cols,1)
    assert np.allclose(np.linalg.matrix_power(U,p)[r:,:r],0)
    at=(abs(cols.conj().T@launch)**2).sum(axis=1)
    var=at@e**2-(at@e)**2
    excess=var-(1-1/p**2)*pi**2/3
    assert excess>0
    err=0.
    for s in rng.uniform(-p,2*p,size=6):
        target=abs(coef(p,s))**2
        outcome=tick(e,cols,s)@launch
        actual=(abs(outcome.reshape(p,r,r))**2).sum(axis=(1,2))
        err=max(err,max(abs(actual-target)))
    assert err<2e-10
    return excess

def lifting():
    # A fourth, unoccupied direction with the first root's full-tick phase.
    p=3
    z=nodes(p)
    cols=np.eye(p+1,dtype=complex)
    cols[:p,:p]=np.exp(1j*np.outer(np.arange(p),z))/sqrt(p)
    clean=np.r_[z,z[0]]
    alt=np.r_[z,z[0]+2*pi]
    U=tick(clean,cols,1)
    base=abs(tick(clean,cols,.5)[:,0])**2
    assert np.allclose(base,[4/9,4/9,1/9,0])
    print("Out-of-band launch mass, dark probability, variation, bound")
    for a in (0,.01,.2,pi/4):
        M=np.eye(p+1)
        M[0,0]=M[p,p]=np.cos(a)
        M[p,0]=-np.sin(a)
        M[0,p]=np.sin(a)
        b=cols@M
        assert np.allclose(tick(alt,b,1),U)
        prob=abs(tick(alt,b,.5)[:,0])**2
        eps=abs(b[0,-1])**2
        variation=sum(abs(prob-base))/2
        assert variation<=2*sqrt(eps)+1e-9
        print("%.6f %.6f %.6f %.6f"%(eps,prob[-1],variation,min(1.,2*sqrt(eps))))
    assert np.isclose(prob[-1],1/3)
    assert np.isclose(np.ptp(alt),2*pi)
    print("Original half-tick",np.round(base,6))
    print("Same U at the threshold",np.round(prob,6))
    print("Tag at tick 3",round(abs(np.linalg.matrix_power(U,3)[0,0])**2,6))

def short():
    # A length-four cycle, first three positions 0,0,1.
    F=np.exp(1j*np.outer(np.arange(4),nodes(4)))/2
    prob=abs(tick(nodes(4),F,.5)[2,0])**2
    assert not np.isclose(prob,1/9)
    print("Missing return test. Four-cycle, same first three labels, half-tick %.8f"%prob)
if __name__=="__main__":
    rng=np.random.default_rng(32901)
    tests=[trial(p,rng) for p in range(2,14) for _ in range(35)]
    print(len(tests)*6,"readings passed at positive excess variance, range %.7f to %.7f"%(min(tests),max(tests)))
    lifting()
    short()

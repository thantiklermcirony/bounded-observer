"""Check the binary order measurement with explicit carriers and a proxy ensemble."""
import numpy as np
from scipy.linalg import expm
from scipy.special import j1
if not __debug__:raise RuntimeError('Enable assertions')
rng=np.random.default_rng(567032)
def herm(n):
    t=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    return (t+t.conj().T)/(2*np.sqrt(n))
def avg(A):return np.trace(A)/A.shape[0]
def echo(A,B):
    return A@B@A.conj().T@B.conj().T
def variance(A):
    return np.trace(A@A).real/A.shape[0]
def combine(X,w):
    q=len(X)
    return sum(x*np.kron(np.eye(q**i),np.kron(X,np.eye(q**(len(w)-i-1)))) for i,x in enumerate(w))
for q in (2,3):
    I=np.eye(q)
    A,B=[herm(q) for _ in range(2)]
    for X in [A,B]:
        X-=I*avg(X)
        X/=np.sqrt(variance(X))
    for weights in ((1,),(.6,-.8),(2/3,2/3,1/3)):
        u,v=combine(A,weights),combine(B,weights)
        collision=sum(x**4 for x in weights)
        c=u@v-v@u
        ref=A@B-B@A
        assert abs(avg(c.conj().T@c)-collision*avg(ref.conj().T@ref))<1e-12
        assert abs(avg(u@u@u@u)-(collision*avg(A@A@A@A)+3*(1-collision)))<1e-12
        R=echo(expm(2j*u),expm(2j*v))
        K=np.eye(len(u))
        minus=(K-R)/2
        direct=avg(minus.conj().T@minus)
        serial=np.prod([avg(echo(expm(2j*x*A),expm(2j*x*B))) for x in weights])
        assert abs(direct-(1-serial.real)/2)<2e-12
print("Six finite product inputs: tensor action, repeated mixed-state reset and bit probability agree.")

print("Synthetic complex Hermitian Gaussian controls, 12 pairs at each size")
print("size    m4       comm.    minus(1)  minus(16)  minus(64)")
for q in (16,48,160):
    stats=[]
    for run in range(12):
        A,B=herm(q),herm(q)
        c=A@B-B@A
        vals=[avg(A@A@A@A).real,avg(c.conj().T@c).real]
        for count in (1,16,64):
            z=2j/np.sqrt(count)
            P=echo(expm(z*A),expm(z*B))
            vals.append(.5*(1-(avg(P)**count).real))
        stats.append(vals)
    mean=np.mean(stats,axis=0)
    print(f"{q:4d}",*(f"{v:9.6f}" for v in mean))
theory=[2.,2.]
for count in (1,16,64):
    s=2/np.sqrt(count)
    theory.append(.5*(1-(1-(1-(j1(2*s)/s)**2)**2)**count))
print("law ",*(f"{v:9.6f}" for v in theory))
assert np.all(np.abs(mean-np.array(theory))<[.12,.12,.03,.03,.03])
print("These controls use Gaussian matrices directly, not equilibrium five-door samples.")

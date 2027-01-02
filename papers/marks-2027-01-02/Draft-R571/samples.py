"""An observation-level check. Exact distributions on the 70-state line, then draws."""
import numpy as np
from dress import basis, launch, R, dag, expih, wedge, settings, equal
rng=np.random.default_rng(571962)
phase=np.pi/2
b=.75
k=np.log((10+b)/b)/2
c=np.log(b*(10+b))/2
t=np.pi/(4*k)
h=np.kron(np.eye(2),np.kron(np.diag([1,-1]),np.array([[c,-k],[-k,c]])))
d=np.exp(1j*phase*np.array([int(0 in w and 4 in w)+int(1 in w and 5 in w) for w in basis]))
e=d[:,None]*wedge(expih(h,t))*d.conj()[None,:]
values=np.array([-1,0,1])
def law(j):
    branches=e@launch[j]
    masses=[]
    scores=[]
    for r,M in enumerate(((R+dag(R))/2,(R-dag(R))/(2j))):
        equal(M@M@M,M)
        for x,(u,v,_) in zip(branches.T,settings):
            first=np.vdot(x,M@x).real
            second=np.vdot(M@x,M@x).real
            # Spectral probabilities at -1,0,+1, with 16 equally likely inputs.
            masses.extend(np.array([(second-first)/2,1-second,(second+first)/2])/16)
            scores.extend(4*(2*u-1)*v*1j**r*values)
    assert min(masses)>-1.e-13
    masses=np.maximum(masses,0.)
    equal(masses.sum(),1)
    return np.array(scores),masses/masses.sum()

def run():
    za,pa=law(0)
    zb,pb=law(1)
    expected=-(pb@zb)*(pa@za).conjugate()
    equal(expected,1j/8)
    # Fair sign flips destroy each marginal. Match flips across the pair or redraw.
    equal(-np.mean(np.outer([-1,1],[-1,1]))*(pb@zb)*(pa@za).conjugate(),0)
    second=(pa@(abs(za)**2))*(pb@(abs(zb)**2))
    print("q=1 phi=pi/2   matched expectation 0+0.125i   independent 0")
    print(f"Single-pair product second moment {second:.6f}")
    for matched in (True,False):
        n=2**20
        s=rng.choice([-1,1],size=n)
        r=s if matched else rng.choice([-1,1],size=n)
        a=rng.choice(za,size=n,p=pa)*s
        b=rng.choice(zb,size=n,p=pb)*r
        estimate=-np.mean(b*a.conjugate())
        target=expected if matched else 0.
        se=np.sqrt((second-abs(target)**2)/n)
        print(f"{n} pairs  matched={matched!s:5}  mean {estimate.real:+.6f}{estimate.imag:+.6f}i"
              f"  rms {se:.6f}  marginal means below .02: {bool(max(abs(a.mean()),abs(b.mean()))<.02)}")
        assert abs(estimate-target)<6*se
if __name__=="__main__":
    run()

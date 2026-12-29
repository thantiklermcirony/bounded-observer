"""A finite four-setting test against a whole family of common rates."""
import numpy as np
from itertools import product
from math import log, sin, sqrt
from scipy.linalg import expm

def defect(x):
    return min(abs(x[3]-abs(x[0]*a+x[1]*b+x[2])) for a,b in product((-1,1),repeat=2))

def check():
    delta=.01
    N=2_000_000
    z=.146
    r=2*sqrt(log(8/delta)/N)
    e=z*z/2+z**3/3
    sys=.0004
    threshold=4*(r+sys+e)
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    # Any law of independent delays in the band gives the same guarantee.
    lo,hi=.125,.130
    assert hi*sqrt(5)/2<z
    l,h=2*sin(lo/2),2*sin(hi/2)
    a,b=2*sin(sqrt(5)*lo/2),2*sin(sqrt(5)*hi/2)
    sep=min(3*l-b,a-(2*h-l))
    assert sep-4*(r+sys)>threshold
    print(f"N {N} per setting. Amplitude noise {r:.8f}, systematic {sys:.7f}, remainder {e:.8f}")
    print(f"Reject above {threshold:.8f}, population separation >= {sep:.8f}, detected >= {sep-4*(r+sys):.8f}")
    rng=np.random.default_rng(373)
    print("Split indicator, counts, defect, reject")
    for split in [False,True]:
        probs=[]
        for k in [1,2,2,3]:
            T=(2-k)*X+(k-1)*Z if split else X
            # A uniform mixture of the two endpoint delays.
            p=0.
            for t in [lo,hi]:
                D=expm(-.5j*t*T)-expm(.5j*t*T)
                p+=.5*(np.trace(D@D.conj().T).real/8)
            probs.append(p)
        counts=rng.binomial(N,probs)
        obs=defect(2*np.sqrt(counts/N))
        print(int(split),list(map(int,counts)),f"{obs:.8f}",bool(obs>threshold))
        assert bool(obs>threshold)==split

    # Nonscalar common generators need not be diagonal or commute with the controller.
    # One invisible phase offset per count is removed before bounding the norm.
    n=5
    from pairs import probes,space
    for _ in range(80):
        def rand():
            A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
            return (A+A.conj().T)/2
        T,A,B,C=rand(),rand(),rand(),rand()
        f=rng.normal(size=len(probes(n,1)))
        sig=rand()
        sig=sig@sig
        sig=sig/sig.trace()
        matrices=[]
        for k in (1,2,3):
            F=np.einsum('a,aij->ij',f,probes(n,k))
            G=np.kron(F,T)+np.kron(np.eye(len(F)),A+k*B+k*k*C)
            G-=np.eye(len(G))*np.linalg.eigvalsh(G)[[0,-1]].mean()
            matrices.append(G)
        rate=z/max(np.linalg.norm(G,2) for G in matrices)
        vals=[]
        for v in [0,4,8,12]:
            k=1+v.bit_count()
            s=space(n,k)
            i,j=s.index(1+v),s.index(2+v)
            V=expm(-1j*rate*matrices[k-1]).reshape(len(s),3,len(s),3)
            D=V[i,:,i,:]-V[j,:,j,:]
            vals.append(sqrt(np.trace(D@sig@D.conj().T).real))
        assert defect(vals)<=4*e+1.e-10
    print("80 additional noncommuting common-rate examples within the analytic bound.")

if __name__=="__main__":
    check()

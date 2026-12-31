"""Contact scan. Numerical, finite-width checks of the block inequality."""
import os
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import expm
from math import pi,sqrt

rng=np.random.default_rng(454)
def herm(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (a+a.conj().T)/2
def scan(A,D,B,psi,z):
    n=len(A)
    H=np.block([[A,B.conj().T],[B,D+z*np.eye(len(D))]])
    x=expm(-1j*H)@np.r_[psi,np.zeros(len(D))]
    return np.linalg.norm(x[n:])**2,1-np.linalg.norm(x[:n])**2
def batch(A,D,B,psi,xs):
    n=len(A)
    H=np.block([[A,B.conj().T],[B,D]])
    H=H[None,:,:]+np.asarray(xs)[:,None,None]*np.diag(np.r_[np.zeros(n),np.ones(len(D))])
    w,u=np.linalg.eigh(H)
    v=u@(np.exp(-1j*w)*np.einsum("nij,i->nj",u[:,:n,:].conj(),psi))[:,:,None]
    return (abs(v[:,n:,0])**2).sum(1)
def cost(g,h,x,y):
    return (1+2*y)*(2*g+h/y+g**3/y**2)**2/(x*x+y*y)

def integrals():
    total=0
    small=0
    for n,m in [(1,2),(2,3),(4,3)]:
        for _ in range(4):
            A=herm(n)
            D=herm(m)
            B=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
            B=B/np.linalg.norm(B,2)*rng.uniform(.3,1.7)
            g=np.linalg.norm(B,2)
            h=np.linalg.norm(D@B-B@A,2)
            psi=rng.normal(size=n)+1j*rng.normal(size=n)
            psi/=np.linalg.norm(psi)
            y=max(1.,g,h/g)
            for x in (0.,12.,-48.,192.):
                p,loss=scan(A,D,B,psi,x-1j*y)
                upper=cost(g,h,x,y)
                assert loss>=p-1e-10 and loss<=upper+1e-10
                # Certify a lower sum on a finite interval via the midpoint Lipschitz bound.
                for width in (.25,.0625):
                    l,r=-16.,16.
                    steps=int((r-l)/width)
                    edges=np.linspace(l,r,steps+1)
                    a=(edges[1:]+edges[:-1])/2
                    vals=batch(A,D,B,psi,a)
                    weights=np.diff(np.arctan((edges-x)/y))/pi
                    lower=weights@np.maximum(0.,vals-width/4)
                    assert lower<=loss+1e-9
                    total+=1
                small+=int(upper<.01)
                if n==2 and total%32==0:
                    print(f"Example x={x:6.1f}   y={y:.6f}  finite lower={lower:.8f}  complex loss={loss:.8f}  upper={upper:.8f}")
    print(total,"finite midpoint tests,",small,"analytic upper bounds below 0.01.")

def resonance():
    # A narrow peak with an additional off-resonant but more strongly coupled state.
    x=1000000.
    A=np.zeros((1,1))
    B=np.array([[100.],[pi/2]])
    D=np.diag([0.,-x])
    psi=np.ones(1)
    g=np.linalg.norm(B,2)
    h=np.linalg.norm(D@B-B@A,2)
    y=max(1.,g,h/g)
    peak,away=batch(A,D,B,psi,[x,x+20])
    _,loss=scan(A,D,B,psi,x-1j*y)
    upper=cost(g,h,x,y)
    assert peak>.999 and away<.03 and loss<upper<.01
    print(f"Narrow resonance. Point response {peak:.6f}, 20 units away {away:.6f}.")
    print(f"Poisson average upper {upper:.7f}, complex loss {loss:.7f}. One resonant setting is insufficient.")
    # A forbidden adjustment: D=-a on every trial. No common analytic family remains.
    retuned=[scan(A,np.array([[-a]]),np.array([[pi/2]]),psi,a)[0] for a in (-100.,10.,1000.)]
    assert np.allclose(retuned,1)
    print("Compensating the offset in the source yields probability one. The common-source premise fails.")
if __name__=="__main__":
    integrals()
    resonance()

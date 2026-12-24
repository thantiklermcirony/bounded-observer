"""Independent partial traces, controlled label rotations and finite ring shifts."""
import numpy as np
from math import cos,sin,pi,sqrt
from itertools import product
rng=np.random.default_rng(1171)
def adj(M):return M.conj().T
def check(x,y,tol=1e-10):assert np.max(np.abs(x-y))<tol
def unit(v):return v/np.linalg.norm(v)

def trial(a,b,q,theta):
    # Arbitrary pure joint position amplitudes. Sites 0,1 are inside and 2 is outside.
    n=3
    mask=(np.arange(n)<2)
    good=mask[:,None]&mask[None,:]
    phi=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    phi=unit(phi*good)*sqrt(q)+unit(phi*(~good))*sqrt(1-q)
    psi=unit(rng.normal(size=2)+1j*rng.normal(size=2))
    # Row and column basis record positions and labels on each side of the cut.
    def split(x,y):
        d={}
        for i,j,k in product(range(n),range(n),range(2)):
            for h,z in enumerate([x,y]):
                obs=[(i,h,k),(j,1-h)]
                key=tuple(tuple(v if mask[v[0]]==s else () for v in obs) for s in (True,False))
                d[key]=phi[i,j]*psi[k]*z
        return d
    target=split(1/sqrt(2),1/sqrt(2))
    before=split(a,b)
    rows={x:i for i,x in enumerate(dict.fromkeys(x for x,y in before))}
    cols={y:i for i,y in enumerate(dict.fromkeys(y for x,y in before))}
    def matrix(d):
        out=np.zeros((len(rows),len(cols)),complex)
        for (i,j),v in d.items():out[rows[i],cols[j]]=v
        return out
    W=matrix(target)
    D=matrix(before)
    V=np.eye(len(rows))
    R=np.array([[cos(theta),-sin(theta)],[sin(theta),cos(theta)]])
    for i,j,k in product(range(2),range(2),range(2)):
        r=[rows[((i,h,k),(j,1-h))] for h in range(2)]
        V[np.ix_(r,r)]=R
    check(adj(V)@V,np.eye(len(rows)))
    check(adj(D)@D,adj(V@D)@(V@D))
    predicted=(q+(1-q)*(a+b)/sqrt(2))**2
    check(abs(np.vdot(W,V@D))**2,predicted)
    # Independent optimum over arbitrary inside unitaries by singular values.
    check(np.sum(np.linalg.svd(D@adj(W),compute_uv=False))**2,predicted)
    return predicted
for q in [0,.125,.25,.5,.75,1.]:
    a,b=cos(pi/6),sin(pi/6)
    f=trial(a,b,q,pi/12)
    check(f,trial(b,a,q,-pi/12))
    print(f'both accessible {q:.3f}    best squared fidelity {f:.9f}    error {1-f:.9f}')
for _ in range(200):
    u=rng.uniform(0,pi/2)
    trial(cos(u),sin(u),rng.random(),pi/4-u)
print('212 joint wave packets. Optimal local overlaps agree with matrix singular values.')

# On a ring with odd size the two moving factors each visit every site.
L=11
X=np.roll(np.eye(L),1,axis=0)
T=np.kron(X,X@X)
C=X
I=np.eye(L**2)
Q=np.zeros_like(I)
Q[0,0]=1
occupied=Q.copy()
# Controlled unitary blocks are I - 2Q_t. Work in blocks for the commutator.
Vs=[]
for t in range(L):
    Vs.append(I-2*occupied)
    occupied=T@occupied@T.T
for t in range(L):
    check(T@Vs[t],Vs[(t+1)%L]@T)
    check(Vs[t]@Vs[t],I)
assert np.linalg.norm(T@Vs[0]-Vs[0]@T)>1
# The positive momentum generator is distinguished from its one-step shift.
k=np.arange(L)
U=np.exp(2j*pi*np.outer(k,k)/L)/sqrt(L)
P=U@np.diag(2*pi*k/L)@adj(U)
check(U@np.diag(np.exp(-2j*pi*k/L))@adj(U),X)
H=np.kron(P,np.eye(L))+2*np.kron(np.eye(L),P)
assert np.linalg.norm(H@Vs[0]-Vs[0]@H)>1
# Diagonal marker block already witnesses continuous noncommutation.
print('11-site ring. Fixed local operation fails shift covariance.')
print('Moving marker restores integer-shift covariance. Continuous energy test fails.')

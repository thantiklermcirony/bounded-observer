"""Direct echoes of the five-door Wilson stack. NumPy, no project imports.
Sites labelled by signed depth t across a swap of two doors. All tangential
directions are in one Fourier fiber. The open stack is not Fourier transformed.
"""
from math import pi,cos,sqrt
from itertools import combinations
import numpy as np

if not __debug__:raise RuntimeError('Use assertions')
dag=lambda x:x.conj().T
I=np.eye(4)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
chi=np.kron(Z,np.eye(2))
gamma=np.stack([np.kron(X,np.eye(2))]+[np.kron(Y,s) for s in (X,Y,Z)])
# A fixed orthonormal basis of sum-zero vectors, with simplex normalization.
corners=np.zeros((5,4))
for k in range(1,5):
    corners[:k,k-1]=1
    corners[k,k-1]=-k
    corners[:,k-1]*=sqrt(5/(4*k*(k+1)))
S=np.einsum('ij,jkl->ikl',corners,gamma)
u=sqrt(5/8)
g=(S[0]-S[1])/(2*u)
R=np.kron(np.eye(2),g)
for i in range(5):
    assert np.linalg.norm(S[i]@S[i]-I)<1e-13
    assert np.linalg.norm(chi@S[i]+S[i]@chi)<1e-13
    for j in range(i):
        assert np.linalg.norm(S[i]@S[j]+S[j]@S[i]+I/2)<1e-13

def hop(i,z=1):
    return z*(S[i]-I)
def back(i,z=1):
    return -np.conj(z)*(S[i]+I)
O=np.zeros_like(I)
C=np.block([[O,hop(0)],[back(1),O]])
D=np.block([[O,hop(1)],[back(0),O]])
assert np.linalg.norm(R@C@R-dag(C))<1e-13
assert np.linalg.norm(R@D@R-dag(D))<1e-13

def slab(L,b,depth=1,angles=(0.,0.,0.)):
    kt=np.exp(1j*np.array(angles))
    P=(5+b)*I
    A=np.block([[P,sum(hop(i,z) for i,z in enumerate(kt,2))],
                [sum(back(i,z) for i,z in enumerate(kt,2)),P]])
    J=np.kron(np.eye(2),(I+chi)/2)
    shift=np.eye(L,k=-1)
    A=np.kron(np.eye(L),A)-np.kron(shift,J)-np.kron(shift.T,np.eye(8)-J)
    R0=np.kron(np.eye(L),R)
    C0=np.kron(np.eye(L),C)
    D0=np.kron(np.eye(L),D)
    count=2*depth+1
    M=(np.kron(np.eye(count),A)+np.kron(np.eye(count,k=1),C0)
       +np.kron(np.eye(count,k=-1),D0))
    # Kernel on positive depths, reflected source on strictly negative depths.
    n=8*L*depth
    Y=np.kron(np.eye(count)[::-1,:],R0)
    echo=np.linalg.solve(M,Y[:,-n:])[-n:,:]
    assert np.linalg.norm(echo-dag(echo))<1e-8
    h=(echo+dag(echo))/2
    vals=np.linalg.eigvalsh(h)
    # Independent compression to the unobserved wall subspace ker D0.
    _,vec=np.linalg.eigh(dag(D)@D)
    U=np.kron(np.eye(L),vec[:,:4])
    hidden=dag(U)@R0@A@U
    assert np.linalg.norm(hidden-dag(hidden))<1e-11
    ev=np.linalg.eigvalsh(hidden)
    assert np.count_nonzero(vals < -1e-8)==np.count_nonzero(ev>1e-8)
    return vals[0],ev[-1],sum(vals<-1e-8)

if __name__=='__main__':
    print("b limit:",f"{3*sqrt(10)/2-4:.10f}")
    print("b     L    echo minimum   hidden maximum   negative count")
    for b in (.5,.75):
        for L in (1,2,3,4,5,8,12,16,24):
            e,h,n=slab(L,b)
            assert h>=3.75-u*(5+b-cos(pi/(L+1)))-1e-10
            if b==.75 or L<4:assert not n
            else:assert n>0
            print(f"{b:.2f} {L:3}  {min(0.0,e) if e < -1e-9 else 0.:13.7f}   {h:13.7f}    {n:3}")
    rng=np.random.default_rng(566)
    for j in range(30):
        b=(.5,.75)[j%2]
        ang=rng.normal(0, .2 if j<15 else 2, 3)
        e,h,n=slab(5+j%4,b,depth=2,angles=ang)
        if b==.75:assert not n
    print("Thirty additional nonaligned, deeper slabs passed the inertia check.")

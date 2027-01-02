"""Opposite-end response, stationary sector and common quadratic limit.
Calculations on the full finite matrix and on its one ordered phase sector.
"""
import sys
from pathlib import Path
from math import sqrt,pi,ceil
import numpy as np
from scipy.linalg import solve_banded

if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
ref=here.parent/'Draft-R560'/'reference'
if not ref.exists():ref=here.parents[1]/'outputs'/'Draft-R560'/'reference'
sys.path.insert(0,str(ref))
import stack_holds_it as source
source.doors(5)
G=source.S.tables(5)
source.S.KIND.update(G=G,pairs=True)
source.PRICE=5.
b=.75
source.REST=1-b
I=np.eye(4)
Z=np.zeros((2,2))
dag=lambda a:a.conj().T
sig=np.array([np.block([[Z,s],[dag(s),Z]]) for s in G])
chi=np.diag([1,1,-1,-1])
J=np.kron(np.eye(2),(I+chi)/2)
home=np.vstack([I,I])/sqrt(2)
norm=np.linalg.norm

def blocks(theta):
    z=np.exp(1j*theta)
    d=(5+b)*I
    return np.block([[d,sum(w*(s-I) for w,s in zip(z,sig))],
                     [sum(-w.conjugate()*(s+I) for w,s in zip(z,sig)),d]])

def boundary(theta,L):
    # Open shift in layer-major order with 8 internal states.
    d=blocks(theta)
    band=np.zeros((17,8*L),complex)
    for i in range(8):
        for j in range(8):
            band[8+i-j,j::8]=d[i,j]
    band[16,:-8]=-np.tile(np.diag(J),L-1)
    band[0,8:]=-np.tile(np.diag(np.eye(8)-J),L-1)
    E=np.zeros((8*L,4),complex)
    E[:8]+=J@home
    E[-8:]+=(np.eye(8)-J)@home
    x=solve_banded((8,8),band,E)
    return dag(home)@(J@x[-8:]+(np.eye(8)-J)@x[:8])

def whole(U,L):
    # Archived row in hand,layer,site,spin,ordered pair coordinates.
    W=source.row(U,L)
    N=len(U[0])**2
    V=np.zeros((2,L,2,2,N,2,2,N),complex)
    for a in range(2):
        for j in range(2):
            for s in range(2):
                V[a,a*(L-1),j,s,:,a,s,:]=np.eye(N)/sqrt(2)
    V=V.reshape(2,L,4*N,4*N)
    Uout=V[:,::-1].reshape(8*L*N,4*N)
    return dag(Uout)@np.linalg.solve(W,V.reshape(8*L*N,4*N))

def symbol(theta):
    return sum(s*t for s,t in zip(sig,theta))
def rate(theta):
    # Stable evaluation of 1-|mean(exp(i theta))|^2.
    z=np.exp(1j*theta)
    return sum(abs(x-y)**2 for j,x in enumerate(z) for y in z[:j])/25

rng=np.random.default_rng(566)
for L in [1,2,3,6,10]:
    theta=rng.normal(size=5)
    theta-=theta[-1]
    doors=[np.diag([z,1]) for z in np.exp(1j*theta)]
    full=whole(doors,L).reshape(4,4,4,4)
    for j,x in enumerate([0*theta,theta,-theta,0*theta]):
        assert norm(full[:,j,:,j]-boundary(x,L))<1e-10
    assert norm(boundary(theta*0,L)-I/b**L)<1e-10
print("Full original stack vs banded sector and stationary pole: 20 sectors passed.")
for L in [1,4,8]:
    U=[]
    for _ in range(5):
        Q,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
        U.append(Q)
    X=sum(np.kron(q,q.conj()) for q in U)/5
    Om=np.eye(2).reshape(-1,1)/sqrt(2)
    B=np.kron(I,Om)
    A=whole(U,L)
    filt=np.kron(I,np.eye(4)-np.linalg.matrix_power(X@dag(X),8))
    assert norm(A@B-B/b**L)<2e-10 and norm(filt@A@B)<1e-10
print("Stationary mode b^(-L) removed on 3 noncommuting stacks.")

print("Momentum, L, largest relative scalar and spinor errors on 36 directions")
basis=list(np.eye(5)) + list(rng.normal(size=(31,5)))
for j in range(1,6):
    a=2.**(-2*j)
    L=ceil(4*np.log(a)/np.log(b))
    t=ceil(a**(-3))
    worst=[0.,0.]
    for theta in basis:
        H=symbol(theta)
        p2=np.trace(H@H).real/4
        assert abs(p2-(5*theta@theta-theta.sum()**2)/4)<1e-12
        x=theta/sqrt(p2)
        H=H/sqrt(p2)
        delta=rate(a*x)
        f=-np.expm1(t*np.log1p(-delta))
        D=boundary(a*x,L)
        c=a*a*(4/25)*f/delta
        s=a*f*D/(1-b*b)
        worst[0]=max(worst[0],abs(c-1))
        worst[1]=max(worst[1],norm(s+1j*H)/2)
    print(f"{a:.7f} {L:3} {worst[0]:.8f} {worst[1]:.8f}")
    if j>1:
        assert worst[0]<last[0] and worst[1]<last[1]
    last=worst
assert max(last)<.002
# Euclidean time reflection and the positive-energy projection, all ten walls.
for i in range(5):
    for j in range(i):
        v=sig[i]-sig[j]
        v/=sqrt(5/2)
        theta=rng.normal(size=5)
        theta[j]=theta[i]
        H=symbol(theta)
        d=sqrt(np.trace(H@H).real/4)
        P=(I-1j*H@v/d)/2
        assert norm(P@P-P)+norm(P-dag(P))+abs(np.trace(P)-2)<2e-13
        t=np.array([.1,.4,.9,1.6])
        C=np.exp(-d*(t[:,None]+t[None,:]))
        assert np.linalg.eigvalsh(np.kron(C,P))[0]>-1e-12
print("10 reflection choices passed the rank-two energy projection test.")

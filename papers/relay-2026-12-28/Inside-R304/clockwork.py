"""Static Hamiltonian and the folded hand. Units hbar=1, transfer time pi."""
from math import comb, sqrt, pi, sin, cos
from fractions import Fraction as F
import numpy as np


def hand(j,n):
    if j==n:
        return 0
    if 48<=j<=50:
        return j-47
    return j-3 if j>=51 else j


def envelope(j):
    return set(range(max(0,min(j-46,4)),min(4,j)+1))


def check_schedule(n):
    # Simultaneous support of the timer basis and number flags.
    byhand={}
    for j in range(n+1):
        q=hand(j,n)
        assert envelope(j) and not byhand.get(q,set()).intersection(envelope(j))
        byhand.setdefault(q,set()).update(envelope(j))
    assert set(byhand)==set(range(n-3))
    assert hand(0,n)==hand(n,n)==0
    assert sum(4 in envelope(j) for j in range(n+1))==n-3
    print("Links",n,"hand levels",n-3,"charged data sectors kept separate")


def chain(n):
    d=np.array([sqrt((j+1)*(n-j))/2 for j in range(n)])
    return np.diag(d,1)+np.diag(d,-1)


def check_chain(n):
    H=chain(n)
    x,V=np.linalg.eigh(H)
    assert np.max(abs(x-(np.arange(n+1)-n/2)))<1.e-11
    assert np.linalg.norm(V[0]**2-[comb(n,j)/2**n for j in range(n+1)])<1.e-11
    for t in np.linspace(0,2*pi,33):
        z=V@(np.exp(-1j*t*x)*V[0])
        expected=[sqrt(comb(n,j))*cos(t/2)**(n-j)*(-1j*sin(t/2))**j for j in range(n+1)]
        assert np.linalg.norm(z-expected)<1.e-10


def check_fold(n):
    # Two labels, two orthogonal endpoints on the same hand setting.
    # Use varying entangling steps with exact product equal to a swap.
    rng=np.random.default_rng(304)
    swap=np.eye(4)[:,[2,3,0,1]]
    P=np.eye(4)[:,:2]
    Q=swap@P
    X=P.copy()
    U=np.eye(4)
    W=np.zeros((4*n,2*(n+1)),complex)
    H=np.zeros((4*n,4*n),complex)
    W[:4,:2]=P
    for j in range(n):
        if j==n-1:
            A=swap@U.conj().T
        else:
            A=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
        U=A@U
        X=A@X
        left=slice(4*j,4*j+4)
        k=(j+1)%n
        right=slice(4*k,4*k+4)
        if j==0:
            A=A@P@P.T
        if j==n-1:
            A=Q@Q.T@A
        H[right,left]+=sqrt((j+1)*(n-j))/2*A
        W[right,2*j+2:2*j+4]=X
    H+=H.conj().T
    assert np.linalg.norm(W.conj().T@W-np.eye(2*n+2))<1.e-11
    assert np.linalg.norm(H@W-W@np.kron(chain(n),np.eye(2)))<1.e-10
    x,V=np.linalg.eigh(H)
    for m in (1,2):
        end=V@(np.exp(-1j*m*pi*x)[:,None]*(V.conj().T@W[:,:2]))
        expected=W[:,-2:] if m==1 else W[:,:2]
        assert np.linalg.norm(end-(-1j)**(n*m)*expected)<1.e-10


def tail(n,k):
    return F(sum(comb(n,j) for j in range(k)),2**n)


if __name__=='__main__':
    for n in (51,137,161,181,198,204):
        check_schedule(n)
    for n in (3,4,7,12,51,204):
        check_chain(n)
    for n in (3,4,7,12,51):
        check_fold(n)
    print("Two-label endpoint fold: endpoint spaces and static evolution checked numerically to 1e-10")
    print("First 51 gates: 48 traversals of a beat, 2 light phases, decoding")
    print("204-step padding, miss at the boundary of the half-cycle window",tail(204,51))
    print("Miss probability %.12g"%float(tail(204,51)))
    for target in (3,6,9,12):
        n=next(i for i in range(51,401) if tail(i,51)*10**target<1)
        print("Minimum links for half-cycle miss below 10^-%d:"%target,n)

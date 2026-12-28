"""Independent floating-point audit of the phase-copy bounds.
Usage: python -B audit.py PATH_TO_R341 [WITNESS_DIRECTORY]
Needs NumPy. No optimizer, no input from the reported probabilities of the fits.
"""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
import csv
from math import comb, exp
from pathlib import Path
import sys
import numpy as np

if not __debug__ or len(sys.argv) not in (2,3):
    raise SystemExit("Use enabled assertions and supply PATH_TO_R341 [WITNESS_DIRECTORY]")
src = Path(sys.argv[1])
witness = Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).with_name("witness")
x,means,bars = np.loadtxt(src/"Bao60.csv",delimiter=",",skiprows=1).T
L = len(x)
assert L == 122 and np.all(bars>0)
angles = 2*np.pi*np.arange(L)/L
assert max(abs(angles-x)) < 2e-13


def symmetric(name):
    with (witness/(name+".csv")).open(encoding="utf8",newline="") as f:
        rows = list(csv.reader(f))
    assert list(map(len,rows))==list(range(1,L+1))
    a = np.zeros((L,L))
    for i,r in enumerate(rows):
        a[i,:i+1]=r
    return a+np.tril(a,-1).T


def effect(E):
    ev = np.linalg.eigvalsh(E)
    assert ev[0] > 0 and ev[-1]<1


def binomial(n):
    # Probabilities in the qubit symmetric subspace, computed separately.
    return np.array([comb(n,j)/2**n for j in range(n+1)])


def states(n,phi):
    # A gauge with real overlaps. Its Gram matrix does not depend on
    # the distribution between positive and negative phase copies.
    p=binomial(n)
    return np.sqrt(p)[:,None]*np.exp(1j*np.outer(np.arange(n+1)-n/2,phi))


def direct_lower(n,phi,prefix):
    # Optimize the linear functional for a given witness over effects
    # directly by the positive eigenvalues of the weighted state sum.
    labels=np.loadtxt(witness/(prefix+"weights.csv"),delimiter=",")
    X=states(n,phi)
    R=np.linalg.qr(X,mode="r")
    H=(R*labels)@R.conj().T
    cap=np.maximum(np.linalg.eigvalsh(H),0).sum()
    lower=(means@labels-cap)/(bars@abs(labels))
    # Cross-check the different, supplied dual majorant.
    Z=symmetric(prefix+"dual")
    assert np.linalg.eigvalsh(Z)[0]>0 and np.linalg.eigvalsh(Z-np.diag(labels))[0]>0
    dual=np.trace(R@Z@R.conj().T).real
    assert -1.e-11 < dual-cap < 1.e-5
    assert (means@labels-dual)/(bars@abs(labels))>3
    assert lower>3
    return lower


def absolute_upper():
    X=states(1035,x)
    # Compress the actual printed states into an orthonormal basis.
    R=np.linalg.qr(X,mode="r")
    Ri=np.linalg.inv(R)
    E=Ri.conj().T@symmetric("yes")@Ri
    effect(E)
    measured=np.sum(R.conj()*(E@R),axis=0)
    assert max(abs(measured.imag))<1.e-12
    return max(abs(measured.real-means)/bars)


def invariant_upper():
    # Direct total-charge sectors. Neither congruence-class folding nor
    # integer cosine tables nor complement pairing are used.
    m=2069
    P=binomial(m)
    E=[symmetric(s) for s in ("even","odd")]
    for e in E:effect(e)
    pred=np.zeros(L)
    # Retain more sectors than the integer verifier. Outside sectors use
    # the zero yes effect. Their total mass obeys the fair-coin tail bound.
    radius=320
    assert 2*exp(-2*(radius+1)**2/(2*m))<1.e-20
    for r in range(m-radius,m+radius+1):
        a=np.arange(max(0,r-m),min(m,r)+1)
        # a excitations on the first arm and r-a on the second.
        # The common phase is one global scalar on this sector.
        amp=np.sqrt(P[a])*np.sqrt(P[r-a])
        eta=a-r/2
        X=amp[:,None]*np.exp(1j*np.outer(eta,angles))
        Y=amp[:,None]*np.exp(1j*np.outer(eta,x))
        # Polar isometry J = X (X*X)^(-1/2), fixing the effect to the
        # nominal grid. Apply J E_r J* to the actual printed states.
        G=X.conj().T@X
        vals,W=np.linalg.eigh(G)
        assert vals[0]>1.e-5*vals[-1]
        Ri=(W/np.sqrt(vals))@W.conj().T
        assert np.max(abs(Ri@G@Ri-np.eye(L)))<1.e-10
        A=Ri@(X.conj().T@Y)
        out=np.sum(A.conj()*(E[r%2]@A),axis=0)
        assert max(abs(out.imag))<1.e-13
        pred+=out.real
    return max(abs(pred-means)/bars)


lower=direct_lower(1034,x,"")
upper=absolute_upper()
assert 3.0229<lower<3.0231 and 2.9991<upper<2.9993
print(f"1034 pure copies, spectral lower bound {lower:.6f} bars")
print(f"1035 pure copies, reconstructed effect {upper:.6f} bars")
lower=direct_lower(4137,x/2,"relative-")
upper=invariant_upper()
assert 3.0029<lower<3.0031 and 2.9993<upper<2.9995
print(f"4137 spins, any fixed split, spectral lower bound {lower:.6f} bars")
print(f"2069 + 2069, direct sector effect {upper:.6f} bars")
print("122 printed angles. Numerical cross-check only. No refitting.")


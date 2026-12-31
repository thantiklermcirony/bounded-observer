"""R455. A finite energy bank coupled to one fresh qubit per trial.

Run with Python 3.11, NumPy and SciPy. The dense calculation keeps all
earlier outputs and a purification of every maximally mixed input.
Large-N rows evaluate only the binomial formulas. There is no sampling.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
from math import ceil, exp, pi, sqrt

import numpy as np
from numpy.linalg import norm
from scipy.linalg import expm, null_space, schur
from scipy.stats import binom


def make_unitary(N, L, r, gap):
    strings = ["".join(w) for n in range(N+1) for w in product("01", repeat=n)
               if w.count("1") <= L]
    index = {s:i for i,s in enumerate(strings)}
    D = len(strings)
    bank = np.array([L-s.count("1") for s in strings])
    energy = np.r_[bank, bank+1]
    U = np.zeros((2*D,2*D),complex)
    for s,j in index.items():
        if len(s) == N:
            continue
        i = index[s+"0"]
        a = r if bank[j] else 0.
        U[D+i,D+j] = 1.
        U[i,j] = sqrt(1-a)
        if a:
            U[D+index[s+"1"],j] = sqrt(a)
    fixed = np.any(U,axis=0)
    prescribed = U[:,fixed].copy()
    assert norm(prescribed.conj().T @ prescribed - np.eye(sum(fixed))) < 1e-11

    # The missing columns are the terminal strings. Fill their images
    # inside each fixed total-energy block, then take the logarithm there.
    V = np.zeros_like(U)
    for e in np.unique(energy):
        B = np.flatnonzero(energy==e)
        known, missing = B[fixed[B]], B[~fixed[B]]
        U[np.ix_(B,missing)] = null_space(U[np.ix_(B,known)].conj().T)
        T, Z = schur(U[np.ix_(B,B)],output="complex")
        assert norm(T-np.diag(T.diagonal())) < 1e-11
        V[np.ix_(B,B)] = (Z*(-np.angle(T.diagonal()))) @ Z.conj().T
    eye = np.eye(2*D)
    assert norm(U[:,fixed]-prescribed) == 0
    assert max(norm(U.conj().T @ U-eye), norm(U @ U.conj().T-eye)) < 1e-11
    assert norm(V-V.conj().T) < 1e-11
    free = gap*np.diag(energy)
    assert norm(free @ V - V @ free) < 1e-11
    strength = max(abs(np.linalg.eigvalsh(V)))
    assert strength <= pi+1e-11
    assert norm(expm(-1j*V)-U) < 1e-11
    step = expm(-1j*(free+V))
    assert norm(step-np.exp(-1j*gap*energy[:,None])*U) < 1e-10
    return strings, bank, step, strength


def formulas(N, L, r):
    p = r/2
    tail = binom.sf(L,N,p)
    used = N*p*binom.cdf(L-1,N-1,p) + L*tail
    return tail, used


def classical(N, L, r):
    # Independent recursion on output word and number of flips already used.
    a = np.zeros((1,L+1))
    a[0,0] = 1.
    flip = (np.arange(L+1) < L)*r/2
    for _ in range(N):
        b = np.zeros((2*len(a),L+1))
        b[::2] = a*(.5-flip)
        b[1::2] = a*.5
        b[1::2,1:] += a[:,:-1]*r/2
        a = b
    return a.sum(axis=1)


def dense(N, L, r, gap):
    strings, bank, step, strength = make_unitary(N,L,r,gap)
    D = len(strings)
    # Axes are earlier outputs, bank, input purification. Each new input
    # is paired with its own reference. The same dense step acts every time.
    state = np.zeros((1,D,1),complex)
    state[0,0,0] = 1.
    fresh = np.eye(2)/sqrt(2)
    ideal = np.ones(1)
    for n in range(1,N+1):
        size = 2**n
        before = np.einsum("osi,pj->opsij",state,fresh).reshape(size//2,2*D,size)
        after = step @ before
        assert norm(step.conj().T @ after-before) < 1e-10
        state = after.reshape(size,D,size)
        bank_prob = (abs(state)**2).sum(axis=(0,2))
        assert abs(sum(bank_prob)-1) < 1e-10
        assert sum(p for p,s in zip(bank_prob,strings) if len(s)!=n) < 1e-10

        # Retain the complete joint qubit density matrix, including coherence.
        A = state.reshape(size,-1)
        joint = A @ A.conj().T
        measured = joint.diagonal().real
        assert norm(joint-np.diag(measured)) < 1e-10
        assert norm(measured-classical(n,L,r)) < 1e-10
        ideal = np.kron(ideal,[(1-r)/2,(1+r)/2])
        tv = abs(measured-ideal).sum()/2
        tail, used = formulas(n,L,r)
        gain = gap*(measured @ [w.bit_count() for w in range(size)]-n/2)
        loss = gap*(L-bank_prob @ bank)
        assert max(abs(gain-gap*used),abs(loss-gain)) < 1e-9
        assert tv <= tail+1e-10
        if r == 1 or L >= n:
            assert abs(tv-tail) < 1e-10
    print(f"{N:2} {L:2} {r:8.6f} {gap:7.2f} {D:4} {strength:8.5f}"
          f" {tv:10.7f} {tail:10.7f} {gain:11.6f}")


if __name__ == "__main__":
    rate = 1-exp(-1)
    print("Dense unit-time evolution. D is the bank dimension. Gain is total output energy gain.")
    print(" N  L        r     gap    D    ||V||         TV       tail        gain")
    for N,L in [(3,0),(3,1),(3,3),(5,2)]:
        dense(N,L,rate,3.75)
    dense(5,2,rate,101.25)
    dense(5,2,1.,3.75)
    print("Analytic only, r = 1-exp(-1). L is the mean plus b standard deviations, rounded up.")
    print("      N  b       L      TV bound   gain/(N gap)    L/N")
    for N in (1000,1000000):
        p = rate/2
        for b in (0,3,5):
            L = ceil(N*p+b*sqrt(N*p*(1-p)))
            tail, used = formulas(N,L,rate)
            print(f"{N:7} {b:2} {L:7} {tail:13.6g} {used/N:14.8f} {L/N:8.6f}")
    print("All dense checks passed, including every prefix and inverse step.")

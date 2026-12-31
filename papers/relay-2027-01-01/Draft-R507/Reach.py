"""Actual complex matrix orbits. Thresholds only for these well separated examples."""
import numpy as np
from itertools import combinations
from math import comb


def gates(m, phase):
    I = np.eye(m, dtype=complex)
    S = np.roll(I, 1, axis=0)
    S[0,-1] = phase
    H = I.copy()
    H[-2:,-2:] = np.array([[1,1],[1,-1]]) / np.sqrt(2)
    for A in [S,H]:
        assert np.allclose(A.conj().T@A, I)
    return S,H


def instrument(m, phase):
    I = np.eye(m, dtype=complex)
    letters = []
    def add(*cols):
        A = np.zeros_like(I)
        for j,u in cols:
            A[:,j] = u
        letters.append(A)
    for j in range(m-1):
        add((j,I[j+1]))
    add((m-1,I[0]+I[1]))
    pairs = list(combinations(range(m),2))
    for (i,j),(r,s) in zip(pairs,pairs[1:]):
        add((i,I[r]),(j,I[s]))
    add((m-2,I[0]),(m-1,phase*I[1]))
    G = sum(A.conj().T@A for A in letters)
    assert np.allclose(G,np.diag(G.diagonal()))
    K = [A/np.sqrt(G.diagonal().real) for A in letters]
    assert np.allclose(sum(A.conj().T@A for A in K),I)
    return K


def targets(states):
    V = np.stack(states,axis=1)
    if np.linalg.matrix_rank(V,tol=1e-8)<V.shape[0]:
        return False,False
    G = V.conj().T@V
    phase = {0:1+0j}
    todo = [0]
    while todo:
        j = todo.pop()
        for k in np.flatnonzero(abs(G[j])>1e-9):
            if k not in phase:
                phase[k] = phase[j]*G[k,j]/abs(G[k,j])
                todo.append(k)
    if len(phase) < len(states):
        return False,False
    d = np.array([phase[j] for j in range(len(states))])
    return True, np.max(abs((d.conj()[:,None]*G*d).imag))>1e-8


def search(letters):
    # Real span of projectors preserves C and P. One can test both
    # realness in one basis and confinement to the blocks on this span.
    m = letters[0].shape[0]
    frontier = [np.eye(m,dtype=complex)[0]]
    keep, basis = [], []
    first, depth = None,0
    while frontier:
        chosen = []
        for x in frontier:
            if np.linalg.norm(x)<1e-12:
                continue
            x = x/np.linalg.norm(x)
            P = np.outer(x,x.conj())
            v = np.r_[P.real.ravel(),P.imag.ravel()]
            for _ in range(2):
                for b in basis:
                    v -= (v@b)*b
            norm = np.linalg.norm(v)
            if norm < 1e-9:
                continue
            assert norm>1e-6
            basis.append(v/norm)
            keep.append(x)
            chosen.append(x)
        C,P = targets(keep)
        if C and first is None:
            first = depth
        if P:
            return first,depth
        frontier = [A@x for x in chosen for A in letters]
        depth += 1
        assert len(basis)<=m*m and depth<=m*m+1
    return first,None


print(" m  unitary-C  unitary-P  instrument-P  real controls exclude P")
for m in range(2,11):
    C,P = search(gates(m,1j))
    assert (C,P)==(2*m-3,2*m-2)
    assert search(gates(m,1))==(C,None)
    c,p = search(instrument(m,1j))
    assert p==comb(m+1,2) and c<=comb(m,2)+1
    assert search(instrument(m,1))==(c,None)
    print(f"{m:2} {C:10} {P:10} {p:13}  yes")

X = np.array([[0,1],[1,0]],complex)
Z = np.diag([1.,-1.])
U = [np.eye(2),X,Z,X@Z]
assert np.linalg.matrix_rank(np.stack(U).reshape(4,4))==4
assert search([X,Z])==(None,None)
print("X and Z span all four matrix directions by products. Neither target reached.")

"""Two- and three-measurement histories from an initial tracial state."""
from itertools import combinations, permutations
from math import pi, sqrt, cos
import numpy as np

X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
wait = pi/(2*sqrt(2))
steps = [pi/8, pi*sqrt(3)/8]
tol = 1.e-10


def bit(P,i,m):
    return np.kron(np.kron(np.eye(2**i),P),np.eye(2**(m-1-i)))


def unitary(H,t):
    w,u = np.linalg.eigh(H)
    return (u*np.exp(-1j*t*w)) @ u.conj().T


def measure(Q):
    return [(np.eye(len(Q))+s*Q)/2 for s in [1,-1]]


def history(Q,U,middle=None):
    # Sum products of initial and final signs. When present, the middle
    # answer is discarded after the projective measurement.
    paths = [U] if middle is None else [U @ e @ U for e in measure(middle)]
    total = 0.
    for i,p in enumerate(measure(Q)):
        for j,q in enumerate(measure(Q)):
            for path in paths:
                total += (-1)**(i+j)*np.linalg.norm(q @ path @ p)**2/len(Q)
    return total


def fringe_errors(D,A,Q,links,signs=(1,-1)):
    m = len(Q)
    runs = [((),D)]
    runs += [((a,),D+s*A[a]) for a in range(m) for s in signs]
    runs += [(ab,D+A[ab[0]]+A[ab[1]]) for ab in combinations(range(m),2)]
    # Rows are grids. Columns are idle/other, single, linked, separate.
    out = np.zeros((2,4))
    for active,H in runs:
        for g,h in enumerate(steps):
            for k in range(1,5):
                t = k*h
                U = unitary(H,t)
                for i,q in enumerate(Q):
                    col = 0 if i not in active else 1 if len(active)==1 else 2 if active in links else 3
                    pred = [1., cos(2*t), (1+cos(2*sqrt(2)*t))/2, cos(2*t)][col]
                    f = history(q,U)
                    assert abs(f-np.trace(U.conj().T @ q @ U @ q).real/len(q))<tol
                    out[g,col] = max(out[g,col],abs(f-pred))
    return out


def midpoint(D,A,Q,a,b):
    H = D+A[a]+A[b]
    U = unitary(H,wait)
    idle = history(Q[a],np.eye(len(D)),Q[b])
    full = history(Q[a],U @ U)
    mid = history(Q[a],U,Q[b])
    # Extract odd components for an independent algebra check.
    B,C = [(A[i]-Q[i] @ A[i] @ Q[i])/2 for i in [a,b]]
    value = np.linalg.norm(B @ C-C @ B)**2/(4*len(D))
    return np.array([idle,full,mid,full-mid,value])


def check(name,D,A,Q,links,anti=False,weight=1.):
    assert np.max(fringe_errors(D,A,Q,links))<tol
    for a,b in permutations(range(len(A)),2):
        v = midpoint(D,A,Q,a,b)
        assert abs(v[0]-(0 if anti else 1))<tol
        if tuple(sorted((a,b))) not in links:
            assert abs(v[4])<tol
            continue
        mid = weight if anti else 1.-weight
        assert np.max(abs(v-[0 if anti else 1,1,mid,1.-mid,weight]))<tol
        assert abs(abs(v[2]-v[0])-v[4])<tol
        print(f"{name:17s} {a+1}->{b+1}   "+" ".join(f"{abs(x):.5f}" for x in v))


def main():
    print("Tracial histories. Both signs of singles, both orders of pair fringes.")
    print("Max fringe error below 1e-10 on both four-point grids for each case below.")
    print("Name, order, zero-time insertion, full, midpoint, full-midpoint, normalized commutator^2/4")
    # Three visible bits on a path and a hidden noncommuting drift and fields.
    links = {(0,1),(1,2)}
    Q = [bit(Z,i,4) for i in range(3)]
    B = [bit(X,i,4) for i in range(3)]
    for a,b in links:
        B[b] = B[b] @ Q[a]
    D = bit(37*X-21*Y+10*Z,3,4)
    fields = [bit(C,3,4) for C in [19*Y,41*Z,27*X]]
    A = [b+c for b,c in zip(B,fields)]
    assert all(np.linalg.norm(c @ D-D @ c)>1 for c in fields)
    check("hidden path",D,A,Q,links)
    pair = {(0,1)}
    check("one qubit",np.zeros((2,2)),[X,Z],[Z,X],pair,anti=True)
    D = np.zeros((4,4))
    R,S = bit(Z,0,2),bit(Z,1,2)
    P,T = bit(X,0,2),bit(X,1,2)
    check("decoy",D,[P+S,T+R],[R,S],pair,weight=0.)
    # Direct sum of true and false linked sectors. A spectator changes
    # the parity of the questions while preserving every two-time fringe.
    def sectors(a,b):
        return np.block([[a,D],[D,b]])
    M = [sectors(P,P+S),sectors(R @ T,T+R)]
    N = [sectors(R,R),sectors(S,S)]
    check("mixed",np.zeros((8,8)),M,N,pair,weight=.5)
    check("mixed anti",np.zeros((16,16)),[np.kron(a,np.eye(2)) for a in M],
          [np.kron(N[0],X),np.kron(N[1],Z)],pair,anti=True,weight=.5)
    # A noncommuting drift can be canceled on only one sign of a single.
    plus = fringe_errors(R,[P-R,T],[R,S],set(),(1,))
    both = fringe_errors(R,[P-R,T],[R,S],set())
    assert plus.max()<tol and both.max()>.5
    print(f"Drift decoy: plus-only all errors <1e-10, both signs max error {both.max():.6f}")
    # Frequencies 2*(1+8q) agree exactly on grid 1 for unlinked singles.
    print("Separate, scale 9: max first-grid and second-grid errors")
    e = fringe_errors(D,[9*P,T],[R,S],set())
    assert e[0].max()<tol and e[1].max()>.5
    print(f"<1e-10 {e[1].max():.6f}")
    # Approximate simultaneous integer multiples for sqrt(2), sqrt(3), sqrt(6).
    # Odd scaling preserves the exact midpoint insertion statistics.
    q = 1208606
    s = 1+8*q
    A = [s*P,s*R @ T]
    e = fringe_errors(D,A,[R,S],pair)
    assert e.max()<.09 and e.max()>.001
    for a,b in [(0,1),(1,0)]:
        v = midpoint(D,A,[R,S],a,b)
        assert np.max(abs(v[:4]-[1,1,0,1]))<1.e-7
    print(f"Linked, scale {s}: grid errors {e[0].max():.5f} {e[1].max():.5f}, midpoint errors <1e-7")


if __name__=="__main__":
    main()

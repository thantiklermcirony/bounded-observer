"""Return checks for a fixed quantum phase step. Run with the R341 path.

All phases are handled at the level of polynomial coefficients. Floating
point checks illustrate the exact constructions in Reset.md.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"

from pathlib import Path
import sys
import csv
import numpy as np


def near(a, b):
    assert np.max(np.abs(a-b), initial=0.) < 2e-11


def schedules(root):
    data = {}
    with (root/"gates.csv").open(encoding="utf8", newline="") as stream:
        for trace, j, ar, ai, br, bi in list(csv.reader(stream))[1:]:
            vectors = data.setdefault(trace, [])
            assert int(j) == len(vectors)
            vectors.append([complex(float(ar),float(ai)), complex(float(br),float(bi))])
    assert len(data) == 8
    for name, rows in data.items():
        seq = np.asarray(rows)
        scale = np.linalg.norm(seq,axis=1)
        near(scale,1)
        yield name, seq / scale[:,None]


def ring(blocks, crossing):
    """Advance one pair each tick, crossing the last edge by a fixed rotation."""
    d = 2*len(blocks)
    U = np.roll(np.eye(d,dtype=complex),2,axis=0)
    U[:2,-2:] = crossing
    Q = np.zeros_like(U)
    for t, block in enumerate(blocks):
        Q[2*t:2*t+2,2*t:2*t+2] = block
    near(U.conj().T@U,np.eye(d))
    near(Q.conj().T,Q)
    near(Q@Q,Q)
    return U@(np.eye(d)-Q), U@Q


def chains(M,x,n,b):
    """Check independent forward and backward lists in the input sector."""
    P = M.conj().T@M
    u,v = x,x
    first, second = [], []
    for _ in range(n):
        first.append(P@u)
        u = M@u
    for _ in range(b):
        v = M.conj().T@v
        second.append(v)
    if b:
        near(M.conj().T@v,0)
    L = np.stack(first+second,axis=1)
    near(P@L,L)
    near(L[:,:n].conj().T@L[:,n:],0)
    assert np.linalg.svd(L,compute_uv=False)[-1] > 1e-9
    assert round(np.trace(P).real) >= n+b


def secondary(A,B,x,n,m):
    """First two W coefficients in the case q=N. Here m is the last
    nonzero power of B* on x, controlled by the location of the extra step.
    """
    P = B.conj().T@B
    forward = []
    u=x
    for _ in range(n):
        forward.append(P@u)
        u=B@u
    beta,delta=x,np.zeros_like(x)
    pure,first=[],[]
    for j in range(1,n+3):
        beta,delta=B.conj().T@beta,B.conj().T@delta+A.conj().T@beta
        if j<=m:
            pure.append(beta)
        else:
            near(beta,0)
        if m+2<=j<=n+1:first.append(delta)
        if j==n+1:
            near(delta,np.linalg.matrix_power(A,n)@x)
        if j==n+2:near(delta,0)
    assert len(pure)==m and len(first)==n-m
    for bank in (pure,first):
        L=np.stack(forward+bank,axis=1)
        near(P@L,L)
        near(L[:,:n].conj().T@L[:,n:],0)
        assert np.linalg.svd(L,compute_uv=False)[-1]>1e-9
    assert round(np.trace(P).real) >= n+max(m,n-m)


def run(seq,idle=None,swap=False,m=0):
    """Check one full orbit, its first sharp finish and its reset monomial."""
    n = len(seq)-1
    I = np.eye(2)
    blocks = [np.outer(a,a.conj()) for a in seq[1:]]
    if swap:
        blocks += [0*I]
        crossing = np.diag([1,-1])
        T,q = 2*n+2,n
    else:
        blocks += [I-P for P in reversed(blocks)]
        if idle is not None:
            blocks.insert(2*n-m,idle*I)
        crossing = I
        T,q = 2*n+(idle is not None),n+(idle or 0)
    A,B = ring(blocks,crossing)
    x = np.zeros(len(A),complex)
    x[:2] = seq[0]
    poly = x[:,None]
    for t in range(T):
        if t<n:
            near(poly[2*n:2*n+2],0)
        if t==n:
            near(poly[:2*n],0)
            near(poly[2*n+2:],0)
            assert abs(poly[2*n,0]*poly[2*n,-1])>1e-9
            if swap:
                near(poly[2*n,[0,-1]],0.5)
        if 0<t<T and not (swap and t==n+1):
            near(x.conj()@poly,0)
        nxt = np.zeros((len(A),poly.shape[1]+1),complex)
        nxt[:,:-1] = A@poly
        nxt[:,1:] += B@poly
        poly = nxt
    target = np.zeros_like(poly)
    target[:,q] = x
    near(poly,target)
    if not swap:
        chains(A,x,n,n if idle is None else ((n+1) if idle==0 else 0))
        chains(B,x,n,n if idle is None else ((n+1) if idle==1 else 0))
        if idle==0:secondary(A,B,x,n,m)
        if idle==1:secondary(B,A,x,n,m)
    return len(A),T


if __name__ == "__main__":
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("Run with assertions enabled and the path to Inside-R341.")
    print("Schedule         N    fast D,T   extra tick D,T   example D,T")
    for name,seq in schedules(Path(sys.argv[1])):
        n = len(seq)-1
        fast = run(seq)
        extra = run(seq,idle=0)
        assert run(seq,idle=1)==extra
        for m in sorted({n//2,n}):
            for idle in (0,1):
                assert run(seq,idle=idle,m=m)==extra
        # H diag(1,z) H repeated N times, where H is the Hadamard.
        # The last crossing is Z in this basis, which exchanges the two arms.
        pair = np.tile(np.array([1.,-1.])/np.sqrt(2),(n+1,1))
        pair[0]=[1,0]
        example = run(pair,swap=True)
        assert fast==(4*n,2*n) and extra==(4*n+2,2*n+1) and example==(2*n+2,2*n+2)
        print(f"{name:14} {n:3}      {fast[0]:3},{fast[1]:3}         {extra[0]:3},{extra[1]:3}      {example[0]:3},{example[1]:3}")
    print("Eight schedules checked at two return times, with both extra-tick phase choices.")
    print("Secondary chains checked at extra-step positions m=0, floor(N/2) and N.")
    print("Last column uses a separate cosine curve of the same degree.")
    print("Coefficient, sector and orthogonality checks passed at tolerance 2e-11.")

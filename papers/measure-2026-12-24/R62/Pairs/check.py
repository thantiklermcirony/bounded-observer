"""Check the wedge-spectrum recovery by polynomial identities and dense tests."""
import os

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import combinations
import numpy as np
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")


def symbolic():
    """The factor and remaining quartic are exact polynomials over Z."""
    a, d, r, c, K, x = sp.symbols("a d r c K x")
    w = sp.Matrix(sp.symbols("w:4"))
    m = a*a+d*d
    P = sp.Matrix([a, d])*sp.Matrix([[a, d]])
    S = sp.Matrix([[0, r], [-r, 0]])
    M = P.row_join(S).col_join((-S).row_join(P))
    q = x*x-m*x-r*r
    assert (M*M-m*M-r*r*sp.eye(4)).applyfunc(sp.expand) == sp.zeros(4)
    assert sp.expand(M.charpoly(x).as_expr()-q*q) == 0
    B = sp.diag(K-3*m, M, c)
    B[0,1:5] = w.T
    B[1:5,0] = w
    B[0,5] = B[5,0] = 2*r
    assert sp.expand(B.trace()+m-c-K) == 0
    adj = (w.T*((x-m)*sp.eye(4)+M)*w)[0]
    quartic = ((x-c)*(x-K+3*m)-4*r*r)*q-(x-c)*adj
    assert sp.expand(B.charpoly(x).as_expr()-q*quartic) == 0
    print("Exact k=2 characteristic factor and quartic, trace and mixed-block identity passed.")


def matrix(a, S, c, K, row):
    k = len(a)
    pairs = list(combinations(range(k), 2))
    n = 1+2*k+len(pairs)
    B = np.zeros((n,n))
    B[0,0] = K-3*(a@a)
    P = np.outer(a,a)
    B[1:2*k+1,1:2*k+1] = np.block([[P,S],[-S,P]])
    B[2*k+1:,2*k+1:] = c*np.eye(len(pairs))
    mixed = np.array([2*S[i,j] for i,j in pairs])
    B[1:,0] = B[0,1:] = np.r_[row,mixed]
    return B


def bianchi(k,B):
    # Ordered wedge basis 12, 1i, 2i, ij. A section has positive R_1212.
    wedges = list(combinations(range(k+2),2))
    index = {p:i for i,p in enumerate(wedges)}
    for a,b,c,d in combinations(range(k+2),4):
        residual = (B[index[a,b],index[c,d]]-B[index[a,c],index[b,d]]
                    +B[index[a,d],index[b,c]])
        assert abs(residual) < 1e-11*max(1,np.max(abs(B)))


def decode(v,k,c):
    """The only inputs here are ascending eigenvalues, dimension and calibration."""
    s = k*(k-1)//2
    n = 1+2*k+s
    assert len(v)==n and np.all(np.diff(v)>=0)
    lower = np.minimum(v[1::2]-c, 0).sum()
    upper = np.maximum(v[::-1][1::2]-c, 0).sum()
    return v.sum()+(k-s)*c+lower+upper, lower+upper


def infer_c(v,k):
    """Gap-free calibration for k >= 4, see Checks.md."""
    assert k>=4
    if k>=6:
        return v[2*k+1]
    p, q = 2*((k+1)//2), 2*(k//2)
    return max(0,v[-p-2])+min(0,v[q+1])


def recover_pairs(v,nu,tol):
    # Group numerical ties only in this test of exactly admissible data.
    # This tolerance is not an inverse for unknown noisy lists.
    entries = sorted([(x,1) for x in v]+[(x,-1) for x in nu])
    start = level = 0
    pairs = []
    while start < len(entries):
        value = entries[start][0]
        last = start
        old = level//2
        while last < len(entries) and entries[last][0]-value <= tol:
            level += entries[last][1]
            last += 1
        assert level//2 >= old
        pairs.extend([value]*(level//2-old))
        start = last
    return np.array(pairs)


def close(x,y,tol):
    assert abs(x-y)<=tol,(x,y,tol)


def audit(k,B,K,m,c,tol):
    v = np.linalg.eigvalsh(B)
    total, correction = decode(v,k,c)
    close(total,K,tol)
    close(correction,m-k*c,tol)
    if k == 1:
        close(total,v.sum()+v[1],tol)
    if k == 2 and c == 0:
        close(total,v.sum()+v[1]+v[4],tol)
    if k>=4:
        close(infer_c(v,k),c,tol)
    return v


def orthogonal(rng,n):
    return np.linalg.qr(rng.normal(size=(n,n)))[0]


def wedge(U):
    i,j = np.array(list(combinations(range(len(U)),2))).T
    return U[i[:,None],i]*U[j[:,None],j]-U[i[:,None],j]*U[j[:,None],i]


def trial(k,case,rng):
    a = rng.normal(size=k)
    T = rng.normal(size=(k,k))
    S = (T-T.T)/2
    c = rng.normal() if k>1 else 0.
    K = rng.normal()
    row = rng.normal(size=2*k)
    if case == 0:  # all eigenvalues zero
        a*=0; S*=0; row*=0; K=c=0.
    if case == 1:  # zero mixed block
        a*=0; S*=0
    if case == 2:  # common value c coincides with a mixed eigenvalue
        if k>1:
            c = np.linalg.eigvalsh(np.outer(a,a)-1j*S)[k//2]
    if case == 3:  # no horizontal-mixed entries, rank-one projection
        S*=0; row*=0; c=0.
    if case == 4:  # arbitrarily small spacings
        a*=1e-5; S*=1e-11; row*=1e-10; K*=1e-10; c*=1e-11
    if case == 5:  # repeated skew blocks
        a*=0; S*=0; row*=0
        for i in range(0,k-1,2):
            S[i,i+1],S[i+1,i]=1,-1
        c=0.
    if case>=6 and case%3==0:
        c=0.
    B = matrix(a,S,c,K,row)
    m = a@a
    n = len(B)
    s = k*(k-1)//2
    scale = max(1,np.linalg.norm(B,ord="fro"))
    tol=3e-11*scale
    bianchi(k,B)
    # Independent verification of the compression and both interlacings.
    d = np.linalg.eigvalsh(np.outer(a,a)-1j*S)
    u = np.linalg.eigvalsh(B[1:,1:])
    expected = np.sort(np.r_[np.repeat(d,2),np.full(s,c)])
    assert max(abs(u-expected)) < tol
    assert sum(d>tol) <= (k+1)//2 and sum(d < -tol) <= k//2
    v = audit(k,B,K,m,c,tol)
    assert np.all(v[:-1] <= u+tol) and np.all(u <= v[1:]+tol)
    below = v[1:2*k:2]
    above = v[s+1:s+2*k:2]
    assert max(abs(c+np.minimum(below-c,0)+np.maximum(above-c,0)-d)) < tol
    if k==2 and c==0:
        close(v[1],d[0],tol)
        close(v[4],d[1],tol)
    physical = wedge(orthogonal(rng,k+2))
    image = physical@B@physical.T
    bianchi(k,image)
    audit(k,image,K,m,c,tol)
    O = orthogonal(rng,n)
    M = O@B@O.T
    v = audit(k,M,K,m,c,tol)
    # Remove the Bianchi condition as a separate algebraic challenge.
    if s:
        G=B.copy()
        G[0,-s:]=G[-s:,0]=rng.normal(size=s)
        audit(k,G,K,m,c,tol)
    # Replace the calibrated block with a diagonal curvature operator
    # (an algebraic curvature tensor) including both ties and distinct entries.
    alt = B.copy()
    nu = rng.normal(size=s)
    if s and case%2 == 0:
        nu[:min(3,s)] = d[0]
    if s:
        alt[-s:,-s:] = np.diag(nu)
    bianchi(k,alt)
    vals = np.linalg.eigvalsh(O@alt@O.T)
    got = recover_pairs(vals,nu,tol)
    assert len(got) == k and max(abs(got-d)) < 2*tol
    close(vals.sum()-nu.sum()+got.sum(),K,2*k*tol)
    # A bad calibration need not have any effect at k=1.
    dc = (-1)**case*(.7 if case%4 else 1e-5)
    wrong=decode(v,k,c+dc)[0]
    diff=(K-wrong)*np.sign(dc)
    assert (3*s//2)*abs(dc)-tol <= diff <= ((3*s+1)//2)*abs(dc)+tol
    # General symmetric operator errors. The noisy input need not be physical.
    E=rng.normal(size=(n,n))
    E=(E+E.T)/2
    delta=scale*(1e-5 if case%2 else 1e-8)
    E*=delta/max(abs(np.linalg.eigvalsh(E)))
    y=np.linalg.eigvalsh(M+E)
    assert abs(decode(y,k,c)[0]-K) <= (n+n//2)*delta+tol
    assert abs(decode(y,k,c+dc)[0]-K) <= (n+n//2)*delta+((3*s+1)//2)*abs(dc)+tol
    if k>=4:
        assert abs(infer_c(y,k)-c) <= (2 if k<6 else 1)*delta+tol
    if case==0:  # operator-error constant attained with a scalar perturbation
        close(decode(v+delta,k,0)[0],(n+n//2)*delta,tol)
        close(decode(v,k,dc)[0],-((3*s+1)//2)*dc,tol)


if __name__=="__main__":
    symbolic()
    rng=np.random.default_rng(620317)
    for k in range(1,9):
        for case in range(64):
            trial(k,case,rng)
        print(f"k={k}  wedge dimension={(k+2)*(k+1)//2:2d}  64 cases passed")
    print("512 cases plus arbitrary calibrated diagonal blocks, Bianchi identities,")
    print("induced and full rotations, interlacing, degeneracies, operator errors,")
    print("false c and gap-free k>=4 scalar calibration checks passed.")

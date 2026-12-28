"""R331. Measure two winding costs and compare them with two tree counts."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.linalg import splu, eigsh


def scattered(n, seed):
    """Choose one triangle per translation orbit by centroid, then forget lengths."""
    p = np.random.default_rng(seed).random((n, 2))
    images = np.array([(i, j) for i in (0, 1, -1) for j in (0, 1, -1)])
    q = (images[:, None, :] + p).reshape(-1, 2)
    # Same buffer as the original survey, in a unit cell.
    b = 3.5 / np.sqrt(n)
    mask = ((q > -b) & (q < 1+b)).all(axis=1)
    t = np.flatnonzero(mask)[Delaunay(q[mask]).simplices]
    mid = q[t].mean(axis=1)
    t = t[((mid >= 0) & (mid < 1)).all(axis=1)]
    assert len(t) == 2*n
    return p, t % n


def grid(n, stripe=False):
    p = np.indices((n,n)).reshape(2,-1).T/n
    def at(i,j):
        return (i % n)*n + (j % n)
    t = []
    for i in range(n):
        for j in range(n):
            a,b,c,d = at(i,j), at(i+1,j), at(i+1,j+1), at(i,j+1)
            if stripe and i % 2:
                t.extend(((a,b,d),(b,c,d)))
            else:
                t.extend(((a,b,c),(a,c,d)))
    return p, np.array(t)


def refine(p, t):
    """Stellar subdivision of every face."""
    z = p[t] - p[t[:, :1]]
    mid = (p[t[:,0]] + (z-np.rint(z)).mean(axis=1)) % 1
    v = np.arange(len(t)) + len(p)
    return np.vstack([p,mid]), np.vstack([
        np.column_stack((t[:,i], t[:,(i+1)%3], v)) for i in range(3)])


def webs(p, t):
    """Oriented bonds and winding numbers for primal and dual graphs."""
    a = t.ravel()
    b = np.roll(t,-1,axis=1).ravel()
    n = len(p)
    code = a*n+b
    assert len(np.unique(code)) == len(code) and np.all(a != b)
    perm = np.argsort(code)
    rev = perm[np.searchsorted(code[perm], b*n+a)]
    assert np.array_equal(a[rev],b) and np.array_equal(b[rev],a)
    take = np.flatnonzero(a < b)
    # Primal edge winds by w. The lifted edge is p[b] + w - p[a].
    w = -np.rint(p[b]-p[a]).astype(int)
    w3 = w.reshape(-1,3,2)
    assert not w3.sum(axis=1).any()
    local = (w3.cumsum(axis=1)-w3).reshape(-1,2)
    # Choose dual edge from right face to left face. Match lifts at endpoint b.
    l, r = take, rev[take]
    wd = local[r] - local[l] - w[l]
    assert np.array_equal(w[l].T @ wd, [[0,1],[-1,0]]) or np.array_equal(w[l].T @ wd, [[0,-1],[1,0]])
    return (n, a[l], b[l], w[l]), (len(t), r//3, l//3, wd)


def incidence(web, theta=None):
    n,i,j,w = web
    phase = np.ones(len(i)) if theta is None else np.exp(1j*(w@theta))
    return coo_matrix((np.column_stack((-np.ones(len(i)), phase)).ravel(),
                      (np.repeat(np.arange(len(i)),2), np.column_stack((i,j)).ravel())),
                      shape=(len(i),n)).tocsc()


def stiffness(web, c=None):
    n,i,_,w = web
    c = np.ones(len(i)) if c is None else c
    B = incidence(web)
    L = (B.T @ diags(c) @ B).tocsc()
    lu = splu(L[1:,1:], permc_spec='MMD_AT_PLUS_A')
    phi = lu.solve((B.T @ (c[:,None]*w))[1:])
    H = w - B[:,1:] @ phi
    assert np.max(np.abs(B.T@(c[:,None]*H))) < 1e-10
    return H.T @ (c[:,None]*H), np.log(np.abs(lu.U.diagonal())).sum(), L, H


def shell(L, n, shift=0.0):
    # n is the number of primal sites, fixing the same period convention for both fields.
    vals = eigsh(L + shift*eye(L.shape[0]), 5, sigma=-1e-5, which='LM',
                 v0=np.random.default_rng(953).normal(size=L.shape[0]),
                 return_eigenvectors=False)
    return np.sort(vals)[1:].mean()*n/(2*np.pi)**2


def measure(p, t, c=None):
    P,D = webs(p,t)
    G,lt,L,H = stiffness(P,c)
    Gd,ltd,Ld,Hd = stiffness(D,None if c is None else 1/c)
    h = np.linalg.det(G)
    tree = np.exp(ltd-lt+(0 if c is None else np.log(c).sum()))
    assert abs(h/tree-1) < 1e-9
    assert np.max(abs(Gd-G/h)) < 1e-10
    assert np.allclose(abs(H.T@Hd), [[0,1],[1,0]], atol=1e-10)
    k = len(t)/len(p)*h
    if c is None:
        assert k >= 6-1e-9
    return k,G,L,Ld

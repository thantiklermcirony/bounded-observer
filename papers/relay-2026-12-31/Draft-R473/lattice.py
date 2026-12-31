"""R473. Finite lattice checks for the three spatial shifts and onsite phase.

Standalone NumPy calculation. The inertia and gap tests here use floating
point. They illustrate the construction and are not interval certificates.
"""
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


PI = np.pi
MU = 0.37
E = np.eye(4, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.])
G = [np.kron(X, np.eye(2)), np.kron(Y, np.eye(2)),
     np.kron(Z, X), np.kron(Z, Y)]
CHI = G[0] @ G[1] @ G[2] @ G[3]
P = [(E+g)/2 for g in G]
RAIL = np.array([2., 1., 1., 1., 1.])/np.sqrt(8)
R = 2*np.outer(RAIL, RAIL)-np.eye(5)


def check(x, y, tol=2e-10):
    error = np.max(np.abs(x-y))
    assert error < tol, error


def links(L, kind):
    """T1,T2 act on (x,y), T3,T4 on z. Columns label source sites."""
    N = L**2
    theta = 2*PI/N
    x, y = np.unravel_index(np.arange(N), (L, L))
    z = np.arange(N)
    tx = np.zeros((N, N), complex)
    ty = tx.copy()
    phase = -theta*L*y*(x == L-1)
    tx[L*((x+1) % L)+y, z] = np.exp(1j*phase) if kind != "free" else 1
    ty[L*x+(y+1) % L, z] = (1 if kind in ("free", "strip") else
                             np.exp(1j*theta*(x-L//2)))
    tz = np.roll(np.eye(N, dtype=complex), 1, axis=0)
    angle = MU+theta*(z-N//2)
    if kind == "reversed":
        angle = -angle
    elif kind in ("free", "passive"):
        angle = MU+0*z
    elif kind == "strip":
        # Phase increments on the first N/4 edges, constant elsewhere.
        width = N//4
        angle = MU+2*PI*(np.minimum(z, width)/width-1)
    else:
        assert kind == "forward"
    return tx, ty, tz, np.diag(np.exp(1j*angle))


def test_pair(a, b, orientation):
    """All normalized traces of nontrivial ordered powers vanish.

    Together with the Weyl relation this checks trace orthogonality of the
    N^2 monomials without allocating a Gram matrix of size N^2 by N^2.
    """
    n = len(a)
    phase = np.exp(2j*PI*orientation/n)
    check(b@a, phase*(a@b))
    eye = np.eye(n)
    check(a.conj().T@a, eye)
    check(b.conj().T@b, eye)
    u = v = eye
    for j in range(n):
        for k in range(n):
            check(np.sum(u*v.T)/n, int(j == k == 0))
            v = v@b
        check(v, eye*(v[0, 0]))
        u, v = u@a, eye
    check(u, eye*u[0, 0])


def blocks(t):
    """Blocks of chi D(3) ordered by z, spin, (x,y)."""
    tx, ty, tz, clock = t
    n = len(tx)
    eye = np.eye(n)
    check(tz, np.roll(eye, 1, axis=0))
    check(clock, np.diag(clock.diagonal()))
    base = 3*np.kron(CHI, eye)
    for p, a in zip(P[:2], [tx, ty]):
        c = np.kron(CHI@p, a)
        base -= c+c.conj().T
    down = -np.kron(CHI@P[2], eye)
    onsite = -np.kron(CHI@P[3], eye)
    diag = []
    for phase in clock.diagonal():
        c = phase*onsite
        b = base+c+c.conj().T
        check(b, b.conj().T)
        diag.append(b)
    return diag, down


def schur(diag, down, offset):
    """Eliminate z blocks in order, saving the last block for the seam."""
    n = len(diag)
    delta = offset*np.eye(len(down))
    b = diag[0]+delta
    last = diag[-1]+delta
    edge = down.copy()                    # block (0,n-1)
    count = 0
    for j in range(n-1):
        check(b, b.conj().T)
        vals, vec = np.linalg.eigh(b)
        assert np.min(abs(vals)) > 1e-7
        count += int(np.sum(vals > 0))
        rhs = np.hstack((down.conj().T, edge))
        sol = vec@((vec.conj().T@rhs)/vals[:, None])
        check(b@sol, rhs, 1e-8)
        u, v = np.hsplit(sol, 2)
        last -= edge.conj().T@v
        if j < n-2:
            b = diag[j+1]+delta-down@u
            edge = -down@v
            if j == n-3:
                edge += down.conj().T
    check(last, last.conj().T)
    vals = np.linalg.eigvalsh(last)
    assert np.min(abs(vals)) > 1e-7
    return count+int(np.sum(vals > 0))


def dense(t):
    """Independent matrix assembly in the order spin, (x,y), z."""
    unit = np.eye(len(t[0]))
    k = 3*np.kron(CHI, np.kron(unit, unit))
    for j, link in enumerate(t):
        a = np.kron(link, unit) if j < 2 else np.kron(unit, link)
        k -= np.kron(CHI@P[j], a)+np.kron(CHI@(E-P[j]), a.conj().T)
    check(k, k.conj().T)
    return np.linalg.eigvalsh(k)


def inertia(L, kind):
    t = links(L, kind)
    orientation = {"forward": 1, "reversed": -1, "passive": 0}[kind]
    test_pair(*t[:2], 1)
    if orientation:
        test_pair(*t[2:], orientation)
    else:
        check(t[3], np.exp(1j*MU)*np.eye(L*L))
    diag, down = blocks(t)
    size = len(diag)*len(down)
    counts = [schur(diag, down, x) for x in (-.2, 0., .2)]
    assert len(set(counts)) == 1, counts
    pos = counts[1]
    index = size//2-pos
    assert index == -orientation
    if L == 4:
        eig = dense(t)
        assert int(np.sum(eig > 0)) == pos and np.min(abs(eig)) > .2
    print(f"{L:2d} {kind:9s} {size:6d} {pos:6d} {size-pos:6d} {index:4d}")


def tick(w, t):
    """One complete R472 step. Columns index initial internal states."""
    s = np.empty_like(w)
    s[0] = np.einsum("ij,jabk->iabk", CHI, w[0])
    for j, link in enumerate(t):
        u = w[j+1]
        if j >= 2:
            u = u.swapaxes(1, 2)
        branch = np.zeros_like(u)
        for spin, move in ((P[j], link), (E-P[j], link.conj().T)):
            branch -= np.einsum("ij,ab,jbck->iack", CHI@spin, move, u,
                                optimize=True)
        s[j+1] = branch.swapaxes(1, 2) if j >= 2 else branch
    joint = (w+1j*s).reshape(5, -1)
    return (np.exp(-1j*PI/3)/2*((np.eye(5)-1j*R)@joint)).reshape(w.shape)


def compare(L):
    """All 20 initial spin and route components at a localized launch."""
    n = L*L
    xy = (L//2)*L+L//2
    w = np.zeros((5, 4, n, n, 20), complex)
    w[:, :, xy, n//2] = np.eye(20).reshape(5, 4, 20)
    tables = [links(L, k) for k in ("free", "forward", "strip")]
    states = [w]*3
    for q in range(1, L//2):
        states = [tick(a, t) for a, t in zip(states, tables)]
        a, b, c = [s.reshape(-1, 20) for s in states]
        for mat in (a, b, c):
            check(mat.conj().T@mat, np.eye(20))
        check(c, a)
        err = np.linalg.norm(b-a, 2)
        cap = (2*PI/n)*q*(q-1)/(2*np.sqrt(2))
        assert err <= cap+1e-11
        if q > 1:
            assert err > 1e-4
        print(f"{L:2d} {q:4d} {err:.9f}   {cap:.9f}")
    # A separate controlled-path experiment reaches the seam in L/2 calls.
    for t, sign in zip((tables[0], tables[2]), (1, -1)):
        u = np.linalg.matrix_power(t[0], L//2)
        check(u[:, xy], sign*u.conj().T[:, xy])


if __name__ == "__main__":
    for j, a in enumerate(G):
        check(a, a.conj().T)
        check(a@CHI, -CHI@a)
        for k, b in enumerate(G):
            check(a@b+b@a, 2*E if j == k else 0)
    check(CHI@CHI, E)
    check(R@R, np.eye(5))
    print("Uniform pairs, mu=0.37. Numerical inertia unchanged at shifts +/-0.2")
    print(" L field       size    pos    neg  nu")
    for side in (4, 6):
        for setting in ("forward", "reversed", "passive"):
            inertia(side, setting)
    print("Weyl trace orthogonality checked for each active pair")
    print("20-column point launch, uniform field vs free walk")
    print(" L tick   op error      upper bound")
    for side in (4, 6):
        compare(side)
    print("Separate strip example: equality before L/2, seam contrast at L/2")
    print("No index assertion for the small strip examples")


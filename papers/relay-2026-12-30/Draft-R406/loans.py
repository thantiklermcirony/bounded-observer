"""Loans.md. Deterministic finite-register tests. Run with assertions and NumPy."""
from math import comb, log, sqrt
from itertools import product
from collections import Counter
import numpy as np


def dag(x):
    return x.conj().T


def check(a, b, tol=2e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def kron(*args):
    out = np.array(1.)
    for a in args:
        out = np.kron(out, a)
    return out


def entropy(x):
    w = np.linalg.eigvalsh(x)
    assert w.min() >= -1e-10
    w = w[w > 1e-13]
    return -np.sum(w*np.log(w))


I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
singlet = np.array([0., 1., -1., 0.])/sqrt(2)
P = np.outer(singlet, singlet)
sectors = [P, np.eye(4)-P]


def ensemble(n):
    words = list(product(range(2), repeat=n))
    q = np.array([(j+1)**2+(3 if sum(w) == 0 else 0)
                  for j, w in enumerate(words)], dtype=float)
    q /= q.sum()
    ranks = np.array([3**sum(w) for w in words])
    tau = np.zeros((4**n, 4**n))
    for w, prob, rank in zip(words, q, ranks):
        tau += (prob/rank)*kron(*(sectors[s] for s in w))
    divergence = np.sum(q*np.log(q*4**n/ranks))
    check(n*log(4)-entropy(tau), divergence)
    return tau, divergence


def partials(rho, d, r):
    z = rho.reshape(d, r, d, r)
    return np.trace(z, axis1=1, axis2=3), np.trace(z, axis1=0, axis2=2)


def slot_gate(n):
    # A,B,R[0],...,R[n-1] -> A,R[0],R[1],...,R[n-1],B.
    size = 2**(n+2)
    G = np.zeros((size, size))
    for j in range(size):
        w = format(j, f"0{n+2}b")
        G[int(w[0]+w[2:]+w[1], 2), j] = 1.
    return G


def op(n, j, M):
    return kron(*[M if i == j else I for i in range(n)])


def single_gate(n):
    # Explicit images of wire X,Z (index 0), followed by register X_i,Z_i.
    xs = [kron(I, *([X]*n)), op(n+1, 0, X)]
    zs = [op(n+1, 0, X)@op(n+1, 1, Z),
          kron(Z, *([X]*n))]
    for i in range(1, n):
        xs.append(op(n+1, i, Z)@op(n+1, i+1, Z))
        zs.append(kron(*([I]*(i+1)), *([X]*(n-i))))
    size = 2**(n+1)
    p = np.eye(size)
    for z in zs:
        p = p@(np.eye(size)+z)/2
    check(np.trace(p), 1.)
    blank = p[:, np.argmax(p.diagonal())]
    blank = blank/np.linalg.norm(blank)
    U = np.zeros((size, size))
    for j in range(size):
        column = blank
        for i, bit in enumerate(format(j, f"0{n+1}b")):
            if bit == "1":
                column = xs[i]@column
        U[:, j] = column
    check(dag(U)@U, np.eye(size))
    for i in range(n+1):
        check(U@op(n+1, i, X)@dag(U), xs[i])
        check(U@op(n+1, i, Z)@dag(U), zs[i])
    # Memory Pauli path and its transport into the incoming wire.
    path = []
    for i in range(n):
        path.extend([op(n, i, X), op(n, i, Z)@(op(n, i+1, Z)
                                             if i+1 < n else np.eye(2**n))])
    for j, p in enumerate(path):
        wire = X if j == 0 else (Z if j == 1 else I)
        previous = np.eye(2**n) if j == 0 else path[j-1]
        check(U@kron(I, p)@dag(U), kron(wire, previous))
    return U


def apply(U, state, i, count, side, r):
    # Act on tensor factor i and the register, leaving all columns untouched.
    view = state.reshape(*([side]*count), r, -1)
    y = np.moveaxis(view, (i, count), (0, 1))
    t = U@y.reshape(side*r, -1)
    return np.moveaxis(t.reshape(y.shape), (0, 1), (i, count)).reshape(state.shape)


def run(U, tau, n, side, cost):
    r, d = 2**n, 4**n
    count = 2*n if side == 2 else n
    rho = kron(tau, np.eye(r)/r)
    target = rho.copy()
    def update(state, gate, i):
        z = apply(gate, state, i, count, side, r)
        return dag(apply(gate, dag(z), i, count, side, r))
    for i in reversed(range(count)):
        rho = update(rho, dag(U), i)
        check(partials(rho, d, r)[1], np.eye(r)/r)
    check(partials(rho, d, r)[0], np.eye(d)/d)
    check(log(d*r)-entropy(rho), cost)
    for i in range(count):
        rho = update(rho, U, i)
        check(partials(rho, d, r)[1], np.eye(r)/r)
    check(rho, target)


def quantum():
    for n in (1, 2, 3):
        d = 4**n
        tau, cost = ensemble(n)
        two = slot_gate(n)
        one = single_gate(n)
        weights = np.array([j.bit_count() for j in range(len(two))])
        check(two*weights[None, :], weights[:, None]*two)
        for target, budget in [(tau, cost), (kron(*([P]*n)), log(d))]:
            run(two, target, n, 4, budget)
            run(one, target, n, 2, budget)
        print(f"N={n}, D={2**n}: paired and unclocked single-qubit gates "
              f"passed. Full record cost {cost:.8f} nats.")
    for n in range(1, 65):
        # Apply the derived conjugation law to each generator in parallel.
        h = np.eye(2*n, dtype=int)
        rows = []
        for _ in range(n):
            first = h[:2].copy()
            h = np.vstack([h[1:], np.zeros_like(h[:1])])
            rows.extend(first ^ h[:2])
            h = np.vstack([h[1:], np.zeros_like(h[:1])])
        assert not h.any()
        check(rows, np.eye(2*n)+np.eye(2*n, k=1))
    print("Adjacent-bit test matrices triangular through N=64.")


def classical():
    # Pauli labels add by XOR on each Bell state, irrelevant phases removed.
    paul = [I, Z, X, X@Z]
    basis = [kron(I, p)@singlet for p in paul]
    check(np.array(basis)@np.array(basis).T, np.eye(4))
    for a, b, y in product(range(4), repeat=3):
        check(abs(basis[y ^ a ^ b]@kron(paul[a], paul[b])@basis[y]), 1.)
    for n in range(1, 7):
        state = [list(r) for r in product(range(2), repeat=2*n)]
        mask = [[] for _ in state]
        for k in range(2*n):
            for r, w in zip(state, mask):
                code = 2*r[0]+r[1]
                if k % 2:
                    w[-1] ^= code
                else:
                    w.append(code)
                r[:] = r[1:]+[r[0]^r[1]]
            assert len(set(map(tuple, state))) == 4**n
        assert len(set(map(tuple, mask))) == 4**n
    print("Single-qubit controlled Pauli masks cover every label for N=1 through 6.")


def charge():
    # Check charge-preserving classical pair columns and complete in sectors.
    W = np.zeros((16, 16))
    level = np.array([1, 0, 0, 0])
    q = np.array([i.bit_count()+level[r] for i in range(4) for r in range(4)])
    for i in range(4):
        W[:, 5*i] = kron(singlet, np.eye(4)[3-i])
    for x in set(q):
        slots = np.flatnonzero(q == x)
        free = [i for i in slots if i % 5]
        cols = [W[:, i] for i in slots if i % 5 == 0]
        for j in slots:
            v = np.eye(16)[:, j]
            for c in cols:
                v -= (v@c)*c
            if np.linalg.norm(v) > 1e-9:
                v /= np.linalg.norm(v)
                W[:, free.pop()] = v
                cols.append(v)
        assert not free
    check(W.T@W, np.eye(16))
    check(W*q[None, :], q[:, None]*W)
    for i in range(4):
        check(W[:, 5*i], kron(singlet, np.eye(4)[3-i]))
    # Count multiplicities of differences rather than enumerating vectors.
    for n in range(1, 33):
        ex = Counter()
        for i, j in product(range(n+1), repeat=2):
            ex[n+i-j] += comb(n, i)*comb(n, j)
        assert all(ex[k] == comb(2*n, k) for k in range(2*n+1))
    print("Energy-conserving classical pair extension passed. Difference counts passed through N=32.")


def reductions():
    gen = np.random.default_rng(40628)
    for r in (2, 3, 4, 5):
        x = 4
        rho = np.zeros((x*r, x*r), complex)
        for _ in range(7):
            v, z = [gen.normal(size=d)+1j*gen.normal(size=d) for d in (x, r)]
            y = kron(v, z)
            rho += np.outer(y, y.conj())
        rho /= np.trace(rho)
        pt = rho.reshape(x, r, x, r).transpose(0, 3, 2, 1).reshape(x*r, x*r)
        expected = kron(partials(rho, x, r)[0], np.eye(r))-rho
        got = np.zeros_like(rho)
        for j in range(r):
            for k in range(j):
                a = np.zeros((r, r))
                a[j, k], a[k, j] = 1, -1
                g = kron(np.eye(x), a)
                got += g@pt@dag(g)
        check(got, expected)
        assert np.linalg.eigvalsh(expected).min() >= -1e-11
    print("Partial-transpose reduction checked in register dimensions 2, 3, 4 and 5.")


if __name__ == "__main__":
    quantum()
    classical()
    charge()
    reductions()
    print("Synthetic tests only. No physical data.")

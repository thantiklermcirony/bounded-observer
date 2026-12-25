"""R166. Static Lie algebra, speed test and coefficient matrices. Synthetic checks."""
from itertools import combinations, product
import os

# Small matrices. Limit BLAS overhead for this script only.
if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np


I, X, Y, Z = np.array([np.eye(2), [[0, 1], [1, 0]],
                       [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
rng = np.random.default_rng(1661)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=1e-8)


def tau(a):
    return np.trace(a)/len(a)


def comm(a, b):
    return a @ b - b @ a


def L(a):
    unit = np.eye(len(a))
    return np.kron(a, unit) - np.kron(unit, a.T)


def bracket(a, b):
    return -1j*comm(a, b)


def h(a, b):
    # a,b are derivation matrices. This uses only normalized trace products.
    return np.vdot(a, b).real/(2*len(a))


def residual(a):
    q = a @ a
    return (tau(q @ q) - 2*tau(q)**2).real


def closure(inputs):
    basis = []

    def add(a):
        for b in basis:
            a = a-h(b, a)*b
        if h(a, a) > 1e-15:
            basis.append(a/np.sqrt(h(a, a)))

    for a in inputs:
        add(a)
    i = 0
    while i < len(basis):
        for j in range(i):
            add(bracket(basis[i], basis[j]))
        i += 1
    return basis


def ideals(basis):
    n = len(basis)
    ad = np.array([[[h(b, bracket(a, c)) for c in basis] for b in basis]
                   for a in basis])
    if np.linalg.matrix_rank(np.vstack(ad), tol=1e-9) != n:
        raise ValueError("nonzero centre")
    symmetric = []
    for i in range(n):
        for j in range(i+1):
            m = np.zeros((n, n))
            m[i, j] = m[j, i] = 1
            symmetric.append(m)
    cols = np.stack([comm(m, ad).ravel() for m in symmetric], axis=1)
    _, values, vh = np.linalg.svd(cols, full_matrices=False)
    kernel = vh[values < 1e-9]
    # A generic symmetric element of this commutant separates the ideals.
    coeff = rng.normal(size=len(kernel)) @ kernel
    eig, vectors = np.linalg.eigh(sum(x*b for x, b in zip(coeff, symmetric)))
    ret = []
    for ids in np.split(np.arange(n), np.where(np.diff(eig) > 1e-8)[0]+1):
        ret.append([sum(c*b for c, b in zip(vectors[:, i], basis)) for i in ids])
    assert len(ret) == len(kernel)
    return ret


def test_closure():
    u = rng.normal(size=(8, 8)) + 1j*rng.normal(size=(8, 8))
    u = np.linalg.qr(u)[0]
    raw = (np.kron(X, I)+1.8*np.kron(I, X), .7*np.kron(Z, I)-1.4*np.kron(I, Z))
    controls = [L(u @ np.kron(a, I) @ u.conj().T + 3*np.eye(8)) for a in raw]
    parts = ideals(closure(controls))
    assert [len(p) for p in parts] == [3, 3]
    for p in parts:
        tests = p+[a+b for a, b in combinations(p, 2)]
        close([residual(a) for a in tests], 0)
        a, b = p[:2]
        c = bracket(a, b)/2
        close(h(c, c), 1)
        close(bracket(b, c), 2*a)
    close([h(bracket(a, b), bracket(a, b)) for a in parts[0] for b in parts[1]], 0)
    # Irreducible spin one has a three-dimensional algebra but fails the square test.
    jx = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]])/np.sqrt(2)
    jz = np.diag([1, 0, -1])
    spin = ideals(closure([L(jx), L(jz)]))
    assert len(spin) == 1 and len(spin[0]) == 3
    close([residual(a) for a in spin[0]], 1)
    # A diagonal switch adds an independent central letter.
    try:
        ideals(closure([L(np.kron(X, I)), L(np.kron(Z, I)), L(np.kron(I, Z))]))
    except ValueError as exc:
        assert str(exc) == "nonzero centre"
    else:
        raise AssertionError("missed centre")
    # Four gamma matrices have scalar squares, but their Lie closure fails.
    gamma = [np.kron(X, I), np.kron(Y, I), np.kron(Z, X), np.kron(Z, Y)]
    b = closure([L(a) for a in gamma])
    assert len(b) == 10 and len(ideals(b)) == 1
    close([residual(a) for a in b], 0)
    assert max(residual(a+c) for a, c in combinations(b, 2)) > 1
    print("Two Pauli ideals recovered. Spin one, a centre and a ten-dimensional ideal rejected.")


def test_speed():
    count = 0
    for dim in range(2, 13):
        for _ in range(6):
            x = rng.normal(size=dim)
            x -= x.mean()
            v = np.mean(x*x)
            gaps = (x[:, None]-x[None, :]).ravel()
            close(np.mean(gaps**4)-2*np.mean(gaps**2)**2, 2*np.mean((x*x-v)**2))
            for y in (.3, .7, np.pi/2):
                p = abs(np.exp(-1j*x*y/np.sqrt(v)).mean())**2
                gap = p-np.cos(y)**2
                assert gap >= -1e-12
                if dim == 2:
                    close(gap, 0)
                else:
                    assert gap > 1e-10
                count += 1
    # Scalar tangent, including the tail beyond the convex interval.
    z = np.linspace(0., 70., 10001)
    for y in (.1, 1., np.pi/2):
        assert np.all(np.cos(np.sqrt(z)) >= np.cos(y)-np.sin(y)*(z-y*y)/(2*y)-1e-12)
    print(count, "speed comparisons and 66 fourth-moment identities.")


def P(p):
    a = np.ones((1, 1))
    for k in p:
        a = np.kron(a, (I, X, Y, Z)[k])
    return a


def support(p):
    return {j for j, k in enumerate(p) if k}


def isolate(p, letters, derivatives):
    j = min(support(p))
    a = p[j] % 3 + 1
    v = .25j*comm(letters[j, a], derivatives[j, a])
    for k, b in enumerate(p):
        squares = {x: comm(letters[k, x], comm(letters[k, x], v)) for x in (1, 2, 3)}
        pi = sum(squares.values())/8
        v = pi-squares[b]/4 if b else v-pi
    return v


def injection(p, m):
    # Matrix columns for H -> (P/sqrt(d)) tensor H using row-major units.
    units = np.eye(m*m).reshape(-1, m, m)
    a = P(p)
    return np.stack([np.kron(a, e).ravel() for e in units], axis=1)/np.sqrt(len(a))


def block(p, M, slots, drop=None):
    # Multiply the measured map between specified Pauli letters on full support.
    q = tuple(k%3+1 if j != drop else k for j, k in enumerate(p))
    r = tuple(x ^ y for x, y in zip(p, q))
    phase = tau(P(r) @ P(p) @ P(q))
    close(abs(phase), 1)
    return (slots[r].conj().T @ M @ slots[q])/phase


def coefficient_tests(m):
    n = 2
    d = 1 << n
    keys = list(product(range(4), repeat=n))
    B = {}
    for p in keys:
        a = rng.normal(size=(m, m))+1j*rng.normal(size=(m, m))
        B[p] = (a+a.conj().T)/2
    if m == 4:
        # Limit even rank to eight, so its separate bound is only m >= 3.
        B[3, 3] = B[2, 1] + B[1, 2]
    K = sum(np.kron(P(p), b) for p, b in B.items())
    letters, derivatives = {}, {}
    for j, k in product(range(n), (1, 2, 3)):
        a = np.kron(P(tuple(k if i == j else 0 for i in range(n))), np.eye(m))
        letters[j, k] = L(a)
        derivatives[j, k] = L(1j*comm(K, a))
    E = np.eye((d*m)**2)
    for j in range(n):
        E = E @ (np.eye(len(E))-sum(letters[j, k]@letters[j, k] for k in (1, 2, 3))/8)
    slots = {p: injection(p, m) for p in keys}
    close(E, slots[keys[0]] @ slots[keys[0]].conj().T)
    mu, blocks, extra = {}, {}, {}
    total = 0
    for p in keys[1:]:
        M = isolate(p, letters, derivatives)
        close(M, L(np.kron(P(p), B[p])))
        moment = tau(M @ M)/2
        var = d*d*tau(E @ M @ M @ E)/2
        close(moment, tau(B[p] @ B[p]))
        close(moment-var, tau(B[p])**2)
        total += var
        blocks[p] = block(p, M, slots)
        if len(support(p)) % 2:
            mu[p] = tau(blocks[p])/2
            close(mu[p], tau(B[p]))
        else:
            extra[p] = block(p, M, slots, drop=0)
    U = comm(L(K), E)
    close(total, d*d*tau(U.conj().T @ U)/4)
    pairs = 0
    readings = {}
    ranks = []
    for parity in (1, 0):
        group = [p for p in blocks if len(support(p))%2 == parity]
        cov = np.empty((len(group), len(group)))
        for i, p in enumerate(group):
            for j, q in enumerate(group):
                c = tau(blocks[p] @ blocks[q])/2
                if parity:
                    c -= 2*mu[p]*mu[q]
                else:
                    means = (tau(extra[p] @ extra[q])/2-c)/2
                    close(means, tau(B[p])*tau(B[q]))
                close(c, tau(B[p] @ B[q])-tau(B[p])*tau(B[q]))
                readings[p, q] = c.real
                cov[i, j] = c.real
                pairs += 1
        ranks.append(np.linalg.matrix_rank(cov, tol=1e-8))
    assert ranks == [6, 8]
    tag = (1, 1)
    shift = -.75
    # Reconstruct both shifted factors even when the target itself is tagged.
    tagged = K + shift*np.kron(P(tag), np.eye(m))
    new_derivatives = {key: v + 1j*comm(L(tagged-K), letters[key])
                       for key, v in derivatives.items()}
    after = {p: block(p, isolate(p, letters, new_derivatives), slots, drop=0)
             for p in extra}
    odd = list(mu)
    for p in extra:
        delta = after[p] @ after[tag]-extra[p] @ extra[tag]
        def anchored(z):
            if p == tag:
                return (tau(z @ delta)-4*shift**2*tau(z))/(4*shift)
            return tau(z @ delta)/(2*shift)
        mu[p] = anchored(np.eye(m*m))/2
        close(mu[p], tau(B[p]))
        for q in odd:
            mixed = anchored(blocks[q])/2-2*mu[p]*mu[q]
            close(mixed, tau(B[p] @ B[q])-tau(B[p])*tau(B[q]))
            readings[p, q] = readings[q, p] = mixed.real
    rank = np.linalg.matrix_rank([[readings[p, q] for p in mu] for q in mu], tol=1e-8)
    assert rank == min(14, m*m-1)
    print("m =", m, "with 15 isolated string terms. Variances sum to leakage curvature.")
    print(pairs, "same-parity covariances. Ranks", ranks[0], "and", ranks[1])
    print("One pair tag recovers nine even means and 54 mixed covariances. Combined rank", rank)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    test_closure()
    test_speed()
    coefficient_tests(3)
    coefficient_tests(4)
    print("PASS. Matrix tolerance 1e-8. Constructed examples only.")

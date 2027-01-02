"""Parity contrasts for one port under a real skew Majorana drift.

Run with Python 3.11 and NumPy, assertions enabled. Integer Taylor checks use
the full spin Hamiltonians, independently of the real-row determinant method.
"""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial, prod

import numpy as np


def near(a, b, tol=2e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def kron(*factors):
    out = np.ones((1, 1))
    for a in factors:
        out = np.kron(out, a)
    return out


def drift(n, r, g=0):
    """Unit links on paths of lengths s and r. Optionally join the port ends."""
    s = 2*n-r
    K = np.zeros((2*n, 2*n), dtype=int)
    for path in ([0, *range(2, s+1)], [1, *range(s+1, 2*n)]):
        for a, b in zip(path, path[1:]):
            K[a, b] = 1
    K[1, 0] = g
    return K-K.T


def spins(K):
    n = len(K)//2
    I = np.eye(2, dtype=complex)
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.diag([1., -1.])
    gamma = [kron(*([Z]*j + [a] + [I]*(n-1-j)))
             for j in range(n) for a in (X, Y)]
    H = sum(.5j*K[a, b]*(gamma[a] @ gamma[b])
            for a in range(2*n) for b in range(a+1, 2*n))
    parity = kron(*([Z]*n))
    return H, parity, (gamma[0], gamma[1], -1j*gamma[0] @ gamma[1])


def unitary(H, t):
    w, V = np.linalg.eigh(H)
    return (V*np.exp(-1j*w*t)) @ V.conj().T


def rows(K, t):
    result = unitary(1j*K, t)[:2]
    near(result.imag, 0.)
    return result.real


def heisenberg(H, P, t):
    U = unitary(H, t)
    return U.conj().T @ P @ U


def pulses(K, times, rng):
    """Actual repeated joint unitaries vs fresh channel differences, alpha=1."""
    H, parity, _ = spins(K)
    N, m = len(H), 3
    lab = np.ones((m, m))/m
    joint = np.kron(parity, lab)
    last = 0.
    for t in times:
        a, b = rng.normal(size=(2, 2*m, 2*m))
        G = np.linalg.qr(a + 1j*b)[0]
        raw = G @ np.kron(np.diag([1., -1.]), lab) @ G.conj().T
        lab = np.trace(raw.reshape(2, m, 2, m), axis1=0, axis2=2)
        gate = np.einsum("acik,bj->abcijk", G.reshape(2, m, 2, m),
                         np.eye(N//2)).reshape(N*m, N*m)
        U = gate @ np.kron(unitary(H, t-last), np.eye(m))
        joint = U @ joint @ U.conj().T
        last = t
    output = np.trace(joint.reshape(N, m, N, m), axis1=0, axis2=2)
    volume = np.linalg.det(np.vstack([rows(K, t) for t in times]))
    near(output, volume*lab)
    return volume


def pulse_checks():
    rng = np.random.default_rng(5862)
    signs = set()
    tests = 0
    for n in range(2, 6):
        for g in (-1, 0, 1):
            K = drift(n, 1, g)
            for j in range(6):
                times = np.sort(rng.uniform(0, 4*n, n))
                if j == 0:
                    times[1] = times[0]
                volume = pulses(K, times, rng)
                if g == 0 or j == 0:
                    near(volume, 0.)
                if abs(volume) > 1e-5:
                    signs.add(int(np.sign(volume)))
                tests += 1
            for j in range(3):
                raw = rng.normal(size=K.shape)
                pulses(raw-raw.T, np.sort(rng.uniform(0, 3, n)), rng)
                tests += 1
    assert signs == {-1, 1}
    print(tests, "signed channel identities with a three-level memory, both signs and zeros")


def contrast_kernel(K, times, ops, lags):
    """Full spin products for the two branch choices, including the last merge."""
    H, parity, P = spins(K)
    n = len(K)//2
    B = np.eye(len(H), dtype=complex)
    W = []
    for t, op in zip(times, ops, strict=True):
        B = heisenberg(H, P[op], t) @ B
        W.extend(rows(K, t) if op == 2 else [rows(K, t)[op]])
    c = np.trace(parity @ B)
    count_z = ops.count(2)
    # Reversing blocks swaps just the singleton pairs with odd sign.
    sign = (-1)**comb(len(ops)-count_z, 2)
    predicted = (2j)**n*(-1j)**count_z*sign*np.linalg.det(np.array(W))
    near(c, predicted)
    assert abs(c) > 1e-5
    end = times[-1]
    kernels = []
    for lag in lags:
        data = np.zeros((2, 2), dtype=complex)
        for a, b in np.ndindex(2, 2):
            p = heisenberg(H, P[a], end)
            q = heisenberg(H, P[b], end+lag)
            first = np.trace(parity @ q @ p @ B)
            second = np.trace(parity @ p @ q @ B)
            data[a, b] = (first+second)/(2*c)
        near(data, rows(K, 0) @ rows(K, lag).T)
        kernels.append(data.real)
    return kernels


def inverse_checks():
    n = 3
    for g in (0, 1, -1):
        K = drift(n, 1, g)
        ops = [2]+[0]*4 if g == 0 else [2]*3
        times = 1.35*np.arange(len(ops))
        step = .93
        # Samples of the port Gram kernel determine a representative of exp(hK).
        C = contrast_kernel(K, times, ops, step*np.arange(7))
        def gram(i, j):
            return C[j-i] if j >= i else C[i-j].T
        G = np.block([[gram(i, j) for j in range(6)] for i in range(6)])
        M = np.block([[gram(i, j+1) for j in range(6)] for i in range(6)])
        w, U = np.linalg.eigh(G)
        assert w[-6] > 1e-6
        near(w[:-6], 0.)
        R = U[:, -6:]*np.sqrt(w[-6:])
        B = np.linalg.pinv(R)
        shift = (B @ M @ B.T).T
        near(shift @ shift.T, np.eye(6), 1e-8)
        true_rows = np.vstack([rows(K, j*step) for j in range(6)])
        gauge = B @ true_rows
        near(gauge @ gauge.T, np.eye(6), 1e-8)
        near(shift, gauge @ unitary(1j*K, step) @ gauge.T, 1e-8)
        print("g", g, "basis visits", len(ops), "kernel visits", len(ops)+1,
              "recovered shift up to orthogonal coordinates")
    # Different endpoint weights, identical two-visit contrasts at all times.
    A = np.array([[0., 1.], [-1., 0.]])
    tests = []
    for p in (.25, .75):
        O = np.kron(np.array([[np.sqrt(p), np.sqrt(1-p)],
                              [-np.sqrt(1-p), np.sqrt(p)]]), np.eye(2))
        K = O @ np.kron(np.diag([1., 2.]), A) @ O.T
        t = np.pi/2
        near(np.linalg.det(np.vstack([rows(K, 0), rows(K, t)])), 3/8)
        xy = contrast_kernel(K, [0, t], [2, 2], [t])[0]
        tests.append(xy[0, 0])
    near(tests, [-.75, -.25])
    print("common two-visit volume 3/8, recovered X overlaps -3/4 and -1/4")


def exact_det(rows):
    """Fractional elimination without floating point."""
    a = [list(map(F, row)) for row in rows]
    result = F(1)
    for j in range(len(a)):
        b = next((i for i in range(j, len(a)) if a[i][j]), None)
        if b is None:
            return F(0)
        if b != j:
            a[b], a[j] = a[j], a[b]
            result *= -1
        result *= a[j][j]
        for i in range(j+1, len(a)):
            f = a[i][j]/a[j][j]
            a[i] = [x-f*y for x, y in zip(a[i], a[j])]
    return result


def parity_sign(order):
    return (-1)**sum(y < x for i, x in enumerate(order) for y in order[i+1:])


def vandermonde_integral(r, s):
    """Integral of the two Vandermondes over successive unit intervals."""
    def moment(j, k):
        return F((j+1)**(k+1)-j**(k+1), k+1)
    area = F(0)
    for perm in permutations(range(r)):
        a = perm+(0,)*(s-r)
        area += parity_sign(perm)*exact_det(
            [[moment(i, j+a[i]) for j in range(s)] for i in range(s)])
    assert area > 0
    return area


def exact_leading(n, r, K):
    """Coefficient of z^Q in Tr(Pi U0^* U1), Walsh averaged, cell length z."""
    s = 2*n-r
    path = []
    for j in reversed(range(s)):
        path.append(j)
        if j < r:
            path.append(s+j)
    basis = [np.linalg.matrix_power(K.astype(object), j)[a]
             for a, m in ((0, s), (1, r)) for j in range(m)]
    scale = F(2**n*parity_sign(path), prod(factorial(j) for m in (s, r)
                                         for j in range(m)))
    # (-i)^s from insertions, (-i)^r from Z and i^n from the parity trace.
    return ((-n) % 4, scale*exact_det(basis)*vandermonde_integral(r, s))


def realify(A):
    b = np.block([[A.real, -A.imag], [A.imag, A.real]])
    assert np.array_equal(b, np.rint(b))
    return b.astype(int).astype(object)


def powers(A, degree):
    result = [np.eye(len(A), dtype=object)]
    for _ in range(degree):
        result.append(result[-1] @ A)
    return result


def multiply(a, b):
    # Entry k stores the kth derivative at zero. All entries are Python ints.
    return [sum(comb(k, j)*(a[j] @ b[k-j]) for j in range(k+1))
            for k in range(len(b))]


def series(n, r, g):
    """Compare all lower derivatives and the first nonzero one with full spins."""
    K = 2*drift(n, r, g)
    H, parity, P = spins(K)
    N, s = len(H), 2*n-r
    Q = comb(r, 2)+comb(s+1, 2)
    # Signed average factors into differences of the two arms at each cell.
    # We defer dividing by 2**s. H has integer Gaussian entries for this K.
    cells = {}
    for op in [0, 2]:
        plus = powers(realify(-1j*(H+P[op])), Q)
        minus = powers(realify(-1j*(H-P[op])), Q)
        cells[op] = [a-b for a, b in zip(plus, minus)]
    result = powers(realify(1j*s*H), Q)
    for j in reversed(range(s)):
        result = multiply(result, cells[2 if j < r else 0])
    pi = np.diag(parity).real.astype(int).astype(object)
    def trace_pair(a):
        return tuple(sum(pi*np.diag(a[k:k+N, :N])) for k in (0, N))
    assert all(trace_pair(a) == (0, 0) for a in result[:-1])
    phase, value = exact_leading(n, r, K)
    predicted = tuple(v*value for v in ((1, 0), (0, 1), (-1, 0), (0, -1))[phase])
    measured = tuple(F(x, 2**s*factorial(Q)) for x in trace_pair(result[-1]))
    assert predicted == measured and value != 0
    print(f"n {n} r {r} s {s} g {g} first power {Q} coefficient",
          f"({measured[0]}, {measured[1]})")


def pair_jet_checks():
    for n in range(2, 7):
        for g in (-2, 1, 3):
            K = drift(n, 1, g).astype(object)
            basis = [np.linalg.matrix_power(K, j)[1] for j in range(2*n)]
            assert exact_det(basis) == -g**(2*n-1)
            jets = []
            for x in range(n):
                jets.append([F(0)]+[F(x**(k-1), g*factorial(k-1))
                                     for k in range(1, 2*n)])
                jets.append([F(x**k, factorial(k)) for k in range(2*n)])
            coeff = exact_det(jets)*exact_det(basis)
            target = F((-1)**(n+1)*g**(n-1)*prod(factorial(i)**4
                       for i in range(n)), prod(factorial(i) for i in range(2*n)))
            assert coeff == target and coeff
    print("15 exact confluent determinant coefficients for 2 through 6 modes")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    pulse_checks()
    inverse_checks()
    pair_jet_checks()
    print("Exact signed averages, cell length z, coefficient as (real, imaginary)")
    for n, r, g in [(2, 1, 0), (2, 1, 1), (2, 2, 0),
                    (3, 1, 0), (3, 1, -1), (3, 2, 0), (3, 3, 0)]:
        series(n, r, g)


if __name__ == "__main__":
    main()

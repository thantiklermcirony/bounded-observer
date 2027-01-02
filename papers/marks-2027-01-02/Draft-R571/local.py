"""R571. Independent, small checks of the five-door orientation ambiguity.
Run with Python 3 and NumPy. Integer residues certify inequalities. Float
calculations check the construction and give scales, not exact equalities.
"""
from itertools import permutations

import numpy as np


ROWS = np.array([[-2, 2, 0, 1], [-2, -1, 2, 0], [2, 0, -1, -2],
                 [-1, 2, -2, 0], [3, 0, 0, 0]], dtype=np.int64)
SIGNS = np.array([1, -1, 1, 1, 1], dtype=np.int64)
SIMPLEX = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1],
                    [1, -1, -1, 1], [-4, 0, 0, 0]], dtype=np.int64)


def quat(row, imag):
    a, x, y, z = row
    return np.array([[a + imag*z, y + imag*x], [-y + imag*x, a - imag*z]])


def inv_mod(a, p):
    n = len(a)
    work = np.hstack([a % p, np.eye(n, dtype=np.int64)])
    for k in range(n):
        pivots = np.flatnonzero(work[k:, k])
        if not len(pivots):
            raise ArithmeticError("Singular *after* reduction")
        pivot = k + pivots[0]
        work[[k, pivot]] = work[[pivot, k]]
        work[k] = (work[k] * pow(int(work[k, k]), -1, p)) % p
        u = work[:, k].copy()
        u[k] = 0
        work = (work - u[:, None] * work[k]) % p
    assert np.array_equal(a @ work[:, n:] % p, np.eye(n))
    return work[:, n:]


def construct(v_pairs, gx_pairs, h, p=None):
    """Pairs are evaluated (matrix, adjoint). No modular 'conjugation'."""
    dtype = np.int64 if p else complex
    red = (lambda a: a % p) if p else (lambda a: a)
    eye = lambda m: np.eye(m, dtype=dtype)
    inv = (lambda a: inv_mod(a, p)) if p else np.linalg.inv
    N = len(v_pairs[0][0])
    null = np.zeros((N, N), dtype=dtype)
    X = [np.block([[null, v], [-vd, null]]) for v, vd in v_pairs]
    Y = [np.block([[null, v], [vd, null]]) for v, vd in v_pairs]
    a = red(h * eye(2*N) - sum(Y))
    r = inv(a)
    B, R = np.kron(eye(2), a), np.kron(eye(2), r)
    C = red(sum(np.kron(g, x) for (g, _), x in zip(gx_pairs, X)))
    Cd = red(-sum(np.kron(gd, x) for (_, gd), x in zip(gx_pairs, X)))

    def transfer(c, cd):
        f = red(R @ c)
        return red(np.block([[R, -f], [-cd @ R, B + cd @ f]]))

    return transfer(C, Cd), transfer(-Cd, -C), r, X


def marks(t, p=None):
    """For a Hermitian transfer Z = T E_- implies Z^dagger = E_-^dagger T."""
    n = len(t)//2
    z, zd = t[:, n:], t[n:, :]
    if p:
        M = z @ inv_mod(zd @ z % p, p) % p @ zd % p
    else:
        M = z @ np.linalg.inv(zd @ z) @ zd
    site_a = np.diag(M).reshape(4, 2, n//4)[:, 0].sum()
    return np.array([np.trace(t @ t), site_a])


def certificate(q, p, imag, root, b_num):
    # All denominators at the source are 3, 4 or powers thereof.
    assert q in (2, 3) and (imag**2+1) % p == (root**2-5) % p == 0
    assert p < 20000
    third, quarter = pow(3, -1, p), pow(4, -1, p)
    signs = np.array([1, -1, -1, -1])
    v_pairs = []
    for j, row in enumerate(ROWS):
        u, uc = (np.eye(q, dtype=np.int64) for _ in range(2))
        u[:2, :2] = quat(row, imag) * third % p
        uc[:2, :2] = quat(row, -imag) * third % p
        if q == 3:
            u[2, 2] = uc[2, 2] = SIGNS[j]
        v, vd = np.kron(u, uc) % p, np.kron(uc.T, u.T) % p
        assert np.array_equal(v @ vd % p, np.eye(q*q))
        v_pairs.append((v, vd))
    g = SIMPLEX * [1, root, root, root] * quarter % p
    gx_pairs = [(quat(t, imag) % p, quat(t * signs, imag) % p) for t in g]
    t, tp, _, _ = construct(v_pairs, gx_pairs, (5+b_num*quarter) % p, p)
    n = 4*q*q
    swap = np.r_[n:2*n, :n]
    assert np.array_equal(t @ tp[swap][:, swap] % p, np.eye(2*n))
    assert (np.trace(t)-np.trace(tp)) % p == 0
    a, b = marks(t, p), marks(tp, p)
    assert (a[1] + b[1]) % p == n % p
    return (a - b) % p


# Work on the adjoint (traceless) q=2 block, colors X,Y,Z in that order.
def rotation(row):
    a, x, y, z = row
    v = row[1:]
    cross = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return ((a*a - v@v)*np.eye(3, dtype=np.int64)
            + 2*np.outer(v, v) - 2*a*cross)


def split_primes():
    # For primes p = 21 mod 40, p = 5 mod 8 and 5 is a square.
    for p in range(1000021, 2000000, 40):
        if any(p % d == 0 for d in range(3, int(p**0.5)+1, 2)):
            continue
        imag = pow(2, (p-1)//4, p)
        root = pow(5, (p+3)//8, p)
        if root*root % p != 5:
            root = root*imag % p
        assert (imag*imag+1) % p == 0 and (root*root-5) % p == 0
        yield p, imag, root


def batch_solve(A, B, p):
    # Integer row elimination modulo p. Discard primes requiring any swaps.
    M = np.concatenate((A, B), axis=2) % p
    det = np.ones(len(A), dtype=np.int64)
    for i in range(A.shape[1]):
        pivot = M[:, i, i]
        if not np.all(pivot):
            raise ArithmeticError
        det = det * pivot % p
        reciprocals = np.array([pow(int(x), -1, p) for x in pivot])
        M[:, i, :] = (M[:, i, :] * reciprocals[:, None]) % p
        mult = M[:, :, i].copy()
        mult[:, i] = 0
        M = (M - mult[:, :, None] * M[:, None, i, :]) % p
    return det, M[:, :, A.shape[1]:]


def interpolate(values, p):
    # Convert values at 0,...,d into ordinary coefficients via Newton differences.
    poly = np.zeros(len(values), dtype=np.int64)
    falling = np.zeros_like(poly)
    falling[0] = 1
    for j in range(len(values)):
        poly = (poly + values[0]*falling) % p
        falling = ((np.roll(falling, 1) - j*falling) % p
                   * pow(j+1, -1, p)) % p
        values = np.diff(values) % p
    return poly


def numerator_residues(p, imag, root, crosscheck=False, rows=ROWS):
    # H = 36 B with spin omitted, J = 36 C. t = 4b.
    eye = lambda d: np.eye(d, dtype=np.int64)
    tr = lambda M: np.trace(M, axis1=1, axis2=2) % p
    m = 49
    zero = np.zeros((3, 3), dtype=np.int64)
    v = [rotation(row) for row in rows]
    X = [np.block([[zero, w], [-w.T, zero]]) for w in v]
    Y = [np.block([[zero, w], [w.T, zero]]) for w in v]
    H = (180 + 9*np.arange(m))[:, None, None]*eye(6) - 4*sum(Y)
    g = SIMPLEX * [1, root, root, root] % p
    J = sum(np.kron(quat(z, imag) % p, w) for z, w in zip(g, X)) % p
    Jd = -sum(np.kron(quat(z*[1, -1, -1, -1], imag) % p, w)
              for z, w in zip(g, X)) % p
    detH, invH = batch_solve(H, np.broadcast_to(eye(6), H.shape), p)
    A = np.kron(eye(2), detH[:, None, None]*invH % p)
    D, E = A @ (J @ Jd % p) % p, A @ (Jd @ J % p) % p
    f = (tr(D @ D) - tr(E @ E)) * pow(root, -1, p) % p
    # K is a 36-square saddle matrix. Its perturbation is F^dagger W F.
    B = np.kron(eye(2), H)
    C = np.broadcast_to(J, B.shape)
    Cd = np.broadcast_to(Jd, B.shape)
    I = np.broadcast_to(36*eye(12), B.shape)
    O = np.zeros_like(B)
    F = np.block([[I, O], [-Cd, B]])
    Fd = np.block([[I, -C], [O, B]])
    U, Ud = np.block([B, C]), np.block([[B], [Cd]])
    K = np.block([[Fd @ F % p, Ud], [U, O]])
    W = np.tile(np.repeat([1, -1], 3), 4)
    perturb = np.zeros_like(K)
    perturb[:, :24, :24] = (Fd * W) @ F % p
    detK, derivative = batch_solve(K, perturb, p)
    g = ((detK * tr(derivative) % p) * pow(root, -1, p)) % p
    if crosscheck and rows is ROWS:
        for t in [2, 3]:
            d = certificate(2, p, imag, root, t)
            assert f[t]*root % p == 36**2 * detH[t]**2 * d[0] % p
            assert g[t]*root % p == detK[t]*d[1] % p
    a = interpolate(f, p)
    assert not np.any(a[11:])
    return a[:11], interpolate(g, p)


def reconstruct():
    # Coefficients of f and g have absolute value below 2^800.
    coeffs = [0]*60
    modulus = 1
    count = 0
    for p, imag, root in split_primes():
        try:
            a, b = numerator_residues(p, imag, root)
        except ArithmeticError:
            continue
        inv = pow(modulus, -1, p)
        coeffs = [c + ((int(x) - c)*inv % p)*modulus
                  for c, x in zip(coeffs, np.r_[a, b])]
        modulus *= p
        count += 1
        if modulus > 2**801:
            break
    assert modulus > 2**801
    coeffs = [c if 2*c < modulus else c-modulus for c in coeffs]
    assert max(map(abs, coeffs)) < 2**800
    print(f"CRT primes {count}, modulus bits {modulus.bit_length()}")
    return coeffs[:11], coeffs[11:]


def floating_layer(U, b, g=None):
    if g is None:
        g = SIMPLEX * np.sqrt([1, 5, 5, 5])/4
    G = [quat(row, 1j) for row in g]
    V = [np.kron(u, u.conj()) for u in U]
    pair = lambda xs: [(x, x.conj().T) for x in xs]
    t, tp, r, X = construct(pair(V), pair(G), 5+b)
    assert np.allclose(t, t.conj().T)
    assert np.allclose(tp, tp.conj().T)
    assert np.linalg.eigvalsh(t).min() > 0
    assert np.linalg.eigvalsh(tp).min() > 0
    return t, tp, r, X


def check_witness():
    g = SIMPLEX * np.sqrt([1, 5, 5, 5])/4
    assert np.allclose(g @ g.T, (5*np.eye(5)-1)/4)
    assert np.isclose(np.linalg.det(g[:4]), -5*np.sqrt(5)/16)
    assert np.all(np.sum(ROWS**2, axis=1) == 9)
    assert not np.any(np.array([-4, -6, -2, 7, 5]) @ (ROWS * SIGNS[:, None]))
    # Check that the 3D real block above is the traceless part of U tensor U-bar.
    pauli = np.array([quat(row, 1j)/1j for row in np.eye(4)[1:]]).reshape(3, 4).T
    base = [quat(row, 1j)/3 for row in ROWS]
    for row, u in zip(ROWS, base):
        assert np.allclose(np.kron(u, u.conj()) @ pauli, pauli @ rotation(row)/9)
    for b_num, target in [(2, [9, 24]), (3, [9, 8])]:
        for q in [2, 3]:
            d = certificate(q, 29, 12, 11, b_num)
            assert np.array_equal(d, target)
            print(f"b={b_num}/4  q={q}  (Delta2, Delta_A) mod 29 = {tuple(map(int, d))}")
        for q in [2, 3, 4]:
            U = []
            for u, s in zip(base, SIGNS):
                ext = np.eye(q, dtype=complex)*s
                ext[:2, :2] = u
                U.append(ext)
            t, tp, r, X = floating_layer(U, b_num/4)
            diff = marks(t) - marks(tp)
            if q == 2:
                expected = diff
                # Independent alternating expression with our orientation.
                alt = sum(np.linalg.det(g[list(ijkl)]) *
                          np.trace(r @ X[i] @ X[j] @ r @ X[k] @ X[l])
                          for ijkl in permutations(range(5), 4)
                          for i, j, k, l in [ijkl])
                assert np.isclose(diff[0], 4*alt)
            assert np.allclose(diff, expected)
            print(f"b={b_num}/4  q={q}  float {diff[0].real:+.10f}  {diff[1].real:+.10f}")


def ordered_check():
    rng = np.random.default_rng(571)
    largest = 0.
    for q in [2, 3]:
        n = 4*q*q
        swap = np.r_[n:2*n, :n]
        M = Mp = np.eye(2*n)
        e = np.eye(q*q).reshape(q, q, q*q).transpose(1, 0, 2).reshape(q*q, q*q)
        J = np.kron(np.eye(2), np.kron([[0, 1], [-1, 0]], np.kron(np.eye(2), e)))
        assert np.allclose(J @ J, -np.eye(2*n))
        for L in range(1, 5):
            U = [np.linalg.qr(rng.normal(size=(q, q)) +
                              1j*rng.normal(size=(q, q)))[0] for _ in range(5)]
            t, tp, _, _ = floating_layer(U, rng.uniform(.5, .75))
            assert np.allclose(J @ t.conj(), t @ J)
            assert np.allclose(t @ tp[swap][:, swap], np.eye(2*n))
            assert np.isclose(np.trace(t), np.trace(tp))
            M, Mp = t @ M, tp @ Mp
            # Common det B factors omitted.
            values = [(np.linalg.det(M[n:, n:]), np.linalg.det(Mp[n:, n:])),
                      (np.linalg.det(np.eye(2*n)+M), np.linalg.det(np.eye(2*n)+Mp))]
            z = 0.7
            values.append((z**(2*n)*np.linalg.det(np.eye(2*n)+M/z),
                           np.linalg.det(np.eye(2*n)+z*Mp)))
            for a, b in values:
                assert a.real > 0 and b.real > 0
                largest = max(largest, abs(a-b)/abs(a), abs(a.imag)/abs(a))
    assert largest < 1e-8
    print("Ordered tuples q=2,3 and L=1,...,4: open, ring, reciprocal fugacity PASS")


def interval_check():
    numerator_residues(661, 555, 115, crosscheck=True)
    print("Direct paired residues agree with reduced numerators at b=2/4,3/4 mod 661")
    a, b = reconstruct()
    assert a[0] > 0 and min(a) >= 0
    assert b[0] < 0 and max(b) <= 0
    for name, values in [("Delta2 numerator", a), ("Delta_A numerator", b)]:
        print(f"{name}: degree {max(i for i, x in enumerate(values) if x)}, "
              f"positive {sum(x > 0 for x in values)}, "
              f"negative {sum(x < 0 for x in values)}, constant sign "
              f"{'+' if values[0] > 0 else '-'}")
    print("Exact witness signs for every b > 0: Delta2 > 0, Delta_A < 0")


if __name__ == "__main__":
    check_witness()
    ordered_check()
    interval_check()

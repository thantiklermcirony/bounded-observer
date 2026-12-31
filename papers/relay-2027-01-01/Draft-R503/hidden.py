"""Real matrix tests of local reconstruction and a shared complex structure.

Run with Python 3 and NumPy. Each observable belongs to a specified real
transpose-closed algebra. A physical density here is a positive symmetric
matrix of ordinary real trace one. Readings are Tr(rho O). All examples are
synthetic. Matrix ranks below count real vector-space dimensions.
"""
import numpy as np

TOL = 1e-10


def check(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=0, equal_nan=False)


def rows(matrices):
    a = np.asarray(matrices)
    return a.reshape(len(a), -1)


def basis(matrices):
    """Orthonormal rows spanning the supplied matrices in the trace metric."""
    _, singular, right = np.linalg.svd(rows(matrices), full_matrices=False)
    return right[singular > TOL]


def contained(items, span):
    r = rows(items)
    check(r, (r @ span.T) @ span)


def symmetric_part(matrices):
    # Symmetrization maps a transpose-closed real space onto its symmetric part.
    return [(a + a.T) / 2 for a in matrices]


def products(left, right):
    return [np.kron(a, b) for a in left for b in right]


def realify(a):
    return np.block([[a.real, -a.imag], [a.imag, a.real]])


def density(rho, algebra):
    check(rho.T, rho)
    check(np.trace(rho), 1)
    contained([rho], basis(algebra))
    if np.linalg.eigvalsh(rho).min() < -TOL:
        raise ValueError("Density is not positive.")


def readings(rho, observables):
    return np.einsum("ij,nji->n", rho, observables)


def factor(complex_factor):
    I = np.eye(2)
    X = np.array([[0., 1.], [1., 0.]])
    Z = np.diag([1., -1.])
    J = None
    if complex_factor:
        J = realify(1j*I)
        I, X, Z = map(realify, [I, X, Z])
    U = Z @ X
    symmetric = [I, X, Z]
    skew = [U]
    if J is not None:
        # J itself follows from the third symmetric sign and the first two.
        symmetric += [J @ U]
        skew += [J, J @ X, J @ Z]
        check(-(J @ U) @ Z @ X, J)
        check(J @ J, -I)
    for a in symmetric:
        check(a.T, a)
        check(a @ a, I)
    for j, a in enumerate(symmetric[1:], start=1):
        for b in symmetric[j+1:]:
            check(a @ b + b @ a, 0)
    for a in skew:
        check(a.T, -a)
    check(U @ U, -I)
    check(U, (Z @ X - X @ Z) / 2)
    full = symmetric + skew
    if J is not None:
        for a in full:
            check(a @ J, J @ a)
    span = basis(full)
    check(len(span), len(full))
    contained([a @ b for a in full for b in full], span)
    check(len(basis(symmetric_part(full))), len(symmetric))
    return I, U, J, symmetric, full


def report(name, joint, local, expected):
    full = basis(joint)
    sym = basis(symmetric_part(joint))
    loc = basis(local)
    contained(local, sym)
    dims = (len(full), len(sym), len(loc))
    check(dims, expected)
    if len(loc) == len(sym):
        contained(symmetric_part(joint), loc)
    print(f"{name:24s} {len(joint[0]):4d} {len(full):7d} {len(sym):10d} {len(loc):10d}")


def pair(complex_factors):
    i, u, j, signs, full = factor(complex_factors)
    I = np.kron(i, i)
    U, V = np.kron(u, i), np.kron(i, u)
    W = U @ V
    check(U @ V, V @ U)
    check(W, W.T)
    check(W @ W, I)
    check(np.trace(W), 0)
    joint, local = products(full, full), products(signs, signs)
    d = len(I)
    if complex_factors:
        report("Independent complex", joint, local, (64, 32, 16))
    else:
        report("Real", joint, local, (16, 10, 9))
    # A skew matrix is trace-orthogonal to every symmetric one on its side.
    check(readings(W, local), 0)
    for a in (-1, 1):
        rho = (I + a*W)/d
        density(rho, joint)
        check(readings(rho, local), readings(I/d, local))
        check(np.trace(rho @ W), a)
    if not complex_factors:
        return

    JA, JB = np.kron(j, i), np.kron(i, j)
    K = JA @ JB
    check(K @ K, I)
    check(K, K.T)
    check(np.trace(K), 0)
    check(readings(K, local), 0)
    for a in joint:
        check(K @ a, a @ K)
    L = (JA @ U) @ (JB @ V)
    contained([L], basis(local))
    check(L, K @ W)
    check(np.trace(L), 0)

    # Compress to a central eigenspace. In K=-1 the two complex structures
    # agree. In K=+1 they differ by a sign.
    eig, vectors = np.linalg.eigh(K)
    sectors = {}
    for b in (-1, 1):
        Q = vectors[:, np.isclose(eig, b)]
        sectors[b] = Q
        check(Q @ Q.T, (I+b*K)/2)

        def restrict(a):
            return Q.T @ a @ Q

        js = list(map(restrict, joint))
        ls = list(map(restrict, local))
        label = "Shared J, K=-1" if b == -1 else "Opposite J, K=+1"
        report(label, js, ls, (32, 16, 16))
        check(restrict(JA), -b*restrict(JB))
        check(restrict(W), restrict(JA @ U) @ restrict(-JA @ V))
        check(restrict(W), b*restrict(L))
        left, right = restrict(JA @ U), b*restrict(JB @ V)
        check(left @ right, restrict(W))
        contained([left, right, left @ right], basis(ls))
        for sign in (-1, 1):
            rho = (I+sign*W)/d
            block = restrict(rho)
            check(np.trace(block), .5)
            density(2*block, js)
            check(np.trace(2*block @ restrict(L)), b*sign)

    print("Each unrestricted pair has identical local tables with <UV>=-1 and +1.")
    print("After filtering on K=b, the local sign product L obeys <UV>=b<L>.")
    print("Known imbalance c=<K>. Local table fixed to that of I/d.")
    print("      c      min <UV>     max <UV>    separation")
    # At fixed c, the two sector masses are p_b=(1+b*c)/2.
    # Equal <L>=<K W> forces equal changes in the two unnormalized W means.
    # Each change is at most 2 p_b. Hence separation <= 4 min_b p_b.
    # The bound is attained with rho=(I+c K +/- (1-|c|)W)/d. The two
    # commuting signs K and W ensure positivity. Both are orthogonal to
    # every local product. Their product L is itself a local product.
    for c in (-1., -.75, -.3, 0., .3, .75, 1.):
        values = []
        for sign in (-1, 1):
            h = sign*(1-abs(c))
            rho = (I+c*K+h*W)/d
            density(rho, joint)
            check(np.trace(rho @ K), c)
            check(readings(rho, local), readings(I/d, local))
            for b, Q in sectors.items():
                block = Q.T @ rho @ Q
                check(np.trace(block), (1+b*c)/2)
                check(np.trace(block @ (Q.T @ L @ Q)), b*h/2)
            values.append(np.trace(rho @ W))
            check(values[-1], h)
        gap = values[1]-values[0]
        check(gap, 2*(1-abs(c)))
        clean = [0. if abs(v)<TOL else v for v in (*values, gap)]
        print(f"{c:7.2f} {clean[0]:13.2f} {clean[1]:12.2f} {clean[2]:13.2f}")


if __name__ == "__main__":
    print("Real dimensions           d   joint  symmetric      local")
    pair(False)
    pair(True)
    print("All synthetic checks passed. Absolute tolerance 1e-10.")

"""R471 synthetic positive-rail checks. Python 3.11, NumPy 2.3.3.

The measured side uses only returns at zero, quarter and half turns.
Every ternary perturbation is included with its exact dyadic probability.
"""
from itertools import combinations, product
import numpy as np


def adj(a):
    return a.conj().swapaxes(-2, -1)


def hs2(a):
    """Normalized Hilbert-Schmidt norm squared, preserving batch indices."""
    return np.sum(abs(a)**2, axis=(-2, -1)) / a.shape[-1]


def tau(a):
    return np.trace(a, axis1=-2, axis2=-1).real / a.shape[-1]


def anti(a, b):
    return a @ b + b @ a


def close(a, b):
    np.testing.assert_allclose(a, b, atol=3e-12, rtol=3e-12)


def random_rails(rng, n, d):
    # Split one complex isometry into parked, forward and backward blocks.
    shape = ((2*n+1)*d, d)
    V = np.linalg.qr(rng.normal(size=shape) + 1j*rng.normal(size=shape))[0]
    blocks = V.reshape(2*n+1, d, d)
    return adj(blocks) @ blocks


I2 = np.eye(2, dtype=complex)
X = np.array([[0., 1.], [1., 0.]], complex)
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.]).astype(complex)


def sector(n, labels, d):
    """One exact Clifford sector, including the parked and one-axis limits."""
    m = len(labels)
    rails = np.zeros((2*n+1, d, d), complex)
    eye = np.eye(d)
    if m == 0:
        rails[0] = eye
        return rails
    if m == 1:
        generators = [np.ones((1, 1))]
    elif m <= 3:
        generators = [X, Y, Z][:m]
    else:
        generators = [np.kron(X, I2), np.kron(Y, I2),
                      np.kron(Z, X), np.kron(Z, Y)]
    c = 1/(2*m-1)
    rails[0] = (m-1)*c*eye
    for j, gen in zip(labels, generators, strict=True):
        assert d % len(gen) == 0
        gamma = np.kron(gen, np.eye(d//len(gen)))
        rails[1+j] = c*(eye+gamma)/2
        rails[1+n+j] = c*(eye-gamma)/2
    return rails


def mixed_rails():
    sectors = [sector(3, (), 1), sector(3, (2,), 1),
               sector(3, (0, 1), 2), sector(3, (0, 1, 2), 2)]
    out = np.zeros((7, 6, 6), complex)
    start = 0
    for block in sectors:
        stop = start + block.shape[-1]
        out[:, start:stop, start:stop] = block
        start = stop
    return out


def measured_noise(M, P, Q):
    n = len(P)
    v = np.array(list(product((-1, 0, 1), repeat=n)))
    prob = np.prod(np.where(v == 0, .5, .25), axis=1)
    close(prob.sum(), 1.)

    def returns(phases):
        A = (-M + np.einsum("sj,jab->sab", phases, P)
             + np.einsum("sj,jab->sab", phases.conj(), Q))
        return adj(A) @ A

    def quarter(steps):
        z = np.where(steps == 0, 1., 1j*steps)
        return (returns(z) + returns(z.conj()))/2

    def half(steps):
        return returns(1-2*steps**2)

    # The even response on each such line has frequencies 0, 1 and 2.
    F0 = returns(np.ones((1, n)))[0]
    H0 = quarter(v) - F0 - (half(v) - F0)/4
    axes = np.eye(n)
    Hpi = quarter(axes) - F0 - 3*(half(axes) - F0)/4
    K = (2*H0 + Hpi.sum(axis=0))/(n+2)
    close(K, adj(K))
    return float(prob @ tau(K @ K)), len(v)


def verify(rails):
    n, d = (len(rails)-1)//2, rails.shape[-1]
    I = np.eye(d)
    close(rails, adj(rails))
    close(rails.sum(axis=0), I)
    assert np.linalg.eigvalsh(rails).min() >= -2e-12
    M, P, Q = rails[0], rails[1:n+1], rails[n+1:]
    W, B = P+Q, P-Q
    C = W.sum(axis=0) - M
    c = 1/(2*n-1)

    noise, count = measured_noise(M, P, Q)
    H = B @ B - anti(C, W)/2
    T = np.array([anti(B[i], B[j]) for i, j in combinations(range(n), 2)])
    predicted = (hs2(4*anti(P, Q).sum(axis=0))
                 + hs2(H).sum() + hs2(T).sum())
    close((n+2)**2*noise, predicted)

    half = C-2*W
    E = (n-1)*tau(C @ C) + tau(half @ half).sum() - c
    square = (n-1)*hs2(C-c*I) + hs2(half+c*I).sum()
    close(E, square)
    assert E >= -3e-12 and noise >= -3e-12
    deviation = hs2(W-c*I).sum()
    close(square, (2*n-3)*hs2(C-c*I) + 4*deviation)
    assert 4*deviation <= E + 3e-12

    R = np.sqrt(hs2(B @ B-c*c*I).sum())
    bound = ((n+2)*np.sqrt(max(noise, 0.))
             + (np.sqrt(n/(n-1))+c/2)*np.sqrt(max(E, 0.)))
    assert R <= bound + 3e-12
    return noise, E, R, bound, count


def run():
    rng = np.random.default_rng(471)
    results = []
    cases = dict(random=0, exact=0, perturbed=0)
    for n, d in product((2, 3, 4), (2, 3, 4, 6, 8)):
        for _ in range(12):
            results.append(verify(random_rails(rng, n, d)))
            cases["random"] += 1
        if d % (2**(n//2)) != 0:
            continue
        ideal = sector(n, tuple(range(n)), d)
        row = verify(ideal)
        close(row[:3], np.zeros(3))
        results.append(row)
        cases["exact"] += 1
        other = random_rails(rng, n, d)
        for strength in (.001, .05, .3):
            row = verify((1-strength)*ideal + strength*other)
            assert min(row[:3]) > 0
            results.append(row)
            cases["perturbed"] += 1

    print("full ternary enumeration, n=2,3,4 and d=2,3,4,6,8")
    print("complex random {random}, full Clifford {exact}, perturbed {perturbed}".format(**cases))
    print("control                           Z             E             R         bound")
    mixed = verify(mixed_rails())
    close(mixed[0], 0.)
    assert mixed[1] > 0
    # E vanishes here, while one control loses directional resolution.
    split = sector(3, (0, 1, 2), 2)
    split[1] = split[4] = (split[1]+split[4])/2
    # All single-axis tests pass, but one mixed anticommutator is nonzero.
    repeated = sector(3, (0, 1, 2), 2)
    repeated[[2, 5]] = repeated[[1, 4]]
    for name, row in (("mixed m=0,1,2,3", mixed),
                      ("one direction split", verify(split)),
                      ("one axis duplicated", verify(repeated))):
        if name != "mixed m=0,1,2,3":
            close(row[1], 0.)
            assert row[0] > 0
        results.append(row)
        print(f"{name:23s}" + "".join(f"{abs(x):14.9f}" for x in row[:4]))
    print("tables", len(results), "ternary settings", sum(r[-1] for r in results))
    print("both normalized identities and both inequalities passed")


if __name__ == "__main__":
    run()

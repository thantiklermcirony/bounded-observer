"""R308. Exact QR and fixed-point gate replay linking Crowd to its model.

The short pass links the three integer grids checked by crowd.py to the
corresponding exact QR circuits. With --full, repeat all purity checks.
"""
import argparse
import hashlib
from fractions import Fraction
from math import isqrt
from crowd import np, prepare, purity_max

G = 1 << 27
T = 1 << 32
S = 1 << 24


def dyadic(x):
    m, n = float(x).as_integer_ratio()
    assert (1 << 96) % n == 0
    return m*((1 << 96)//n)


def rounded(x, squared_length):
    a = (x*G)**2
    y = isqrt(a//squared_length)
    y += (2*y+1)**2*squared_length <= 4*a
    return -y if x < 0 else y


def integer_gate(H):
    # Gaussian-integer Gram-Schmidt. Never project using a rounded column.
    cols = []
    parts = []
    for h in H.T:
        a, b = [dyadic(z) for z in h.real], [dyadic(z) for z in h.imag]
        for c, d, n in cols:
            re = sum(x*y+u*v for x, u, y, v in zip(a, b, c, d))
            im = sum(u*y-x*v for x, u, y, v in zip(a, b, c, d))
            a = [n*x-re*y+im*v for x, y, v in zip(a, c, d)]
            b = [n*u-re*v-im*y for u, y, v in zip(b, c, d)]
        n = sum(x*x+y*y for x, y in zip(a, b))
        assert n > 0
        cols.append((a, b, n))
        parts.append([[rounded(x, n) for x in z] for z in (a, b)])
    pair = np.array(parts, dtype=np.int64).transpose(1, 2, 0).copy()
    assert np.abs(pair).max() <= G
    return pair


def apply(X, Y, sites, gate):
    a, b = gate
    x = np.moveaxis(X, sites, (0, 1)).reshape(4, -1)
    y = np.moveaxis(Y, sites, (0, 1)).reshape(4, -1)
    assert max(np.abs(x).max(), np.abs(y).max()) <= T
    u, v = (a@x-b@y+G//2)//G, (a@y+b@x+G//2)//G
    return (np.moveaxis(u.reshape(X.shape), (0, 1), sites),
            np.moveaxis(v.reshape(Y.shape), (0, 1), sites))


def simulate(seed):
    rng = np.random.Generator(np.random.PCG64(seed))
    fingerprint = hashlib.sha256()
    X = np.zeros((2,)*16, dtype=np.int64)
    Y = np.zeros_like(X)
    for i in range(2):
        for j in range(2):
            X[(0,)*12+(i, j, i, j)] = T//2
    active = list(range(12))
    done = []
    count = 0

    def mix(k):
        nonlocal X, Y, count
        if len(active) < 2:
            return
        for _ in range(k*len(active)):
            site = tuple(rng.choice(active, 2, replace=False))
            H = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
            fingerprint.update(bytes(map(int, site)))
            fingerprint.update(H.astype("<c16").tobytes())
            X, Y = apply(X, Y, site, integer_gate(H))
            count += 1

    mix(8)
    for t in range(14):
        if t in (2, 4):
            active.append(11+t//2)
            mix(6)
        done.append(active.pop(int(rng.integers(len(active)))))
        mix(4)
    assert not active and count == 558
    fingerprint.update(bytes(done))
    print("Gate and order SHA256", fingerprint.hexdigest())
    return X.transpose([14, 15]+done), Y.transpose([14, 15]+done)


def compare(seed, full):
    R, I = simulate(seed)
    psi, count = prepare(seed)
    assert count == 558
    # Exactly the dyadic vector seen by crowd.purity_max before normalization.
    x = np.rint(psi.real*S).astype(np.int64)
    y = np.rint(psi.imag*S).astype(np.int64)
    assert np.abs(R).max() <= T and np.abs(I).max() <= T
    assert max(np.abs(x).max(), np.abs(y).max()) < 1 << 22
    dr, di = R-(T//S)*x, I-(T//S)*y
    assert max(np.abs(dr).max(), np.abs(di).max()) < 1 << 20
    delta = int((dr*dr+di*di).sum())
    assert delta*10**10 < (2*T)**2
    if full:
        assert purity_max(psi) < Fraction("5.115")
    print("Seed", seed, "558 gates, grid discrepancy below 0.000020.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also repeat Crowd's 10296 purity checks")
    opts = parser.parse_args()
    assert Fraction(283, 100*G) < Fraction(22, 10**9)
    assert Fraction(182, T) < Fraction(43, 10**9)
    gate = Fraction(22, 10**9)
    one = gate + Fraction(43, 10**9)
    err = one*558/(1-558*gate)
    assert err < Fraction(".000037")
    distance = 2*(err+Fraction(".000020"))
    assert 1-1/Fraction("5.115")+distance < Fraction(".80462")
    for seed in (1, 2, 3):
        compare(seed, opts.full)
    if opts.full:
        print("All 10296 grid purity checks repeated.")
    print("Together with Crowd grid purities, exact QR seven-light gap below 0.80462.")


if __name__ == "__main__":
    main()

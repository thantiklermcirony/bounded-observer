"""Three one-way noisy links. Deterministic checks, using ordinary traces."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def close(x, y):
    assert np.max(np.abs(x - y)) < 1e-9


def adj(x):
    return x.conj().T


def pairing(x, y):
    return np.einsum("ij,ji->", x, y)


def motion(v, x):
    return v @ x @ adj(v)


def survivor_bound(d):
    power = F(1, d)
    h = F(1, 2) - power**2
    h += power * (1 - power + (1 + 2 * power) / (d*d-1))
    return F(2, 3) * (1 - h)


def exact_tests():
    assert survivor_bound(2) == F(1, 9)
    for d in range(2, 4097):
        assert survivor_bound(d) >= F(1, 9)
        assert F(d**6, (d*d-1)**3) * (1 + F(1, d))**3 == F(d, d-1)**3
        assert F(d, d-1)**3 <= 8
    for a, b, c, e in product(range(9), repeat=4):
        assert min(a+b, c+e, a+c, b+e) == min(a, e) + min(b, c)
    print("Survival and likelihood constants D=2..4096 passed")
    print("Two-by-two overlap bound, 6561 integer matrices passed")


def tags():
    # Hidden flags, partial flags, and perfect flags for three independent links.
    p = [F(1, 2), F(2, 3), F(3, 4)]
    for k in range(4):
        rows = {}
        for bits in product(range(2), repeat=3):
            weight = F(1)
            for b, x in zip(bits, p):
                weight *= x if b else 1 - x
            key = bits[:k]
            normalizer, score = rows.get(key, (0, 0))
            rows[key] = normalizer + weight, score + weight * all(bits)
        power = sum(y*y/w for w, y in rows.values())
        predicted = F(1)
        for j, x in enumerate(p):
            predicted *= x ** (1 if j < k else 2)
        assert power == predicted
        mean = F(3, 10)
        expectation = second = 0
        for w, y in rows.values():
            link = y / w
            for sign in [-1, 1]:
                prob = w * (1 + sign*link*mean) / 2
                estimator = sign * link / power
                expectation += prob*estimator
                second += prob*estimator**2
        assert expectation == mean and second == 1 / power
        print("Survival tags", k, "power", power, "relative budget", 1 / power)


def matrix_test(d):
    rng = np.random.default_rng(4831 + d)
    n = d**3
    ell = n - d
    m = ell // 3
    eye = np.eye(n)
    sw = [eye.reshape((d,)*6).swapaxes(i, j).reshape(n, n)
          for i, j in [(0, 1), (0, 2), (1, 2)]]
    cycle = sw[0] @ sw[1]
    h = (cycle + cycle.T) / 2
    l = (cycle - cycle.T) / (2j)
    h0 = h - sum(sw)/d + 2*eye/(d*d)
    p = 2*(eye-h)/3
    close(np.trace(p), 2*m)
    close(pairing(l, l), ell/2)
    close(h @ p, -p/2)
    x = p @ sw[0]
    z = p @ (sw[1]-sw[2]) / np.sqrt(3)

    def basis(angle):
        a = np.cos(angle)*x + np.sin(angle)*z
        close(a @ a, p)
        return [(p+a)/2, (p-a)/2]

    def unitary():
        return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]

    def evaluate(vs, a, b):
        v = np.kron(np.kron(vs[0], vs[1]), vs[2])
        w = [adj(vs[i]) @ vs[(i+1) % 3] for i in range(3)]
        k = np.trace(w[0] @ w[2] @ w[1]).real
        t = np.prod([np.trace(u) for u in w]).real
        response = pairing(l, motion(v, l)).real / (ell/2)
        close(response, (t-k)/ell)
        pair = [(abs(np.trace(adj(vs[i]) @ vs[j]))**2-1)/(d*d-1)
                for i, j in [(0, 1), (0, 2), (1, 2)]]
        hk = 0 if d == 2 else pairing(h0, motion(v, h0)).real / pairing(h0, h0)
        first = [motion(v, q) for q in a]
        mat = np.array([[pairing(r, s).real/m for s in b] for r in first])
        for q, row in zip(a, mat):
            u = [pairing(q, g)/m for g in sw]
            close(sum(u), 0)
            h_hat = 1/d**2 + hk*(-0.5+2/d**2)
            h_hat += sum(c*(y-1/d) for c, y in zip(pair, u))/d
            close(row.sum(), 2*(1-h_hat)/3)
        assert min(mat.sum(0).min(), mat.sum(1).min()) >= 1/9-1e-10
        for s, t in [(1, 1), (1e-3, 5), (200, 1e-3)]:
            a1 = np.array([s, 1/s])
            b1 = np.array([t, 1/t])
            baseline = m * a1 @ mat @ b1
            # Both positive-matrix bounds saturate at determinant one.
            skew = 4/3 * abs(pairing(l, motion(v, l)))
            assert baseline >= 2*m/9 - 1e-9
            assert skew <= 9 * abs(response) * baseline + 1e-8
        return mat, response

    for _ in range(5):
        evaluate([unitary() for _ in range(3)], basis(rng.normal()), basis(rng.normal()))
    unit = unitary()
    _, value = evaluate([unit]*3, basis(0.3), basis(1.1))
    close(value, 1.0)
    if d == 2:
        mat, value = evaluate([np.eye(2)]*2+[np.diag([1., -1.])], basis(0), basis(0))
        close(mat[0].sum(), 1/9)
        close(value, -1/3)
        _, zero = evaluate([np.eye(2)]*2+[np.diag([1, np.exp(2j*np.pi/3)])],
                           basis(1.35), basis(0.5))
        close(zero, 0.)
        print("Qubits reached survival 1/9, response -1/3 and separately response 0")
    print("D", d, "direct cyclic trace, overlaps, survival and skew bounds passed")


if __name__ == "__main__":
    exact_tests()
    tags()
    for dimension in range(2, 7):
        matrix_test(dimension)

"""Finite three-dimensional Ward tests for Band3.md. Python 3.10+, standard library."""
from fractions import Fraction as F
from itertools import product


def determinant(matrix):
    """Fraction-free elimination, row pivoting and exact division checks."""
    rows = [r[:] for r in matrix]
    size = len(rows)
    sign = previous = 1
    for k in range(size - 1):
        pivot = next((i for i in range(k, size) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            rows[pivot], rows[k] = rows[k], rows[pivot]
            sign = -sign
        p = rows[k][k]
        for i in range(k + 1, size):
            q = rows[i][k]
            for j in range(k + 1, size):
                v, rem = divmod(p * rows[i][j] - q * rows[k][j], previous)
                assert rem == 0
                rows[i][j] = v
            rows[i][k] = 0
        previous = p
    return sign * rows[-1][-1]


def first_band():
    """Return determinant of realification of projected Hessian multiplication."""
    modes = list(product(range(-1, 2), repeat=3))
    size = 3 * len(modes)
    mat = [[0] * (2 * size) for _ in range(2 * size)]
    zero = (0, 0, 0)
    for i, m in enumerate(modes):
        for j, k in enumerate(modes):
            q = tuple(a - b for a, b in zip(m, k))
            if q == zero or max(map(abs, q)) > 1:
                continue
            s = 1 if q > zero else -1
            pos = tuple(s * x for x in q)
            re = int(pos not in {(1, -1, -1), (1, 0, -1)})
            im = s
            for a, b in product(range(3), repeat=2):
                r, c = 3 * i + a, 3 * j + b
                w = -q[a] * q[b]
                mat[r][c] = mat[r + size][c + size] = re * w
                mat[r][c + size], mat[r + size][c] = -im * w, im * w
    return determinant(mat)


def path_det(n, t):
    return determinant([[{1: 1, 2: t}.get(abs(i - j), 0)
                         for j in range(2 * n + 1)] for i in range(2 * n + 1)])


def leakage(n, t):
    """Even u with a_1=1 and (h u)_k=0 through n. Choose a_0 to set a_{n+2}=0."""
    def seq(a0, a1):
        a = [F(a0), F(a1), -F(a1, t)]
        for k in range(1, n + 1):
            a.append(-a[abs(k - 2)] - (a[k - 1] + a[k + 1]) / t)
        return a

    p, q = seq(1, 0), seq(0, 1)
    assert p[-1] != 0
    a = seq(-q[-1] / p[-1], 1)
    assert a[-1] == 0 and a[-2] != 0
    return {(x, y, 0): (y * a[abs(x)] * a[abs(y)], -x * a[abs(x)] * a[abs(y)], 0)
            for x, y in product(range(-n - 1, n + 2), repeat=2)}, a[-2]


def equal_band(n):
    return {(sx * n, sy * n, 0): (-F(sx, 4), F(sy, 4), 0)
            for sx, sy in product((-1, 1), repeat=2)}


def three_axes(c):
    """Sum the xy, yz and zx fields with a distinct weight for each plane."""
    result = {}
    for k, v in c.items():
        for shift in range(3):
            ix = k[shift:] + k[:shift]
            value = v[shift:] + v[:shift]
            old = result.get(ix, (0, 0, 0))
            result[ix] = tuple(a + (shift + 1) * b for a, b in zip(old, value))
    return result


def curvature(c, m, g):
    # B(x) = i sum_k c[k] exp(i k.x). K(e_m,e_g) is then real.
    v = c.get(tuple(-a - b for a, b in zip(m, g)), (0, 0, 0))
    return sum((a - b) * z for a, b, z in zip(m, g, v))


def real_pair(c, freq, sine):
    return sum(curvature(c, (sx * freq, 0, 0), (0, sy * freq, 0))
               * F(-sx * sy if sine else 1, 4)
               for sx, sy in product((-1, 1), repeat=2))


def first_charge_signal(c, amplitudes):
    """Direct Fourier test of all four identities. T_axis has coefficients at +/- l."""
    for k, v in c.items():
        assert sum(a * b for a, b in zip(k, v)) == 0
    # Each spatial charge K(e_m, d_a T) / i receives terms with m = -k-g.
    residuals = {}
    for a, (l, weight), sign in product(range(3), amplitudes.items(), (-1, 1)):
        g = tuple(l * sign if i == a else 0 for i in range(3))
        for k in c:
            m = tuple(-x - y for x, y in zip(k, g))
            key = a, m
            residuals[key] = residuals.get(key, 0) + g[a] * weight * curvature(c, m, g)
    return min(max(map(abs, m)) for (_, m), v in residuals.items() if v)


def reference_splits(n):
    """Test the coefficient vector of every proposed Fourier difference."""
    refs = set()
    count = 0
    for k in product(range(-2*n, 2*n+1), repeat=3):
        m = tuple(n if j >= 0 else -n for j in k)
        g = tuple(x - y for x, y in zip(k, m))
        assert max(map(abs, g)) <= n
        refs.add(m)
        for i, x in enumerate(k):
            if abs(x) == 2*n:
                continue
            delta = tuple((1 if x >= 0 else -1) if a == i else 0 for a in range(3))
            mm = tuple(j - d for j, d in zip(m, delta))
            gg = tuple(j + d for j, d in zip(g, delta))
            assert max(map(abs, mm + gg)) <= n
            assert tuple(gg[a]-mm[a]-g[a]+m[a] for a in range(3)) == tuple(2*d for d in delta)
            refs.add(mm)
            count += 1
    assert len(refs) <= 32 and {tuple(-x for x in m) for m in refs} == refs
    return count


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep assertions enabled")
    d = first_band()
    assert d > 0
    print("N=1 mixed real clock, determinant of 162 x 162 realification =", d)
    print("Equal cutoff witness, K = K(cos Nx,cos Ny).")
    print("N | first signal | first pair cutoff | K | visible dimensions | nullity bound")
    for n in range(1, 9):
        c = three_axes(equal_band(n))
        first = first_charge_signal(c, {n: F(1, 2)})
        value = real_pair(c, n, False)
        assert first == 2 * n and value == F(n, 2)
        b = n // 2 + 1
        assert curvature(c, (b, n - b, 0), (n - b, b, 0)) == F(2 * b - n, 2)
        for k, v in c.items():
            assert all(not z or abs(j) == n for z, j in zip(v, k))
        visible = 3 * (4 * n - 1) * (4 * n + 1) ** 2
        assert reference_splits(n) == visible
        print(n, first, b, value, visible, visible - 4 * (2 * n + 1) ** 3 + 10, sep=" | ")
    print("All visible components recovered with at most 32 references for N=1..8.")
    print("Two-frequency clock, t=2N+1. Leakage uses a_1=1, cutoff N+1.")
    print("N | det A(t) | a_(N+1) | first nonzero charge row | K(sin x,sin y)")
    for n in range(2, 9):
        t = 2 * n + 1
        det = path_det(n, t)
        assert det != 0 and det % t == 0 and (det // t) % t == (-1)**(n+1) * 2 * n % t
        c, extra = leakage(n, t)
        c = three_axes(c)
        first = first_charge_signal(c, {1: -1, 2: -F(t, 4)})
        value = real_pair(c, 1, True)
        assert first > n and value == 2
        print(n, det, extra, first, value, sep=" | ")
    print("All calculations used exact integers and fractions.")


if __name__ == "__main__":
    main()

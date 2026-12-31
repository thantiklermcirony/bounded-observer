"""Exact arithmetic checks for Ladder.md. Run with python -B ladder.py."""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def corr(a, ell):
    return dot(a, a[ell:])


def certificate(m):
    k = m // 2
    c = [F(comb(2*i, i), 4**i) for i in range(m+1)]
    h = [c[min(i, m-i)] for i in range(m+1)]
    z = dot(h, h)
    for d in range(m):
        assert dot(c, c[d::-1]) == 1
        value = corr(h, m-d)
        assert value >= 1
        assert (value == 1) == (d <= k)

    w = [F(0)] * (k+1)
    for i in range(k, -1, -1):
        target = (1 if 2*i == m else 2) * c[i]
        w[i] = target - sum(w[d] * c[d-i] for d in range(i+1, k+1))
        assert w[i] > 0
    assert sum(w) == z

    # Form every active edge of the symmetric dual matrix.
    edges = [(i, i+m-d, weight/2) for d, weight in enumerate(w)
             for i in range(d+1)]
    ah = [F(0)] * (m+1)
    for i, j, a in edges:
        ah[i] += a * h[j]
        ah[j] += a * h[i]
    assert ah == h
    assert all(0 <= i < j <= m and a > 0 for i, j, a in edges)
    assert {j for i, j, a in edges if i == 0} == set(range(m-k, m+1))
    assert {i for i, j, a in edges if j == m} == set(range(k+1))
    x = [F((17*i + 11) % 23 - 11, 13) for i in range(m+1)]
    diff = dot(x, x) - sum(w[d] * corr(x, m-d) for d in range(k+1))
    squares = sum(a*h[i]*h[j]*(x[i]/h[i] - x[j]/h[j])**2
                  for i, j, a in edges)
    assert diff == squares >= 0
    assert 1/z >= F(1, m+1)  # uniform amplitudes
    return h, z


def check_paths():
    # For fixed ell, twice the matrix of the correlation is a path forest.
    # Test its characteristic polynomial by two exact recurrences. At m+2
    # points this identifies a polynomial of degree at most m+1.
    total = 0
    for m in range(1, 25):
        for ell in range(1, m+1):
            paths = [list(range(i, m+1, ell)) for i in range(ell)]
            assert sorted(i for path in paths for i in path) == list(range(m+1))
            assert max(map(len, paths)) == m//ell + 1
            assert {(i, j) for p in paths for i, j in zip(p, p[1:])} == {
                (i, i+ell) for i in range(m+1-ell)}
            for x in range(m+2):
                # Continuant of x I minus the unweighted path adjacency.
                det = [1, x]
                for _ in range(m):
                    det.append(x*det[-1] - det[-2])
                for n in set(map(len, paths)):
                    # Closed form of U_n(x/2).
                    assert det[n] == sum((-1)**j * comb(n-j, j) * x**(n-2*j)
                                         for j in range(n//2+1))
            total += 1
    print(total, "single-gap path decompositions and determinant polynomials checked.")


def visible_rows(a, b, g, independent):
    """All visible off-diagonals after universal pinching, by brute force.

    Each block has an unnormalized amplitude list and a balanced record.
    Labels are record A, count A, record B, count B. Global pinching fixes
    total record count and total reference count. Independent preparation
    also fixes the individual bare energy of the first block.
    """
    norm = 4 * dot(a, a) * dot(b, b)
    groups = {}
    for i, s, j, t in product(range(2), range(len(a)), range(2), range(len(b))):
        sector = (i+j, s+t, g*i+s if independent else None)
        groups.setdefault(sector, []).append((i, s, j, t))
    rows = {}
    for labels in groups.values():
        for u, v in product(labels, repeat=2):
            if u == v:
                continue
            amp = a[u[1]] * b[u[3]] * a[v[1]] * b[v[3]] / norm
            if amp:
                rows[u, v] = amp
    return rows


def signal(rows, m, ell):
    # Effect (I + W_ell)/2 above the diagonal baseline. One orientation
    # suffices because the transpose contributes the same real amplitude.
    return sum(rows.get(((0, s+ell, 1, t), (1, s, 0, t+ell)), 0)
               for s in range(m+1-ell) for t in range(m+1-ell))


def check_visibility():
    cases = 0
    for m in range(1, 9):
        h, z = certificate(m)
        flat = [F(1)] * (m+1)
        skew = [F(i+1, i+2) for i in range(m+1)]
        ends = [F(1)] + [F(0)] * (m-1) + [F(1)]
        if m > 1:
            assert corr(ends, 1) == 0 and corr(ends, m)/dot(ends, ends) == F(1, 2)
        for a, b in ((h, h), (flat, skew), (ends, ends), (h, skew)):
            expected = [corr(a, ell)*corr(b, ell)/(4*dot(a, a)*dot(b, b))
                        for ell in range(1, m+1)]
            assert min(expected) <= 1/(4*z*z)
            shared = visible_rows(a, b, 1, False)
            assert [signal(shared, m, ell) for ell in range(1, m+1)] == expected
            for g in range(1, m+2):
                rows = visible_rows(a, b, g, True)
                # Subtracting the diagonal baseline leaves a matching.
                assert len(rows) == len({u for u, v in rows})
                assert all(rows[v, u] == val for (u, v), val in rows.items())
                best = expected[g-1] if g <= m else F(0)
                assert sum(rows.values()) == 2*best
                for ell in range(1, m+1):
                    assert signal(rows, m, ell) == (best if ell == g else 0)
                    cases += 1
            if m >= 2 and a is h and b is h:
                assert signal(shared, m, 2) > 0  # false response for true gap 1
    print(cases, "exchange effects checked against independently grouped density entries.")
    print("Shared phases also activate wrong candidates. Two endpoints miss gap 1 at width > 1.")


def check_two_ladders():
    # Enumerate all one-block entries. The second block supplies the
    # conjugate Fourier coefficient, so the two-block value is its square.
    tests = 0
    for m in range(1, 9):
        h, z = certificate(m)
        length = 2*m+1
        candidates = [(p, q) for p in range(1, m+1) for q in range(1, m+2-p)
                      if gcd(p, q) == 1]
        indices = list(product(range(m+1), repeat=2))
        amplitude = {(x, y): h[x]*h[y]/z for x, y in indices}
        f = {j: corr(h, j)/z for j in range(1, m+1)}
        # Exact Cauchy lower bound for the square-root mixture.
        lower = {j: (f[j] + 1 - F(j, m+1))/2 for j in f}
        for p, q in candidates:
            assert (lower[p]*lower[q])**2 >= 1/(64*z*z)
            modes = {}
            for x, y in indices:
                for u, v in indices:
                    if p*x + q*y != p*u + q*v:
                        continue
                    key = (x-u) % length, (y-v) % length
                    modes[key] = modes.get(key, 0) + amplitude[x, y]*amplitude[u, v]
            for a, b in candidates:
                plus = modes.get((b, -a % length), F(0))
                minus = modes.get((-b % length, a), F(0))
                assert plus == minus
                assert plus*minus == ((f[p]*f[q])**2 if (p, q) == (a, b) else 0)
                tests += 1
    print(tests, "two-ladder Fourier scores and the mixture lower bounds checked.")


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check_paths()
    check_visibility()
    check_two_ladders()
    print("M   optimal correlation   optimal probability difference   uniform difference")
    for m in range(1, 101):
        h, z = certificate(m)
        if m == 2:
            assert h == [1, F(1, 2), 1] and z == F(9, 4)
            assert 1/(4*z*z) == F(4, 81)
        if m in (1, 2, 3, 4, 10, 23, 100):
            print(f"{m:3d}   {float(1/z):.10f}          {float(1/(4*z*z)):.10f}"
                  f"                       {float(F(1, 4*(m+1)**2)):.10f}")
    print("Exact primal and dual certificates checked for all widths 1 through 100.")
    print("Only the displayed decimal columns use floating point.")


if __name__ == "__main__":
    main()

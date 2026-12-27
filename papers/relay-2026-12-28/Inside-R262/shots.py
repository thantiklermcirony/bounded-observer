"""Integer first-arrival Grams and a prospective detector audit. No data."""

from fractions import Fraction as F
from math import hypot, isqrt, sqrt


def gram(rows, B):
    # State rows [a,b sqrt(B)] for right and [c sqrt(B),d] for left.
    # Store the off-diagonal Gram coefficient without its sqrt(B).
    u = v = w = 0
    for a, b, c, d in rows:
        u += a*a + B*c*c
        v += a*b + c*d
        w += B*b*b + d*d
    return u, v, w


def walk(A, D, L, T):
    """Return total and strictly post-direct-path Grams over D**(2*T)."""
    B = D*D - A*A
    state = {0: [1, 0, 0, 1]}
    archive = [0, 0, 0]
    late = [0, 0, 0]
    times = []
    for t in range(1, T+1):
        shifted = {}
        for x, (a, b, c, d) in state.items():
            shifted.setdefault(x+1, [0]*4)[:2] = A*a + B*c, A*b + d
            shifted.setdefault(x-1, [0]*4)[2:] = a - A*c, B*b - A*d
        state = {}
        hits = []
        cut = L + (t+1)//2
        for x, row in shifted.items():
            if not any(row):
                continue
            if x >= cut:
                assert x == cut and row[2:] == [0, 0]
                assert t >= 2*L and (t-2*L) % 4 == 0
                hits.append(row)
            else:
                state[x] = row
        if hits:
            times.append(t)
        h = gram(hits, B)
        if t == 2*L:
            assert h == tuple(A**(4*L-2)*k for k in (A*A, A, B))
        rest = gram(state.values(), B)
        for j in range(3):
            archive[j] = D*D*archive[j] + h[j]
            late[j] = D*D*late[j] + (h[j] if t > 2*L else 0)
            assert archive[j] + rest[j] == (0 if j == 1 else D**(2*t))
    return archive, late, times


def entries(g, B, scale):
    u, v, w = g
    return u/scale, sqrt(B)*(v/scale), w/scale


def plus_interval(g, B, scale):
    u, v, w = g
    k = 10**16
    lo = isqrt(B*k*k)
    ends = [F((u+w)*k + 2*v*r, 2*k*scale) for r in (lo, lo+1)]
    return min(ends), max(ends)


def check_complex(A, D, L, T, matrices):
    # Independent path updates for a normalized complex launch.
    c = A / D
    s = sqrt(1-c*c)
    r0, l0 = 2/3, (1+2j)/3
    y = {(0, 0): r0, (0, 1): l0}
    total = late = 0.
    for t in range(1, T+1):
        z = {}
        for (x, j), val in y.items():
            for key, amp in [((x+1, 0), (c, s)[j]), ((x-1, 1), (s, -c)[j])]:
                z[key] = z.get(key, 0j) + amp*val
        y = {}
        for key, val in z.items():
            if key[0] < L+(t+1)//2:
                y[key] = val
            else:
                total += abs(val)**2
                if t > 2*L:
                    late += abs(val)**2
    for actual, (a, b, d) in zip((total, late), matrices):
        pred = a*abs(r0)**2 + 2*b*(r0.conjugate()*l0).real + d*abs(l0)**2
        assert abs(actual-pred) < 2e-14


def below(n, p, k):
    """Exact Pr[Bin(n,p) < k] by the integer recurrence for successive masses."""
    a, d = p.numerator, p.denominator
    b = d-a
    mass = b**n
    total = 0
    for i in range(k):
        total += mass
        mass, rem = divmod(mass*(n-i)*a, (i+1)*b)
        assert not rem
    return F(total, d**n)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    T = 24
    limits = [(0, 22), (22, 100), (160, 400)]
    envelope = [(0, 22), (73, 121), (447, 655)]
    print("No observations. Homogeneous coins, two polarizations, 24 ticks.")
    print("L  c      all RR       all RL       all LL       min          max          late plus")
    for L in (1, 2, 3, 4):
        for i, (A, D) in enumerate([(2, 5), (1, 2), (3, 5)]):
            B, scale = D*D - A*A, D**(2*T)
            full, late, times = walk(A, D, L, T)
            g = entries(full, B, scale)
            check_complex(A, D, L, T, (g, entries(late, B, scale)))
            u, v, w = g
            gap = hypot(u-w, 2*v)
            low, high = (u+w-gap)/2, (u+w+gap)/2
            assert 0 <= low <= high <= 1
            p, q = plus_interval(late, B, scale)
            print(L, f"{A/D:.1f}", *(f"{x:.9f}" for x in (*g, low, high, float(p))))
            if L == 2:
                assert times == [4, 8, 12, 16, 20, 24]
                lo, hi = (F(x, 10000) for x in envelope[i])
                assert lo <= F(7, 10)*(p-F(1, 4000))
                assert hi >= q + F(1, 4000) + F(1, 1000)
    print("Conservation and complex launches matched. Depth 2 gates certified.")
    print("Signal trials 5000. Click bounds, accepted counts, worst tail sum.")
    errors = []
    for (a, b), (start, stop) in zip(envelope, limits):
        lo, hi = F(a, 10000), F(b, 10000)
        error = below(5000, lo, start) + 1 - below(5000, hi, stop)
        print(f"[{float(lo):.4f}, {float(hi):.4f}]   {start}..{stop-1}   {float(error):.9g}")
        errors.append(error)
    blank = below(10000, F(1, 1000), 2)
    reference = 1 - below(200, F(7, 10), 165)
    combined = max(errors) + blank + 5*reference
    print(f"Blank false pass <= {float(blank):.9g}")
    print(f"Single reference false pass <= {float(reference):.9g}")
    print(f"Conservative combined error bound {float(combined):.9g}")
    assert max(errors) < F(4, 1000) and combined < F(5, 1000)


if __name__ == "__main__":
    main()

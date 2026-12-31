"""R526. Exact synthetic checks of a proposed trial design. No data or network."""
from fractions import Fraction as F
from itertools import product

HALF = F(1, 2)
Q = F(1, 4)
BITS = (0, 1)
MARKS = [(x, y, a, b) for x, y, a, b in product(BITS, repeat=4)
         if a ^ b != x * y]


def profile(q, z, xcoef):
    """Bell vector, Alice Z,X, Bob (z Z +/- xcoef X)/5. Exact table."""
    assert z*z + xcoef*xcoef == 25
    game = {}
    for x, y in product(BITS, repeat=2):
        corr = F(z if x == 0 else (-1)**y * xcoef, 5)
        table = {(a, b): q*(1 + (-1)**(a+b) * corr)/4
                 for a, b in product(BITS, repeat=2)}
        assert sum(table.values()) == q
        for side, value in product(BITS, repeat=2):
            assert sum(p for k, p in table.items() if k[side] == value) == q/2
        for (a, b), p in table.items():
            if a ^ b != x*y:
                game[x, y, a, b] = p
    return game


def fixed_radius(c, q):
    """Construct a mixture at the lower bound for arbitrary fixed loss-pair rates."""
    assert min(c.values()) >= 0 and sum(c.values()) <= q
    strategies = {}
    counts = []
    for a0, a1, b0, b1 in product(BITS, repeat=4):
        lost = [m for m in MARKS if ((a0, a1)[m[0]], (b0, b1)[m[1]]) == m[2:]]
        counts.append(len(lost))
        if len(lost) == 1:
            strategies[lost[0]] = (a0, a1, b0, b1)
    assert sorted(counts) == [1]*8 + [3]*8 and set(strategies) == set(MARKS)
    d = (q - sum(c.values()))/8
    mix = {strategies[i]: (c[i]+d)/q for i in MARKS}
    assert min(mix.values()) >= 0 and sum(mix.values()) == 1
    g = {}
    for x, y, a, b in MARKS:
        g[x, y, a, b] = q*sum(w for s, w in mix.items() if s[x] == a and s[2+y] == b)
    assert sum(g.values()) == q and all(g[i] - c[i] == d for i in MARKS)
    return d, g


def comparison(g, c):
    # G starts with probability 1/3. K samples one of eight arms with prob. 2/3.
    game = {i: F(1, 3)*g[i]/4 for i in MARKS}
    cal = {i: F(2, 3)*c[i]/8 for i in MARKS}
    e = sum(game.values()) + sum(cal.values())
    direction = sum(game[i] if i[0] else cal[i] for i in MARKS)/e
    return e, sum(game.values())/e, direction


def low(n, m, p):
    """P[Bin(n,p)<m], exact integer recurrence, including large raw caps."""
    a, b = p.numerator, p.denominator
    t = (b-a)**n
    s = 0
    for k in range(m):
        s += t
        t, rem = divmod(t*(n-k)*a, (k+1)*(b-a))
        assert rem == 0
    return F(s, b**n)


def first_sign_design(p0, p1, denominator):
    """Smallest deterministic upper-tail count test meeting 1/denominator and 96%."""
    def evolve(v, p):
        a, b = p.numerator, p.denominator
        return [(b-a)*x + a*y for x, y in zip(v+[0], [0]+v)]

    u, v = [1], [1]
    for n in range(1, 1001):
        u, v = evolve(u, p0), evolve(v, p1)
        tu, tv = 0, 0
        d0, d1 = p0.denominator**n, p1.denominator**n
        for k in range(n, -1, -1):
            tu += u[k]
            tv += v[k]
            if denominator*tu > d0:
                break
            if 100*tv >= 96*d1:
                return n, k
    raise ValueError("scan range exhausted")


def plan(name, p0, p1, event_floor, cap, denominator=100):
    n, k = first_sign_design(p0, p1, denominator)
    alpha = 1-low(n, k, p0)
    power = 1-low(n, k, p1)
    short = low(cap, n, event_floor)
    assert alpha <= F(1, denominator) and power >= F(96, 100)
    print(name, "null", p0, "alternative", p1)
    print("  events", n, "reject at", k, "raw cap", cap, "alternative event floor", event_floor)
    print("  false positive <=", f"{float(alpha):.10f}", "power before cap >=", f"{float(power):.10f}")
    print("  shortage <=", f"{float(short):.10f}", "power with cap >=", f"{float(power-short):.10f}")
    assert power - short > F(95, 100)


def main():
    c = {i: Q*F(2-i[0], 20) for i in MARKS}
    base, swap = profile(Q, 3, 4), profile(Q, 4, 3)
    assert c == base and all(swap[i] != c[i] for i in MARKS)
    assert 1-sum(base.values())/(4*Q) == 1-sum(swap.values())/(4*Q) == F(17, 20)
    d, local = fixed_radius(c, Q)
    assert d == Q/20
    fixed_radius({i: Q*F(k, 32) for k, i in enumerate(MARKS)}, Q)
    print("Synthetic design only. Exact integer comparisons, decimal displays rounded.")
    print("q", Q, "calibration sum", sum(c.values()), "fixed radius", d)
    for name, g in [("original", base), ("swapped", swap), ("closest local", local)]:
        e, arm, sign = comparison(g, c)
        print(name, "win", 1-sum(g.values())/(4*Q), "retained", e, "G given E", arm, "D given E", sign)
    assert comparison(base, c) == (Q/10, HALF, HALF)
    assert comparison(swap, c) == (Q/10, HALF, F(2, 3))
    assert comparison(local, c)[:2] == (2*Q/15, F(5, 8))
    assert comparison(local, c)[2] == HALF
    for g, expected in [(base, F(1, 3)), (swap, F(2, 3))]:
        assert sum(g[i] for i in MARKS if i[0])/sum(g.values()) == expected
    tol = sum(c.values())/60
    for corner in product((-1, 1), repeat=8):
        candidate = {m: c[m] + s*tol for m, s in zip(MARKS, corner)}
        _, arm, sign = comparison(candidate, c)
        assert arm <= F(17, 32) and sign <= F(8, 15)
    assert comparison({m: c[m]+tol for m in MARKS}, c)[1] == F(17, 32)
    assert comparison({m: (4*c[m]+swap[m])/5 for m in MARKS}, c)[2] == F(8, 15)
    plan("Interleaved shape", HALF, F(2, 3), Q/10, 7200)
    plan("Interleaved excess", HALF, F(5, 8), 2*Q/15, 10000)
    plan("Frozen shape", F(1, 3), F(2, 3), 3*Q/20, 1400)
    plan("Ordinary Bell", F(3, 4), F(17, 20), Q, 1250)
    plan("Paired tolerant shape", F(8, 15), F(2, 3), Q/10, 13000, 200)
    plan("Paired tolerant excess", F(17, 32), F(5, 8), 2*Q/15, 19000, 200)
    plan("Exclude calibrated local", F(3, 8), HALF, Q/10, 14000)


if __name__ == "__main__":
    main()

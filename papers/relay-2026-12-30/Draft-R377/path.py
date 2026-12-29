"""Exact finite checks of a joint forecast and reversal bound. Python 3.10+."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, isqrt


SILENT = -1


def root(x):
    """Examples are chosen so geometric edge weights are rational."""
    r = F(isqrt(x.numerator), isqrt(x.denominator))
    assert r * r == x
    return r


def inverse(a):
    n = len(a)
    m = [list(map(F, row)) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        j = next(j for j in range(i, n) if m[j][i])
        m[i], m[j] = m[j], m[i]
        m[i] = [q / m[i][i] for q in m[i]]
        for j in range(n):
            if i != j:
                m[j] = [p - m[j][i] * q for p, q in zip(m[j], m[i])]
    return [row[n:] for row in m]


def exponential_upper(x):
    # e^x <= (1-x/N)^(-N), x<N, rounded upward on a common rational grid.
    n, grid = 256, 10**20
    assert x < n
    upper = (1 - x / n) ** (-n)
    return F(-((-upper.numerator * grid) // upper.denominator), grid)


def advantage(policy, old, i, j, theta):
    # Each example has two labels. The policy returns Pr(next label = 1).
    p = policy(old, i)
    assert 0 <= p <= 1
    return int(j != theta[i]) - 2 * (p - j)**2


def check(name, weights, theta, flux, policy, per_step=None, cycle=False, n=10,
          visible_trap=False):
    """Flux entries are pi[x] times a rate, up to a common time scale."""
    states = range(len(weights))
    pi = [F(z, sum(weights)) for z in weights]
    labels = range(2)
    assert all(theta[theta[i]] == i for i in labels)
    edges = list(product(states, (SILENT, 0, 1), states))
    marked = [e for e in edges if e[1] != SILENT]

    def reverse(e):
        x, i, y = e
        return y, (theta[i] if i != SILENT else SILENT), x

    f = {e: F(flux.get(e, 0)) for e in edges}
    assert set(flux) <= set(f) and min(f.values()) >= 0 and min(pi) > 0
    assert all(f[x, SILENT, x] == 0 for x in states)
    r = {e: f[reverse(e)] for e in edges}
    s = {e: (f[e] + r[e]) / 2 for e in edges}
    g = {e: root(f[e] * r[e]) for e in edges}
    assert all(g[e] <= s[e] for e in edges)
    b = sum(f[e] for e in marked)
    assert b > 0
    d = [sum(f[e] for e in edges if e[0] == x) for x in states]
    holding = [d[x] / pi[x] for x in states]
    for flow in (f, r, s):
        assert sum(flow[e] for e in marked) == b
        for x in states:
            assert sum(flow[e] for e in edges if e[2] == x) == d[x]
            assert sum(flow[e] for e in edges if e[0] == x) / pi[x] == holding[x]
    assert all(s[e] == s[reverse(e)] for e in edges)
    silent = any(f[e] for e in edges if e[1] == SILENT)

    def transfer(w):
        # Keep d from the physical process, even for the geometric product.
        # H sums every intervening unmarked path and integrates holding times.
        h = inverse([[d[x] * (x == y) - w[x, SILENT, y] for y in states]
                     for x in states])
        assert all(a >= 0 for row in h for a in row)
        start = defaultdict(F)
        following = [defaultdict(F) for _ in states]
        for e in marked:
            x, i, y = e
            if not w[e]:
                continue
            start[None, i, y, F(0)] += w[e] / b
            for z in states:
                if h[z][x]:
                    following[z][i, y] += h[z][x] * w[e]
        if w is not g:
            assert sum(start.values()) == 1
            assert all(sum(row.values()) == 1 for row in following)
        else:
            assert sum(start.values()) <= 1
            assert all(sum(row.values()) <= 1 for row in following)
        dist = start
        probs = []
        increments = {(old, i, j): advantage(policy, old, i, j, theta)
                      for old, i, j in product((None, 0, 1), labels, labels)}
        for step in range(n + 1):
            grouped = defaultdict(F)
            for (_, _, _, score), mass in dist.items():
                grouped[score] += mass
            probs.append(grouped)
            if step == n:
                break
            nxt = defaultdict(F)
            for (old, i, x, score), mass in dist.items():
                for (j, y), p in following[x].items():
                    nxt[i, j, y, score + increments[old, i, j]] += mass * p
            dist = nxt
        return h, probs

    hf, forward = transfer(f)
    hr, backwards = transfer(r)
    hs, reference = transfer(s)
    hg, joint = transfer(g)
    assert all(hr[x][y] == hf[y][x] for x in states for y in states)
    for m in range(n + 1):
        for series in (forward, backwards, reference):
            assert sum(series[m].values()) == 1
        assert all(p <= reference[m].get(score, 0)
                   for score, p in joint[m].items())
        assert sum(a * p for a, p in reference[m].items()) <= 0
        if per_step is not None:
            assert sum(a * p for a, p in forward[m].items()) == per_step(m)

    # A separate enumeration of three complete marks. No merging by state.
    def mass(es, w, h):
        p = w[es[0]] / b
        for e, following in zip(es, es[1:]):
            p *= h[e[2]][following[0]] * w[following]
        return p

    support = [e for e in marked if s[e]]
    exact = defaultdict(F)
    law = defaultdict(F)
    strict = 0
    for es in product(support, repeat=3):
        ps = mass(es, s, hs)
        if not ps:
            continue
        pf = mass(es, f, hf)
        pr = mass(tuple(map(reverse, reversed(es))), f, hf)
        assert pr == mass(es, r, hr)
        pg = mass(es, g, hg)
        assert pg <= ps and pg * pg <= pf * pr
        strict += int(pg * pg < pf * pr)
        i, j, k = [e[1] for e in es]
        score = (advantage(policy, None, i, j, theta)
                 + advantage(policy, i, j, k, theta))
        if pg:
            exact[score] += pg
        if pf and not cycle:
            # Here the unmarked graph is a forest or empty. Backtracking
            # cancels, so the complete path ratio depends only on the marks.
            law[score, pr / pf] += pf
    assert exact == joint[2]
    assert bool(strict) == cycle
    if not cycle:
        assert sum(law.values()) == 1
        recovered = defaultdict(F)
        for (score, ratio), p in law.items():
            if ratio:
                recovered[score] += p * root(ratio)
        assert recovered == joint[2]

    # A visible record can be reversible even if the resolved path is not.
    if visible_trap:
        assert not silent and len(set(holding)) == 1 and theta == (0, 1)
        words = {((), x): pi[x] for x in states}
        outgoing = [[e for e in support if e[0] == x and f[e]] for x in states]
        for _ in range(n + 1):
            expanded = defaultdict(F)
            for (prefix, x), prob in words.items():
                for e in outgoing[x]:
                    expanded[prefix + (e[1],), e[2]] += prob * f[e] / d[x]
            words = expanded
        visible = defaultdict(F)
        for (word, x), prob in words.items():
            visible[word] += prob
        assert sum(visible.values()) == 1 and len(visible) == 2**(n+1)
        assert all(visible[word[::-1]] == p for word, p in visible.items())
        t = F(1, 12)
        mean = sum(a*p for a, p in forward[n].items())
        # Jensen gives log E_V exp(t S_n) >= t E_V S_n, strictly above cap.
        assert t * mean > n * t*t / (2*(1-t))
        assert mean / 128 > F(8*n, 128**2)

    # Check every prefix, using rational upper bounds even for exponentials.
    grid = [F(1, 128), F(1, 12), F(1, 6)] + [F(1, 2)]
    for m in range(1, n + 1):
        for t in grid:
            bound = m * (t*t / (2 * (1-t)))
            assert sum(p * exponential_upper(t*a - bound)
                       for a, p in reference[m].items()) <= 1
    print(name)
    if cycle:
        print(f"  three marks: {strict} records lose affinity information on hiding silent paths")
    else:
        print(f"  three marks: {len(law)} exact (score, reverse/forward) atoms")
    print(f"  E_V score sum={sum(a*p for a, p in forward[n].items())}"
          f"   E_reference score sum={sum(a*p for a, p in reference[n].items())}")
    t = F(1, 6)
    def display(histogram):
        return sum(float(p) * exp(float(a*t)) for a, p in histogram.items())
    cap = n * (t*t / (2*(1-t)))
    print(f"  V_plain={display(forward[n]):.10g}   V_discounted={display(joint[n]):.10g}"
          f"   reference={display(reference[n]):.10g}   cap={exp(float(cap)):.10g}")
    if visible_trap:
        print(f"  all {len(visible)} visible words have equal reversed probability")
        print("  visible discount fails at t=1/12: log moment >= "
              f"{mean/12} > {F(n, 264)}")
        print("  even the larger cap fails at t=1/128: log moment >= "
              f"{mean/128} > {F(8*n, 128**2)}")
    return sum(joint[n].values())


def main():
    print("Ten scores from eleven marks. Displayed moments use t=1/6.")
    same, swap = (0, 1), (1, 0)
    fair = lambda old, i: F(1, 2)
    alternating = lambda old, i: F(1-i)
    check("Reversible directional marks", (2, 3), swap,
          {(0, 0, 1): 1, (1, 1, 0): 1}, alternating, lambda m: F(0))
    check("Paired marks with unequal forward frequencies", (1, 3), swap,
          {(x, i, 1-x): (9, 16)[i] for x in range(2) for i in range(2)},
          lambda old, i: F(16, 25), lambda m: m * F(49, 625))
    # At each flip the likely mark changes. Silent rates restore total
    # stationarity but leave the marked inflow different from its outflow.
    check("Unequal marked inflow and outflow, plus silent flips", (2, 3), same,
          {(0, 0, 1): 9, (0, 1, 1): 1, (1, 0, 0): 1, (1, 1, 0): 4,
           (0, SILENT, 1): 4, (1, SILENT, 0): 9},
          lambda old, i: F(1, 4) if i else F(3, 4))
    ring = {(x, SILENT, (x+step) % 3): w for x in range(3)
            for step, w in ((1, 9), (-1, 4))}
    ring.update({(x, i, x): 9 if i == x else 1 for x in range(2) for i in range(2)})
    check("Irreversible silent cycle with one zero-count state", (1, 2, 3), same,
          ring, fair, cycle=True)
    noisy = {(x, i, (x+step) % 4): w * (9 if ((x+step) % 4)//2 == i else 1)
             for x in range(4) for i in range(2) for step, w in ((1, 9), (-1, 1))}
    def two_back(old, i):
        if old is None:
            return F(1, 2)
        return F(369, 1250) if old else F(881, 1250)
    check("Noisy four-site ring with lag-two forecast", (1, 1, 1, 1), same,
          noisy, two_back, lambda m: max(0, m-1)*F(32768, 390625),
          visible_trap=True)
    singular = {(x, x % 2, (x+1) % 4): 1 for x in range(4)}
    assert check("Absent reverse channels", (1, 1, 1, 1), same, singular,
                 alternating, lambda m: F(m)) == 0
    print("Exact checks passed for all six models and prefixes 1 through 10.")
    print("Tested t=1/128, 1/12 and 1/6, and 1/2 including silent motion.")
    print("Rational exponential upper bounds certify the inequalities.")
    print("Only the displayed moments and caps use floating point.")


if __name__ == "__main__":
    main()

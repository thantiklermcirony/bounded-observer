"""Exact sign tests and waiting moments for Controls.md. Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def clock(v):
    return (1+v*v)*(1+3*v*v)/8


def path_test(name, n, bonds, paths, activation=None, selector=None):
    """Independent path history, slope product and random Chebyshev checks."""
    edges = {(i, j): v for i, j, v in bonds}
    edges.update({(j, i): v for i, j, v in bonds})
    sites, states = range(n), range(2**n)
    spin = [[(-1)**((x >> i) & 1) for x in states] for i in sites]
    weights = [prod(1+v*spin[i][x]*spin[j][x] for i, j, v in bonds)
               for x in states]
    z = sum(weights)
    pi = [w/z for w in weights]
    C = activation or [clock(abs(bonds[0][2]))]*n
    rate = selector or [F(1, n)]*n
    assert sum(rate) <= 1
    flip = [[x ^ (1 << i) for x in states] for i in sites]
    p = [[weights[y]/(weights[x]+weights[y]) for x, y in enumerate(flip[i])]
         for i in sites]
    f = [[spin[i][x]*(1-2*p[i][x]) for x in states] for i in sites]
    i, j = paths[0][0], paths[0][-1]
    ell = len(paths[0])-1
    terms, prediction = [], F(0)
    for path in paths:
        assert len(path) == ell+1 and path[0] == i and path[-1] == j
        assert len(set(path)) == len(path)
        assert not any((u, w) in edges for r, u in enumerate(path)
                       for w in path[r+2:])
        delta, slopes = F(0), F(0)
        for x in states:
            # Enumerate actual updates, reading only the initial and final signs.
            history = [(x, pi[x])]
            for u in path:
                history = [(y, mass*r) for y0, mass in history
                           for y, r in ((flip[u][y0], C[u]*p[u][y0]),
                                        (y0, 1-C[u]*p[u][y0]))]
            delta += sum(mass*(spin[i][y]-spin[i][x])*(spin[j][y]-spin[j][x])
                         for y, mass in history)
            prod_slope = C[i]*(1-f[i][x]**2)
            for u, w in zip(path, path[1:]):
                left, right = x & ~(1 << u), x | (1 << u)
                prod_slope *= C[w]*(f[w][left]-f[w][right])/2
            slopes += pi[x]*prod_slope
        assert delta == slopes
        assert delta*prod(edges.get(pair, 0) for pair in zip(path, path[1:])) > 0
        terms.append(delta)
        prediction += 2**ell*prod(rate[x] for x in path)*delta

    def step(g):
        return [g[x]+sum(rate[u]*C[u]*p[u][x]*(g[flip[u][x]]-g[x])
                         for u in sites) for x in states]

    read = [pi[x]*spin[i][x] for x in states]
    old, new = spin[j], step(spin[j])
    base = dot(read, old)
    for _ in range(ell):
        assert dot(read, new) == base
        old, new = new, [2*x-y for x, y in zip(step(new), old)]
    assert base-dot(read, new) == prediction
    print(f"{name:17} {ell:2}  {float(prediction): .9g}   " +
          " ".join(f"{float(x): .9g}" for x in terms))


def solve(A, b):
    rows = [list(row)+[v] for row, v in zip(A, b)]
    for i in range(len(A)):
        # These systems are nonsingular M-matrices.
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(len(A)):
            if i != j:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def wait_test(name, v, interaction, h, g, wanted=64):
    """v is the clock parameter. interaction, h and g are tanh of fields."""
    C = clock(v)
    signs = list(product((-1, 1), repeat=2))
    states = range(4)
    opp = [signs.index((-s, -t)) for s, t in signs]
    weights = [(1+interaction*s*t)*(1+h*s)*(1+g*t) for s, t in signs]
    pi = [w/sum(weights) for w in weights]
    p, rows = [], [[], []]
    for x, (s, t) in enumerate(signs):
        other = signs.index((-s, t))
        p.append(C*weights[other]/(weights[x]+weights[other]))
        for flipped in (0, 1):
            y = other if flipped else x
            z = signs.index((signs[y][0], -t))
            jump = C*weights[z]/(weights[y]+weights[z])
            rows[flipped].append([jump if a == z else 1-jump if a == y else F(0)
                                  for a in states])
    no, yes = rows  # Boundary pair after full sweep conditional on i outcome.
    R = [[(1-p[x])*no[x][y]+p[x]*yes[x][y] for y in states] for x in states]
    assert [dot(pi, col) for col in zip(*R)] == pi

    # Direct adjacent sign statistic under the conditional stationary law.
    both = [pi[x]*p[x]*yes[x][opp[x]] for x in states]
    sign = [s*t for s, t in signs]
    direct = dot(both, sign)/sum(both)
    v0 = interaction
    assert direct == (v0-v0**2*h*g)/(1-v0**3*h*g)
    w = abs(v0)
    assert w/(1+w+w*w) <= abs(direct) <= w/(1-w+w*w)
    # Uniformly random ordered first target u and second target -u.
    chance = [p[u]*p[opp[u]]/4 for u in states]
    alpha = sum(chance)
    assert -dot(chance, sign)/alpha == 2*v0/(1+v0*v0)
    assert alpha == C*C*(1+v0*v0)*(1-h*h)/(4*(1-h*h*v0*v0))

    # First two moments of sweeps up to and including target attempt.
    mean, raw = [], []
    for u in states:
        system = [[F(x == y)-(R[x][y] if x != u else 0)
                   for y in states] for x in states]
        first = solve(system, [F(1)]*4)
        mean.append(first)
        raw.append(solve(system, [2*z-1 for z in first]))

    # Collapse into three possible outcomes per first target, using the
    # strong Markov property. Failed first attempts skip the second target.
    length, squared, failure, success = [[F(0)]*4 for _ in range(4)]
    cross = [[[F(0)]*4 for _ in states] for _ in range(2)]
    for u in states:
        t = opp[u]
        first, second = dot(yes[u], mean[t]), dot(yes[u], raw[t])
        for probability, last, onward, accepted in [
            ((1-p[u])/4, no[u], False, 0),
            (p[u]*(1-p[t])/4, no[t], True, 0),
            (chance[u], yes[t], True, 1),
        ]:
            mass = [probability*y for y in last]
            target = success if accepted else failure
            for x in states:
                target[x] += mass[x]
                m = mean[u][x]+(first if onward else 0)
                r = raw[u][x]+(second+2*mean[u][x]*first if onward else 0)
                length[x] += probability*m
                squared[x] += probability*r
                for y in states:
                    cross[accepted][x][y] += m*mass[y]
    assert sum(success) == alpha and sum(failure) == 1-alpha

    def renew(b):
        shift = dot(failure, b)/alpha
        return [x+shift for x in b]

    e, r = [F(0)]*4, [F(0)]*4
    for count in range(1, wanted+1):
        old_e, old_r = e, r
        tail_e, tail_r = dot(success, old_e), dot(success, old_r)
        e = renew([x+tail_e for x in length])
        r = renew([squared[x]+tail_r+2*(dot(cross[0][x], e)+dot(cross[1][x], old_e))
                   for x in states])
        if count == 1:
            first_mean = dot(pi, e)
        if count in (1, 2, 24, wanted):
            # Independent one-sweep Bellman check of all 32 waiting phases.
            def phase(u, next_e, next_r):
                a = (1-p[u])*dot(no[u], e)+p[u]*dot(yes[u], next_e)
                b = (1-p[u])*dot(no[u], r)+p[u]*dot(yes[u], next_r)
                ee = [x+a for x in mean[u]]
                rr = [raw[u][x]+2*a*mean[u][x]+b for x in states]
                for x in states:
                    z = a if x == u else dot(R[x], ee)
                    zz = b if x == u else dot(R[x], rr)
                    assert ee[x] == 1+z and rr[x] == 1+2*z+zz
                return ee, rr
            starts = [phase(u, *phase(opp[u], old_e, old_r)) for u in states]
            for x in states:
                assert e[x] == sum(a[x] for a, b in starts)/4
                assert r[x] == sum(b[x] for a, b in starts)/4
        if count == 24:
            cost24 = dot(pi, e)
            cap24 = upper_cap(cost24, dot(pi, r)-cost24**2)
    cost = dot(pi, e)
    assert cost == first_mean+(wanted-1)*dot([a+b for a, b in zip(success, failure)],
                                              length)/alpha
    cap = upper_cap(cost, dot(pi, r)-cost**2)
    print(f"{name:20} {float(direct): .6f}  {float(alpha):.7f}  "
          f"{float(cost24):14.2f}  {cap24:12d}  {float(cost):14.2f}  {cap:12d}")


def upper_cap(cost, variance):
    assert variance > 0
    # Round up each term separately so no floating point enters the cap.
    cap = -(-cost.numerator//cost.denominator)+isqrt(
        (99*variance.numerator)//variance.denominator)+1
    assert (cap-cost)**2 >= 99*variance
    return cap


def error_bounds(n, r):
    # Positive iff >= n-r plus signs, negative iff <= r.
    null = F(2*sum(comb(n, k) for k in range(r+1)), 2**n)
    edge = F(sum(comb(n, k)*81**k for k in range(n-r)), 82**n)
    assert max(null, edge) < F(1, 1000)
    print(f"n={n} cutoff={r} null error={float(null):.9g} edge error={float(edge):.9g}")


if __name__ == "__main__":
    v = F(4, 5)
    print("Path                l  G-M_(l+1)      controlled endpoint products")
    path_test("edge", 2, [(0, 1, v)], [(0, 1)])
    path_test("path", 5, [(i, i+1, v) for i in range(4)], [(0, 1, 2, 3, 4)])
    path_test("signed square", 4, [(0, 1, -v), (1, 2, v), (2, 3, v), (3, 0, v)],
              [(0, 1, 2), (0, 3, 2)])
    path_test("two hubs", 5, [(i, j, F(1, 2)) for i in (0, 1) for j in (2, 3, 4)],
              [(0, j, 1) for j in (2, 3, 4)])
    path_test("unequal fields", 4, [(0, 1, F(1, 2)), (1, 2, F(-2, 3)), (3, 1, v)],
              [(0, 1, 2)], [F(1, i+1) for i in range(4)],
              [F(i+1, 11) for i in range(4)])
    print("\nFixed-sample sign tests for abs(tanh J) >= 4/5 versus zero.")
    error_bounds(24, 3)
    error_bounds(64, 9)
    print("\nWaiting in i,j sweeps. Conditional on fixed exterior fields.")
    print("Case                 double    accept            E[T24]       cap 99%          E[T64]       cap 99%")
    zero = F(0)
    for v in (F(4, 5), F(24, 25)):
        twice = 2*v/(1+v*v)
        print(f"v={v}, activation={float(clock(v)):.8f}, retained edge mean={2*v/(1+v*v)}")
        wait_test("null 0,0", v, zero, zero, zero)
        wait_test("edge 0,0", v, v, zero, zero)
        wait_test("edge 2J,2J", v, v, twice, twice)
        wait_test("edge 2J,-2J", v, v, twice, -twice)
        wait_test("null 2J,2J", v, zero, twice, twice)
        wait_test("negative edge 2J,0", v, -v, twice, zero)
    print("All rational path, odds, waiting-moment and cap checks passed.")

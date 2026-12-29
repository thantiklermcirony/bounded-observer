"""Small stationary jump systems. Only logs and square roots use floating point."""

from fractions import Fraction as F
from itertools import product
from math import inf, isclose, log, sqrt
from random import Random


def solve(a, b):
    m = [[F(x) for x in row] + [F(y)] for row, y in zip(a, b)]
    for i in range(len(m)):
        j = next(j for j in range(i, len(m)) if m[j][i])
        m[i], m[j] = m[j], m[i]
        m[i] = [z / m[i][i] for z in m[i]]
        for j, row in enumerate(m):
            if j != i:
                m[j] = [x - row[i] * y for x, y in zip(row, m[i])]
    return [row[-1] for row in m]


def norm2(v):
    return sum(x * x for x in v)


def dist2(a, b):
    return norm2(x - y for x, y in zip(a, b))


def kl(a, b):
    return sum(float(x) * log(x / b[k]) if b[k] else inf
               for k, x in a.items() if x)


def lower(hi, lo):
    if hi <= lo:
        return 0.
    return float(hi - lo) * log(hi / lo) if lo else inf


def check(mark, unmarked, theta=None, name=None, check_pair=False):
    """mark[i][x][y] are rates. unmarked contains only the off-diagonal rates."""
    n, m = len(unmarked), len(mark)
    X, I = range(n), range(m)
    theta = list(I) if theta is None else theta
    assert all(theta[theta[i]] == i for i in I)
    assert all(unmarked[x][x] == 0 for x in X)
    rates = [[sum(mark[i][x]) for i in I] for x in X]
    k = list(map(sum, rates))
    R = [[(k[x] + sum(unmarked[x])) * (x == y) - unmarked[x][y] for y in X]
         for x in X]
    genT = [[sum(mark[i][x][y] for i in I) - R[x][y] for x in X] for y in X]
    pi = solve(genT[:-1] + [[1] * n], [0] * (n - 1) + [1])
    assert all(p > 0 for p in pi)
    assert all(sum(x * y for x, y in zip(row, pi)) == 0 for row in genT)
    b = sum(pi[x] * k[x] for x in X)
    f = list(zip(*(solve(R, col) for col in zip(*rates))))
    assert all(sum(row) == 1 and min(row) >= 0 for row in f)
    edges = list(product(X, I, X))
    flow = {(x, i, y): pi[x] * mark[i][x][y] / b for x, i, y in edges}
    rev = {(x, i, y): (y, theta[i], x) for x, i, y in edges}
    mirror = {e: flow[rev[e]] for e in edges}
    U = {(x, y): pi[x] * unmarked[x][y] / b for x in X for y in X}
    em = kl(flow, mirror)
    eu = kl(U, {(x, y): U[y, x] for x, y in U})
    G = sum(U[x, y] * dist2(f[x], f[y]) for x in X for y in X)
    pre = [[sum(flow[x, i, y] for y in X) for i in I] for x in X]
    post = [[sum(flow[y, i, x] for y in X) for i in I] for x in X]
    s, t = list(map(sum, post)), list(map(sum, pre))
    q = list(map(sum, zip(*post)))
    assert sum(s) == sum(t) == 1 and min(q) > 0
    assert all(sum(s[x] * f[x][i] for x in X) == q[i] for i in I)
    # The occupation time between marks solves expected_time * R = s.
    assert solve(list(zip(*R)), s) == [x / b for x in pi]
    M = sum(s[x] * norm2(f[x]) for x in X)
    Mt = sum(t[x] * norm2(f[x]) for x in X)
    a = sum(pre[x][i] * f[x][i] for x in X for i in I)
    p = sum(post[x][i] * f[x][theta[i]] for x in X for i in I)
    assert 2 * a == M + Mt + G
    z = {(x, i, y): (1 + norm2(f[x])) / 2 - f[x][i] for x, i, y in edges}
    u = sum(flow[e] * z[e] for e in edges)
    v = sum(mirror[e] * z[e] for e in edges)
    assert 2 * u == 1 - M - G and 2 * v == 1 + M - 2 * p
    tv = sum(abs(pre[x][i] - post[x][theta[i]]) for x in X for i in I) / 2
    assert abs(v - u) <= tv
    # Randomized sign of a score difference. The mass of ties is retained.
    def split(law):
        sums = [F(0)] * 3
        for e in edges:
            d = z[rev[e]] - z[e]
            sums[0] += law[e] * max(d, 0)
            sums[1] += law[e] * max(-d, 0)
            sums[2] += law[e] * (1 - abs(d))
        return dict(enumerate(sums))

    plus, minus = split(flow), split(mirror)
    assert plus[0] == minus[1] and plus[1] == minus[0]
    assert plus[0] - plus[1] == v - u
    assert plus[0] + plus[1] <= u + v
    assert em + 1e-11 >= kl(plus, minus)
    assert kl(plus, minus) + 1e-11 >= lower(max(u, v), min(u, v))
    assert em + 1e-11 >= lower(max(p, a), min(p, a))
    # Observable forecast conditioned only on the current mark.
    h = [[sum(post[x][i] * f[x][j] for x in X) / q[i] for j in I] for i in I]
    L = 1 - sum(q[i] * norm2(h[i]) for i in I)
    Q = sum(post[x][i] * dist2(f[x], h[i]) for x in X for i in I)
    assert L == 1 - M + Q
    assert v - u == 1 - p - L + Q + G / 2
    for loss in (L, 1 - M, 1 - norm2(q)):
        floor = 1 - sqrt(F(m - 1, m) * loss)
        if s == t:
            floor = max(floor, 1 - loss)
        assert a + 1e-11 >= floor
        bound = max(lower(2 * (1 - p) - loss, loss) / 2, lower(floor, p))
        assert em + 1e-11 >= bound
    if check_pair:
        # Integrate over the waiting path. KL is preserved for a two-state
        # unmarked chain, since its jump ratio depends only on its endpoints.
        assert n == 2
        H = list(zip(*(solve(R, [int(i == j) for i in X]) for j in X)))
        V = {(e, g): flow[e] * H[e[2]][g[0]] * mark[g[1]][g[0]][g[2]]
             for e, g in product(edges, repeat=2)}
        assert sum(V.values()) == 1
        Vr = {(e, g): V[rev[g], rev[e]] for e, g in V}
        assert isclose(kl(V, Vr), 2 * em + eu, abs_tol=1e-11)
    if name:
        score = lower(2 * (1 - p) - L, L) / 2
        print(name)
        print(f"  p={p} L={L} A={1-p-L} Q={Q} Gamma={G} total_balance={s == t}")
        print(f"  score_floor={score:.8f} marked={em:.8f} unmarked={eu:.8f}")
    return p, L, em, eu, flow, h


def flips(a, c):
    return [[0, a], [c, 0]]


def examples():
    Z = flips(0, 0)
    noisy = [flips(9, 1), flips(1, 9)]
    p, L, em, eu, law, h = check(noisy, Z, name="Noisy alternation, even states",
                                 check_pair=True)
    assert (p, L, 1 - p - L) == (F(9, 50), F(369, 1250), F(328, 625))
    assert isclose(em, .8 * log(9)) and eu == 0
    # Same forward law, opposite state parity. All nonzero edges are self-dual.
    odd = {(x, i, y): law[1-y, i, 1-x] for x, i, y in law}
    assert law == odd
    print("Same law under state exchange on reversal, marked=0, unmarked=0")
    directed = [flips(1, 0), flips(0, 1)]
    p, L, em, eu, _, h = check(directed, Z, [1, 0], "Reversal swaps the marks")
    assert p == 1 and L == em == eu == 0 and h[0][1] == h[1][0] == 1
    # A noisy four-site ring. A second lag beats the one-step baseline.
    X = range(4)
    J = [[[(9 if (y-x) % 4 == 1 else int((y-x) % 4 == 3)) *
           (9 if y // 2 == i else 1) for y in X] for x in X] for i in range(2)]
    p, L, em, _, law, _ = check(J, [[0]*4 for _ in X])
    assert p == L == F(1, 2) and isclose(em, 1.2 * log(9))
    twice = sum(law[x, i, y] * J[h][y][z] * J[i][z][w] / 10000
                for x, i, y in law for h, z, w in product(range(2), X, X))
    assert twice == F(369, 1250)
    loss = 2 * twice * (1 - twice)
    assert loss == F(325089, 781250)
    floor = lower(1 - loss, loss) / 2
    assert 0 < floor < em
    print(f"Noisy ring, p={p} one-step L={L} two-step L={loss}")
    print(f"  score_floor={floor:.8f} marked={em:.8f}")
    # A reversible walk on the three-site line loses label reversal.
    arrivals = [(x, y, y) for x in range(3) for y in range(3) if abs(x-y) == 1]
    assert {x for x, i, _ in arrivals if i == 1} == {0, 2}
    ring = [[0, 3, 1], [1, 0, 3], [3, 1, 0]]
    p, L, em, _, _, _ = check([ring, ring], [[0]*3 for _ in range(3)],
                               name="Each label balances despite a hidden current")
    assert p == L == F(1, 2) and isclose(em, .5 * log(3))
    check(noisy, flips(1, 2), name="Unmarked motion without total balance",
          check_pair=True)


def random_cases(count):
    rng = Random(377)
    for it in range(count):
        n, m = rng.randrange(2, 5), rng.randrange(2, 5)
        U = [[rng.randrange(1, 7) if x != y and it % 3 else 0
              for y in range(n)] for x in range(n)]
        J = [[[rng.randrange(1, 10) for y in range(n)] for x in range(n)]
             for _ in range(m)]
        th = list(range(m))
        if it % 2:
            th[0], th[1] = th[1], th[0]
        check(J, U, th, check_pair=n == 2)
    print(f"Passed {count} seeded rational systems, three forecasts each.")
    print("Stationarity, first-hit laws, scores and sign splitting use exact fractions.")
    print("Logarithms and square roots use floating point, tolerance 1e-11.")


if __name__ == "__main__":
    examples()
    random_cases(180)

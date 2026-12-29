"""Run with Python 3.10+ and NumPy. No files or network access required."""

from collections import defaultdict
from fractions import Fraction as F
from math import ceil, comb, exp, lcm, log

import numpy as np


def close(a, b, tol=1e-8):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def flux(rng, d):
    """Stationary edge flux: diagonal mass and oriented cycles of varied lengths."""
    m = np.diag(rng.uniform(0.01, 0.3, size=d))
    for length in [d] + list(rng.integers(2, d + 1, size=d)):
        p = rng.permutation(d)[:length]
        m[p, np.roll(p, -1)] += rng.uniform(0.01, 0.5)
    close(m.sum(0), m.sum(1))
    return m


def numerical_case(rng, case):
    d, m = int(rng.integers(3, 9)), int(rng.integers(2, 7))
    moving = case % 3 != 0
    z = int(rng.integers(1, 4)) if case % 3 == 2 else 0
    pi = rng.uniform(0.1, 1.0, size=d + z)
    pi /= pi.sum()
    q = flux(rng, d + z) / pi[:, None]
    q -= np.diag(q.sum(1))
    q *= 10.0 ** rng.uniform(-4, 3) if moving else 0.0
    jumps = np.zeros((m, d + z, d + z))
    for j in jumps:
        j[:d, :d] = flux(rng, d) / pi[:d, None]
        close(pi @ j, pi * j.sum(1))
    close(pi @ q, 0)
    k = jumps.sum((0, 2))
    mu = (pi * k)[:d] / (pi @ k)
    b_i = jumps[:, :d, :d] / k[:d, None]
    b = b_i.sum(0)
    q_a = q[:d, :d].copy()
    if z:
        q_a += q[:d, d:] @ np.linalg.solve(-q[d:, d:], q[d:, :d])
    gen = q_a / k[:d, None]
    ident = np.eye(d)
    h = np.linalg.solve(ident - gen, ident)
    t_i = h @ b_i
    for j, t in zip(jumps, t_i):
        close(np.linalg.solve(np.diag(k) - q, j)[:d, :d], t)
    close(mu @ gen, 0)
    close(gen.sum(1), 0)
    close(mu @ h, mu)
    close(mu @ b, mu)
    close(b.sum(1), 1)
    close(h.sum(1), 1)
    assert h.min() > -1e-10
    f = b_i.sum(2).T
    r = h @ f
    close((mu @ t_i).T, mu[:, None] * f)  # reverse conditional
    close(t_i.sum(2).T, r)                  # forward conditional
    close(r - f, gen @ r)
    g = (r * (r - f)).sum(1)
    diag = np.diag(mu)
    energy = -diag @ gen - gen.T @ diag
    close(mu @ g, -0.5 * np.trace(r.T @ energy @ r))

    # Equations (7) and (8), as quadratic forms acting on all real w.
    close((ident - gen).T @ diag @ (ident - gen),
          diag + energy + gen.T @ diag @ gen)
    rr = np.diag(mu * (r * r).sum(1))
    slack = 1.5 * energy - 0.5 * (rr @ gen + gen.T @ rr) - np.diag(mu * g)
    assert np.linalg.eigvalsh(slack).min() >= -1e-9
    for theta in [0.001, 1 / 32, 1 / 8, 1 / 3]:
        mult = np.exp(theta * g)[:, None]
        weighted = mult * h * np.sqrt(mu[:, None] / mu[None, :])
        op = np.linalg.svd(weighted, compute_uv=False)[0]
        assert op * op <= 1 + 4 * theta * theta + 1e-10
        mgf = mu @ np.linalg.matrix_power(mult * h @ b, 37) @ np.ones(d)
        assert log(mgf) <= 74 * theta * theta + 1e-9

    # All incoming/outgoing label pairs at each state, independent forecasts
    # chosen by incoming label. Use the true r only to evaluate the proof.
    y = np.eye(m)[None, :, None, :]
    yp = np.eye(m)[None, None, :, :]
    a = rng.dirichlet(np.ones(m), size=(d, m))[:, :, None, :]
    rr = r[:, None, None, :]
    ff = f[:, None, None, :]

    def dot(u, v):
        return (u * v).sum(-1)

    score = 1 - dot(y, yp) - dot(a - yp, a - yp)
    u = dot(2 * a - y, yp - rr)
    v = dot(rr, ff - y)
    close(score, u - dot(a - rr, a - rr) + v + g[:, None, None])
    close((u * r[:, None, :]).sum(2), 0)
    close((v * f[:, :, None]).sum(1), 0)
    if not moving:
        penalty = 2 * dot(a - rr, yp - rr) - dot(a - rr, a - rr)
        c = dot(rr, yp - rr)
        rev = dot(rr - y, yp)
        close(score, penalty + c + rev)
        assert (np.exp(penalty) * r[:, None, :]).sum(2).max() <= 1 + 1e-10
        close((rev * f[:, :, None]).sum(1), 0)
    return g.max() > 1e-9


def exact_chain(moving, adaptive, n=20):
    """Integer path counts, with rational transition probabilities and scores."""
    # Three sites, uniform event distribution. B_0 sends mass 1/4 forward
    # and B_1 sends mass 1/8 backward. Remaining mass stays on the site.
    # H = (2I - R)^(-1) = (4I + 2R + R^2)/7 for forward rotation R.
    ident = np.eye(3, dtype=int)
    rot = np.roll(ident, 1, axis=1)
    b = [2 * rot + np.diag([0, 2, 4]), rot.T + np.diag([5, 3, 1])]
    h = (4 * ident + 2 * rot + rot @ rot) if moving else ident
    t = np.array([h @ bi for bi in b]).tolist()
    denom = 56 if moving else 8
    r = [F(sum(row), denom) for row in t[0]]
    f = [F(i, 4) for i in (1, 2, 3)]
    g = [(2 * p - 1) * (p - q) for p, q in zip(r, f)]
    steps, updates = {}, {}
    for x in range(3):
        for prev in range(2):
            for y in range(2):
                # For label-only adaptive forecasts, retain two incoming
                # bits (repeat the initial bit when there is no previous bit).
                a = F(3 - prev - y, 4) if adaptive else r[x]
                for yp in range(2):
                    steps[x, prev, y, yp] = (y != yp) - 2 * (a - (yp == 0)) ** 2
    unit = lcm(*(s.denominator for s in steps.values()))
    for x in range(3):
        assert sum(sum(t[i][x]) for i in range(2)) == denom
        for prev in range(2):
            for y in range(2):
                updates[x, prev, y] = [
                    (xp, y if adaptive else 0, yp,
                     int(steps[x, prev, y, yp] * unit), w)
                    for yp in range(2) for xp, w in enumerate(t[yp][x]) if w]
    # Integer initial weights 12 * mu(x) * f_y(x).
    paths = {(x, y if adaptive else 0, y, 0): (x + 1 if y == 0 else 3 - x)
             for x in range(3) for y in range(2)}
    for _ in range(n):
        nxt = defaultdict(int)
        for (x, prev, y, total), count in paths.items():
            for xp, last, yp, step, w in updates[x, prev, y]:
                nxt[xp, last, yp, total + step] += count * w
        paths = nxt
    law = defaultdict(int)
    for (_, _, _, s), w in paths.items():
        law[s] += w
    mass = 12 * denom ** n
    assert sum(law.values()) == mass
    mean = F(sum(s * w for s, w in law.items()), unit * mass)
    assert mean <= n * sum(g) / 3
    if not adaptive:
        assert mean == n * sum(g) / 3

    # Each tail threshold on the exact score grid; exponential comparison
    # in double precision. Also inspect the MGF at several parameters.
    running = 0
    for s in sorted(law, reverse=True):
        if s <= 0:
            break
        running += law[s]
        tbar = s / (unit * n)
        assert running / mass <= exp(-n * tbar ** 2 / 32) + 1e-12
        if not moving:
            assert running / mass <= exp(-n * tbar ** 2 / (2 * (1 + tbar))) + 1e-12
    for theta in [1 / 64, 1 / 16, 1 / 6, 0.25, 0.5]:
        logmgf = log(sum(w * exp(theta * s / unit) for s, w in law.items()) / mass)
        if theta <= 1 / 6:
            assert logmgf <= 8 * n * theta ** 2 + 1e-12
        if not moving:
            assert logmgf <= n * theta ** 2 / (2 * (1 - theta)) + 1e-12
    print("  motion=%d two_bit_forecast=%d transitions=%d scores=%d mean_S=%s"
          % (moving, adaptive, n, len(law), mean))


def limits():
    n = 64
    variance = sum(F(comb(n, k), 2 ** n) * (k - F(n, 2)) ** 2
                   for k in range(n + 1))
    assert variance == F(n, 4)
    print("Fair bits: n=%d variance=%s" % (n, variance))
    p = 1 - F(1, 2 * n)
    q = 1 - p
    weights = [(p / q) ** i for i in range(n + 1)]
    assert all(w * p == u * q for w, u in zip(weights, weights[1:]))
    labels = [i % 2 for i in range(-1, n)]
    assert sum(a != b for a, b in zip(labels, labels[1:])) == n
    assert p ** n >= F(1, 2) > exp(-n / 32)
    print("Rare start: Pr(S_n=n) >= %.6f vs stationary bound %.6f"
          % (float(p ** n), exp(-n / 32)))
    cycle = (0, 0, 1, 1)
    triples = [(cycle[i - 2], cycle[i - 1], cycle[i]) for i in range(4)]
    assert len({(a, b) for a, b, _ in triples}) == 4
    assert sum(b != c for _, b, c in triples) == 2
    print("Aggregate-only four-cycle: perfect two-bit prediction, S_n/n=1/2")
    assert (ceil(512 * log(20)), ceil(40 * log(20))) == (1534, 120)
    print("Level 0.05 at t=1/4: n=1534 general, n=120 event-only")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are checked.")
    rng = np.random.default_rng(377031)
    hits = sum(int(numerical_case(rng, case)) for case in range(300))
    assert hits > 0
    print("Seed 377031: 300 models (100 event-only, 100 moving, 100 with silent states)")
    print("Models with positive g at some state: %d" % hits)
    print("Exact score distributions (two_bit_forecast=0 uses the hidden state):")
    for moving in (False, True):
        for adaptive in (False, True):
            exact_chain(moving, adaptive)
    limits()
    print("All checks passed.")

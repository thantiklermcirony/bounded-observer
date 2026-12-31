"""Finite synthetic checks for Isolation.md. Python 3.11, NumPy, no file I/O."""

from itertools import permutations, product
from math import sqrt
import numpy as np


rng = np.random.default_rng(534)
grid = (0., .001, .125, .25, .5, .72, .75, .99, .999, 1.)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def equal(a, b):
    np.testing.assert_allclose(a, b, atol=3e-10, rtol=3e-10)


def le(a, b):
    if not a <= b + 3e-10:
        raise AssertionError(f"{a} > {b}")


def sq(a):
    return np.vdot(a, a).real


def draw(shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def fourier(m):
    i = np.arange(m)
    return np.exp(2j*np.pi*np.outer(i, i)/m)/sqrt(m)


def coherence(y):
    return sq(y.sum(axis=0))/len(y)


def memory(y):
    return y.T @ y.conj()


def exchange(y):
    """Rows of y are the memory vectors on the incoming label paths."""
    m, d = y.shape
    f = fourier(m)
    flat = np.ones(m)/sqrt(m)
    equal(adj(f) @ f, np.eye(m))
    old = np.zeros((m, m, d), complex)
    old[:, 0] = y
    transformed = np.einsum("ij,jlk->ilk", f, old)
    swapped = transformed.swapaxes(0, 1)
    issued = np.einsum("ij,jlk->ilk", f, swapped)
    log = f @ y
    equal(issued, flat[:, None, None]*log)
    equal(sq(log[0]), coherence(y))
    equal(memory(log), memory(y))
    equal(memory(issued.reshape(m*m, d)), memory(y))
    equal(issued.reshape(m, -1) @ adj(issued.reshape(m, -1)),
          np.outer(flat, flat))
    for x in range(m):
        equal(np.outer(issued[x].ravel(), issued[x].conj().ravel()),
              np.outer(log.ravel(), log.conj().ravel())/m)


def guessing(m, c):
    return (sqrt(c)+sqrt((m-1)*(1-c)))**2/m


def low(m, c, p):
    a = abs(m*c-1)/sqrt(m*(m-1))
    b = sqrt(m*c*(1-c)/(m-1))
    return p/m + max(0., a*sqrt(p)-b*sqrt(1-p))**2


def shift(m, c):
    d = (m-2)*(1-c)/(m-1)
    return (d+sqrt(d*d+4*c*(1-c)))/2


def family(m, c):
    plus = np.ones((m, m))/m
    return sqrt(c)*plus + sqrt((1-c)/(m-1))*(np.eye(m)-plus)


def probabilities(y, effects):
    rho = memory(y)
    p = sum(np.vdot(v, h @ v).real for v, h in zip(y, effects))
    fresh = np.trace(effects.mean(axis=0) @ rho).real
    return p, fresh


def optimal(m, c, p):
    """Effects attaining the lower endpoint at incoming failure p."""
    a = (m*c-1)/sqrt(m*(m-1))
    b = sqrt(m*c*(1-c)/(m-1))
    t = np.clip(-sqrt(p)*a/b, -sqrt(1-p), sqrt(1-p)) if b else 0.
    plus = np.ones(m)/sqrt(m)
    out = []
    for e in np.eye(m):
        u = (e-plus/sqrt(m))/sqrt(1-1/m)
        v = sqrt(c)*plus + sqrt(1-c)*u
        perp = sqrt(1-c)*plus - sqrt(c)*u
        g = sqrt(p)*v + t*perp
        le(sq(g), 1.)
        out.append(np.outer(g, g))
    return np.array(out)


def endpoints(m, c):
    y = family(m, c)
    equal(sq(y), 1.)
    equal(coherence(y), c)
    equal((y**2).sum(axis=1), np.ones(m)/m)
    equal(sq(np.diag(y)), guessing(m, c))
    # Positive spectral test of the sharp absolute shift.
    pos = []
    for v in y*sqrt(m):
        delta = np.outer(v, v)-memory(y)
        vals, basis = np.linalg.eigh(delta)
        equal(vals[-1], shift(m, c))
        pos.append(basis[:, vals > 1e-13] @ adj(basis[:, vals > 1e-13]))
    p, fresh = probabilities(y, np.array(pos))
    equal(p-fresh, shift(m, c))
    equal(1-low(m, c, 1.), 1-c*c-(1-c)**2/(m-1))
    for p in grid:
        lo = optimal(m, c, p)
        hi = np.eye(m)-optimal(m, c, 1-p)
        equal(probabilities(y, lo), (p, low(m, c, p)))
        equal(probabilities(y, hi), (p, 1-low(m, c, 1-p)))
        le(low(m, c, p), 1-low(m, c, 1-p))


def random_check(m):
    d = 5
    y = draw((m, d))
    y /= np.linalg.norm(y)
    c = coherence(y)
    # A general POVM via a random isometry from the memory.
    w = np.linalg.qr(draw((m*d, d)))[0].reshape(m, d, d)
    povm = adj(w) @ w
    equal(povm.sum(axis=0), np.eye(d))
    g, baseline = probabilities(y, povm)
    equal(baseline, 1/m)
    le(g, guessing(m, c))
    ops = []
    for _ in range(m):
        u = np.linalg.qr(draw((d, d)))[0]
        ops.append((u*rng.random(d)) @ adj(u))
    ops = np.array(ops)
    p, fresh = probabilities(y, ops)
    le(low(m, c, p), fresh)
    le(fresh, 1-low(m, c, 1-p))
    le(abs(p-fresh), shift(m, c))
    if m <= 4:
        # Coherently symmetrize without supplying a physical random setting.
        perms = np.array(list(permutations(range(m))))
        ys = y[perms]/sqrt(len(perms))
        left = ys.transpose(1, 0, 2).reshape(m, -1)
        equal(left @ adj(left), family(m, c) @ adj(family(m, c)))
        sym_p = sym_fresh = 0.
        for branch, order in zip(ys, perms):
            x, z = probabilities(branch, ops[order])
            sym_p += x
            sym_fresh += z
        equal((sym_p, sym_fresh), (p, fresh))


def ceiling(c, both):
    if both:
        return 1. if c <= .75 else (sqrt(.75*c) + sqrt(.25*(1-c)))**2
    return 1. if c <= .5 else .75+.5*sqrt(c*(1-c))


def scores(c, both):
    # For both-at-risk, one column per strategy (digit sent, other guess).
    # Otherwise send the second digit and count a fair probe afterwards.
    pairs = list(product((0, 1), repeat=2))
    if both:
        win = np.array([[ask == sent or pair[ask] == guess
                         for sent, guess in pairs]
                        for pair in pairs for ask in range(2)])
        score = win.astype(float)
    else:
        win = np.array([[pair[0] == guess for guess in range(2)] for pair in pairs])
        score = .5+.5*win
    m, seeds = win.shape
    ratio = win.mean()
    equal(win.mean(axis=0), ratio)
    equal(win.mean(axis=1), ratio)
    y = np.zeros((m, seeds), complex)
    if c >= ratio:
        r = (sqrt(ratio*c)+sqrt((1-ratio)*(1-c)))**2
        y[win] = sqrt(r/win.sum())
        y[~win] = sqrt((1-r)/(~win).sum())
    else:
        y[win] = 1/sqrt(win.sum())
        phase = np.exp(2j*np.arccos(sqrt(c/ratio)))
        for seed in range(seeds):
            accepted = np.flatnonzero(win[:, seed])
            y[accepted[:len(accepted)//2], seed] *= phase
    equal(coherence(y), c)
    equal(sq(y), 1.)
    equal((abs(y)**2).sum(axis=1), 1/m)
    equal((abs(y)**2*score).sum(), ceiling(c, both))
    equal(np.dot((abs(y)**2).sum(axis=0), score.mean(axis=0)), .75)


def deterministic_scores():
    # All deterministic one-bit codes with an optional pre-probe decline.
    pairs = list(product((0, 1), repeat=2))
    best = 0.
    for a, b in product(pairs, repeat=2):
        for actions in product(range(3), repeat=4):
            ans = [(.5 if act == 2 else int((a, b)[act][k] == pair[k]))
                   for pair, act in zip(pairs, actions) for k in range(2)]
            best = max(best, sum(ans)/8)
            le(sum(ans)/8, .75)
    equal(best, .75)


def timing(both, misses, n):
    c = 1-misses
    equal(ceiling(c, both), 29/36)
    le(c**n, .01)
    le(.01, c**(n-1))
    for _ in range(50):
        cs = rng.random(9)
        le(np.mean([ceiling(x, both) for x in cs]), ceiling(cs.mean(), both))
    print(f"{'pair plus probe' if both else 'pair only'}: "
          f"miss >= {misses:.9f}, N={n}, risk <= {c**n:.9f}")


if __name__ == "__main__":
    for m in (2, 3, 4, 8, 16):
        for c in sorted(set(grid + (1/m,))):
            endpoints(m, c)
        y = draw((m, 3))
        exchange(y/np.linalg.norm(y))
        for _ in range(20):
            random_check(m)
        # A coherent Fourier measurement of |0> without correction leaves
        # a maximally entangled output and pointer.
        f = fourier(m)
        uncorrected = adj(f) @ np.diag(f[:, 0])
        equal(uncorrected @ adj(uncorrected), np.eye(m)/m)
        equal(uncorrected @ f, np.eye(m)/sqrt(m))
        print(f"M={m} exchange, guessing, transfer intervals and shifts passed")
    deterministic_scores()
    for both in (False, True):
        for c in grid:
            scores(c, both)
    timing(False, (1-sqrt(77)/9)/2, 367)
    timing(True, (sqrt(29)-sqrt(21))**2/144, 1028)
    print("All finite checks passed.")


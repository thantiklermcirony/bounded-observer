"""R399. Repeated unread binary measurements on finite blocks. NumPy only."""
from itertools import combinations, product
from math import factorial, prod, sin, sqrt

import numpy as np


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=2e-11, atol=2e-11)


def signs(r):
    """All r^2 involutions, checked on the entire matrix-unit basis."""
    j = np.arange(r)
    family = []
    for p, q in product(range(r), repeat=2):
        w = np.zeros((r, r), complex)
        w[(q-j) % r, j] = np.exp(2j*np.pi*p*(j-q/2)/r)
        close(w, w.conj().T)
        close(w @ w, np.eye(r))
        family.append(w)
    for a, b in product(range(r), repeat=2):
        unit = np.zeros((r, r))
        unit[a, b] = 1
        close(np.mean([w @ unit @ w for w in family], axis=0),
              np.eye(r) * (a == b) / r)
    return family


def menu(ranks, mix=True):
    sizes = np.cumsum([0, *ranks])
    blocks = [slice(i, j) for i, j in zip(sizes, sizes[1:])]
    pools = []
    for r in ranks:
        family = signs(r) if mix else [np.eye(r)]
        pools.append([s*w for w in family for s in (-1, 1)])
    v = np.zeros((prod(map(len, pools)), sum(ranks), sum(ranks)), complex)
    for mat, choice in zip(v, product(*pools)):
        for block, w in zip(blocks, choice):
            mat[block, block] = w
    return blocks, (np.eye(sum(ranks))+v)/2


def unread(rho, plus):
    minus = np.eye(plus.shape[-1]) - plus
    return plus @ rho @ plus + minus @ rho @ minus


def launch(h, blocks, a):
    start = np.zeros(h.shape, dtype=complex)
    sl = blocks[a]
    start[sl, sl] = np.eye(sl.stop-sl.start) / (sl.stop-sl.start)
    return start


def readout(rho, sl):
    p = np.trace(rho[..., sl, sl], axis1=-1, axis2=-2).mean()
    close(p.imag, 0)
    return p.real


def propagate(h, t):
    e, w = np.linalg.eigh(h)
    return (w * np.exp(-1j*t*e)) @ w.conj().T


def probability(h, experiment, n, a, b, t):
    blocks, plus = experiment
    u = propagate(h, t)
    rho = launch(h, blocks, a)
    for step in range(n):
        if step:
            rho = unread(rho, plus)
        rho = u @ rho @ u.conj().T
    return readout(rho, blocks[b])


def coefficients(h, experiment, n, a, b, degree):
    """Power series directly from the density equation, including the reads."""
    blocks, plus = experiment
    coeff = [launch(h, blocks, a)] + [np.zeros_like(h, dtype=complex)] * degree
    for step in range(n):
        if step:
            coeff = [unread(x, plus) for x in coeff]
        out = [x.copy() for x in coeff]
        for k, x in enumerate(coeff):
            for j in range(1, degree-k+1):
                x = -1j*(h @ x-x @ h)/j
                out[k+j] += x
        coeff = out
    return np.array([readout(x, blocks[b]) for x in coeff])


def factor(n, k):
    return 2**(1-n) * sum(
        prod(int(x)**2 for x in np.diff([0, *cuts, n]))
        for cuts in combinations(range(1, n), k-1))


def graph(h, blocks, a, b):
    """Shortest weighted sum by powers of a nonnegative adjacency matrix."""
    mass = np.array([[np.linalg.norm(h[j, i])**2/(i.stop-i.start)
                      for j in blocks] for i in blocks])
    np.fill_diagonal(mass, 0)
    power = np.eye(len(blocks))
    for k in range(1, len(blocks)):
        power = power @ mass
        if power[a, b] > 1e-12:
            return k, power[a, b]
    return None, 0


def destructive():
    h = np.array([[0, 1, 1, 0], [1, 0, 0, 1],
                  [1, 0, 0, -1], [0, 1, -1, 0]])
    close(h @ h, 2*np.eye(4))
    exp = menu([1]*4)
    close(coefficients(h, exp, 2, 0, 3, 4), [0, 0, 0, 0, 1])
    for t in (.07, .3, 1.4):
        close(propagate(h, 2*t)[3, 0], 0)
        close(probability(h, exp, 2, 0, 3, t), sin(sqrt(2)*t)**4/4)
    print("Signed diamond: free arrival zero, one unread test gives t^4 coefficient 1.")


def hidden_chain():
    h = np.diag(np.ones(3), 1)
    h = h + h.T
    u = np.eye(4)
    u[1:3, 1:3] = np.array([[1, 1], [1, -1]])/sqrt(2)
    g = u @ h @ u.T
    exp = menu([1]*4)
    assert [graph(x, exp[0], 0, 3)[0] for x in (h, g)] == [3, 2]
    ends = np.ix_([0, 3], [0, 3])
    for t in (.07, .3, 1.4):
        close(propagate(h, t)[ends], propagate(g, t)[ends])
    for x in (h, g):
        close(coefficients(x, exp, 1, 0, 3, 6), [0]*6+[1/36])
    close(coefficients(h, exp, 2, 0, 3, 4), np.zeros(5))
    close(coefficients(g, exp, 2, 0, 3, 4), [0]*4+[.25])
    print("Hidden chain: distances 3 and 2, equal free endpoint signals.")
    print("One interior read: t^4 coefficients 0 and 1/4.")


def dimers():
    h = np.zeros((7, 7))
    for i in (0, 2, 4):
        h[i, i+1] = h[i+1, i] = 1
    ranks = [1, 2, 2, 1, 1]
    exp = menu(ranks)
    scalar = menu(ranks, mix=False)
    d, mass = graph(h, exp[0], 0, 3)
    assert d == 3
    close(mass*factor(3, d), 1/16)
    close(coefficients(h, exp, 3, 0, 3, 6), [0]*6+[1/16])
    for t in (.07, .3, 1.4):
        for n in (1, 2):
            close(probability(h, exp, n, 0, 3, t), 0)
        close(probability(h, scalar, 3, 0, 3, t), 0)
        close(probability(h, exp, 3, 0, 3, t), sin(t)**6/16)
    print("Three dimers: two interruptions necessary, bound attained at 1/16.")
    # B=1, w=1/2. Check both extremes of the allowed root-probability error.
    t, n = .01, 3
    cut = [sqrt(factor(n, k)*.5**k)*t**k for k in range(1, n+1)]
    for k, scale in enumerate(cut, 1):
        assert (n*t)**(k+1)/factorial(k+1) <= scale/4
    eps = min(cut)/8
    for b in (1, 2, 3, 4):
        root = sqrt(max(0, probability(h, exp, n, 0, b, t)))
        for perturbation in (-eps, eps):
            answer = next((k for k, s in enumerate(cut, 1)
                           if root+perturbation > s/2), None)
            assert answer == graph(h, exp[0], 0, b)[0]
    print("Finite thresholds at t=0.01: 1, 2, 3, beyond 3. Root tolerance %.4g." % eps)


def rectangular():
    ranks = [2, 1, 2, 1, 1]
    exp = menu(ranks)
    h = np.diag(np.arange(7)/5).astype(complex)
    for i, j, x in [(0, 2, 1), (1, 2, .5j), (0, 3, .5), (1, 4, 1),
                    (2, 3, .5j), (2, 5, 1), (3, 5, 1), (4, 5, 1j),
                    (5, 6, 1)]:
        h[i, j], h[j, i] = x, np.conjugate(x)
    n = 4
    d, mass = graph(h, exp[0], 0, 4)
    assert d == 3
    c = coefficients(h, exp, n, 0, 4, 7)
    back = coefficients(h, exp, n, 4, 0, 7)
    close(c[:6], 0)
    close(2*c, (-1)**np.arange(8)*back)
    bound = mass*factor(n, d)
    assert c[6] > bound > 0 and abs(c[7]) > 1e-4
    close(2*probability(h, exp, n, 0, 4, .23), probability(h, exp, n, 4, 0, -.23))
    print("Complex unequal ranks: t^6 coefficient %.6f >= %.6f, reversal through t^7."
          % (c[6], bound))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    for rank in range(1, 7):
        signs(rank)
    print("Hermitian signs and uniform mixing on all matrix units: ranks 1 through 6.")
    destructive()
    hidden_chain()
    dimers()
    rectangular()

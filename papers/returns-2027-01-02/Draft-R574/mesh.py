"""R574. From a single stream of return counts to the pinned scale covariance.

Run python mesh.py with assertions, NumPy, SciPy, conformal.py and
tables572.py. Forward path probabilities use Voronoi facets. The held-out
reference uses the angular Hessian. All inputs and observations are synthetic.
"""
from bisect import bisect_right
from itertools import chain

import numpy as np
from scipy.stats import beta

from conformal import triangulate

if not __debug__:
    raise RuntimeError("Enable assertions")

SCALE = 1.5
CYCLES = 400_000
# Five binomial parameters per dimension, two dimensions. The two hit
# events together also define one conditional parameter per dimension.
ERROR = .01/10


def compare(x, y):
    np.testing.assert_allclose(x, y, rtol=2.e-8, atol=2.e-11)


def relative(x, y):
    return np.linalg.norm(x-y)/np.linalg.norm(y)


def base(d, n, seed):
    # Identical coordinates to the R573 inversion.
    rng = np.random.default_rng(seed)
    M = np.linalg.cholesky(np.eye(d)-np.ones((d, d))/(d+1))
    M = M @ (np.eye(d)+rng.normal(size=(d, d))*.025)
    return rng.random((n, d)) @ M, M


def room(X, M):
    edges, dual, local, idx, _ = triangulate(X, M)
    n, d = X.shape
    mass = np.zeros(n)
    W = np.zeros((n, n))
    C = np.zeros((len(edges), n))
    for e, (l, r) in enumerate(edges):
        i, j = l[0], r[0]
        v = X[j]-X[i]+np.array(r[1:]) @ M
        q = v @ v
        w = dual[l, r]/np.sqrt(q)
        # A translated self-edge contributes both pyramids to the cell.
        for a, b in ((i, j), (j, i)):
            mass[a] += w*q/(2*d)
            if a != b:
                W[a, b] += w
            C[e, a] += q
    compare(mass.sum(), abs(np.linalg.det(M)))
    # Zero translation phase, all local angular terms, including loop edges.
    blocks = C[idx]
    precision = (blocks.transpose(0, 2, 1) @ (local @ blocks)).sum(axis=0)
    return edges, mass, W, precision


def combine(x, y):
    edges, mx, wx, hx = x
    assert edges == y[0]
    n = len(mx)
    # An explicit design choice using only the base Voronoi masses.
    port = int(mx.argmin())
    rest = np.delete(np.arange(n), port)
    marker = int(rest[0])
    size = 2*n-1
    mass = np.zeros(size)
    W = np.zeros((size, size))
    held = np.zeros_like(W)
    for b, (_, m, w, h) in enumerate((x, y)):
        ids = np.empty(n, int)
        ids[port] = 0
        ids[rest] = 1+b*(n-1)+np.arange(n-1)
        mass[ids] += m
        W[np.ix_(ids, ids)] += w
        held[np.ix_(ids, ids)] += h
    dt = .9*np.min(mass/W.sum(axis=1))
    P = dt*W/mass[:, None]
    P[np.diag_indices(size)] = 1-P.sum(axis=1)
    assert P.min() >= 0 and np.diag(P).min() > .0999
    compare(P.sum(axis=1), 1)
    compare(P.T*mass, P*mass[:, None])
    assert np.linalg.eigvalsh(held[1:, 1:]).min() > 0
    return port, marker, P, mass, dt, held[1:, 1:]


def moments(P):
    """Two first-step recursions with one visit at the current state."""
    e, K = P[0, 1:], P[1:, 1:]
    I = np.eye(len(K))
    V = np.linalg.solve(I-K, I)
    continuation = K @ V
    R = I[:, :, None]*I[:, None, :]
    R += I[:, :, None]*continuation[:, None, :]
    R += continuation[:, :, None]*I[:, None, :]
    second = np.linalg.solve(I-K, R.reshape(len(K), -1))
    return e @ V, (e @ second).reshape(K.shape)


def hit(P, marker):
    # Marker is numbered among all nonport sites, from zero.
    lhs = np.eye(len(P)-1)-P[1:, 1:]
    rhs = np.eye(len(lhs))[marker]
    lhs[marker] = rhs
    return P[0, 1:] @ np.linalg.solve(lhs, rhs)


def scaled_inverse(mu, second, gain):
    assert np.all(mu > 0)
    return gain*(second+np.diag(mu))/(2*np.outer(mu, mu))


def stream(P, seed):
    # One trajectory, ending only on a completed return to the port.
    rng = np.random.default_rng(seed)
    cdf = P.cumsum(axis=1)
    for i, row in enumerate(P):
        cdf[i, np.flatnonzero(row)[-1]:] = 1.
    cdf = cdf.tolist()
    draws = chain.from_iterable(iter(lambda: rng.random(65536).tolist(), None))
    n = len(P)-1
    visits = np.empty((CYCLES, n), float)
    for k in range(CYCLES):
        row = [0]*n
        state = bisect_right(cdf[0], next(draws))
        while state:
            row[state-1] += 1
            state = bisect_right(cdf[state], next(draws))
        visits[k] = row
    return visits


def interval(successes, trials, error=ERROR):
    # Two-sided exact binomial interval, rounded only for display.
    a = error/2
    low = np.where(successes == 0, 0., beta.ppf(a, successes, trials-successes+1))
    high = np.where(successes == trials, 1., beta.ppf(1-a, successes+1, trials-successes))
    return low, high


def binary_inverse(visits, gain, held):
    # Every site contributes one presence flag per excursion. The diagonal
    # of the union table is the list of individual hit probabilities.
    flags = (visits > 0).astype(float)
    joint = flags.T @ flags
    counts = np.diag(joint)
    union = counts[:, None]+counts[None, :]-joint
    assert np.all(union > 0)
    h = union/CYCLES
    # Independent confidence family for both matrices, 55+78 entries.
    lo, hi = interval(union, CYCLES, .01/(55+78))
    assert np.all(lo > 0)

    def root(total, single):
        q = np.maximum(0., total/np.diag(single)[None, :]-1)
        return np.sqrt(q*q.T)

    estimate = gain*(1-root(h, h))/h
    lower = gain*np.maximum(0., 1-root(hi, lo))/hi
    upper = gain*(1-root(lo, hi))/lo
    # The diagonal uses exactly the same event in all three places.
    np.fill_diagonal(lower, gain/np.diag(hi))
    eps = np.linalg.norm(np.maximum(abs(estimate-lower), abs(estimate-upper)))
    eps /= np.linalg.norm(lower)
    assert np.all((held >= lower-1.e-11) & (held <= upper+1.e-11))
    assert relative(estimate, held) <= eps
    print("  presence-only covariance relative error %.6f, 99%% upper bound %.6f"%
          (relative(estimate, held), eps))


def run(d, n, seed):
    X, M = base(d, n, seed)
    x, y = room(X, M), room(SCALE*X, SCALE*M)
    port, marker, P, mass, dt, precision = combine(x, y)
    kappa = {3: 2, 4: 6}[d]
    gain = dt/(mass[0]*kappa)
    mu, second = moments(P)
    compare(mu, mass[1:]/mass[0])
    pinned = np.linalg.inv(precision)
    recovered = scaled_inverse(mu, second, gain)
    compare(recovered, pinned)
    bad = gain*second/(2*np.outer(mu, mu))
    compare(pinned-bad, np.diag(dt/(2*kappa*mass[1:])))
    h = n-1
    side = np.repeat([-1, 1], h)
    e = P[0, 1:]
    a = e.reshape(2, h).sum(axis=1)
    D0 = (e*P[1:, 0]).reshape(2, h).sum(axis=1)
    score = np.sum((side*e*P[1:, 0])[:, None]*(side*e)[None, :])
    compare(score, a[0]*D0[0]*(SCALE**(d-2)-1)*(SCALE**(d-4)-1))
    compare(a[1]/a[0], SCALE**(d-2))
    compare(D0[1]/D0[0], SCALE**(d-4))
    compare(mu[h:].sum()/mu[:h].sum(), SCALE**d)
    hits = np.array([hit(P, j) for j in (0, h)])
    compare(hits, gain/np.diag(pinned)[[0, h]])
    compare(hits[1]/hits[0], SCALE**(d-2))
    print("d", d, "sites", n, "edges", len(x[0]), "port", port, "marker", marker)
    print("  dt %.9f port mass %.9f kappa %d gain %.9f"%(dt, mass[0], kappa, gain))
    print("  ratios mass %.6f entry %.6f immediate %.6f marker %.6f"%(
        mu[h:].sum()/mu[:h].sum(), a[1]/a[0], D0[1]/D0[0], hits[1]/hits[0]))
    assert relative(recovered, pinned) < 1.e-8
    print("  population covariance relative error below 1e-8, omit repeat term %.6f"%
          relative(bad, pinned))
    visits = stream(P, seed+10000)
    sample = visits.mean(axis=0)
    estimate = scaled_inverse(sample, visits.T @ visits/CYCLES, gain)
    rel = relative(estimate, pinned)
    print("  ticks", int(visits.sum())+CYCLES, "returns", CYCLES,
          "sample covariance relative error %.6f"%rel)
    print("  estimated arm mass ratio %.6f, mean visit vector error %.6f"%(
        sample[h:].sum()/sample[:h].sum(), relative(sample, mu)))
    binary_inverse(visits, gain, pinned)
    # A three-tick score from disjoint pairs of cycles. A port hold scores zero.
    signs = np.sign(visits @ side)
    scores = signs[::2]*signs[1::2]*(visits[::2].sum(axis=1) == 1)
    count = np.array([(scores == s).sum() for s in (1, -1)])
    plus, minus = [interval(c, len(scores)) for c in count]
    low, high = plus[0]-minus[1], plus[1]-minus[0]
    print("  three-tick true %.7f sample %.7f band [%.7f, %.7f]"%(
        score, scores.mean(), low, high))
    assert low <= score <= high
    successes = (visits[:, [0, h]] > 0).sum(axis=0)
    for c, p in zip(successes, hits):
        l, u = interval(c, CYCLES)
        assert l <= p <= u
    ql, qu = interval(successes[1], successes.sum())
    odds = successes[1]/successes[0]
    print("  hit counts", *successes, "sample marker odds %.6f band [%.6f, %.6f]"%(
        odds, ql/(1-ql), qu/(1-qu)))
    assert ql/(1-ql) <= hits[1]/hits[0] <= qu/(1-qu)
    assert rel < .1


if __name__ == "__main__":
    run(3, 6, 572840)
    run(4, 7, 573840)
    print("Separate 99% families for scores and markers, and for both presence matrices")

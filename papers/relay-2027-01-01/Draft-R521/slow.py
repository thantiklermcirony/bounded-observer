"""Slow switching, a three-time audit and finite observation costs.

Python 3.11 and NumPy. Run python -B slow.py without optimization.
All finite risk bounds use integers or rational arithmetic. Synthetic data only.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt

import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-12, rtol=2e-12)


def gap(t, pi, p, lag=1, ignored=1):
    left = (pi*p)@np.linalg.matrix_power(t, lag)
    return left@(p-np.linalg.matrix_power(t, ignored)@p)


def check_bounds():
    rng = np.random.default_rng(521)
    for size in range(2, 10):
        for _ in range(24):
            r = rng.random((size, size))
            r /= r.sum(axis=1)[:, None]
            t = (np.eye(size)+r)/2
            pi = np.linalg.solve(t.T-np.eye(size)+np.ones_like(t), np.ones(size))
            close(pi@t, pi)
            close(pi.sum(), 1)
            p = rng.random(size)
            h = max(1-np.diag(t))
            d = (pi*p)@(p-t@p)
            g = gap(t, pi, p)
            close(g, (pi*p)@(p-r@r@p)/4)
            assert (1-2*h)*d-1e-12 <= g <= (1+2*h)*d+1e-12
            for m in (2, 4, 9):
                assert abs(gap(t, pi, p, ignored=m)-m*d) <= h*m*(m+1)*d+1e-12
    print("192 stationary chains, including nonreversible examples, passed the gap checks")

    pi = np.ones(3)/3
    for u in (.05, .005, .0005):
        t = np.array([[.5-u, .5, u], [.5, .5-u, u], [u, u, 1-2*u]])
        b = sqrt((1+u)/(9*(1-3*u)))
        p = .5+(np.array([1., -1., 0.])+b*np.array([1., 1., -2.]))/4
        assert len(np.unique(p)) == 3 and 0 < p.min() < p.max() < 1
        close(pi@t, pi)
        close(gap(t, pi, p), 0)
        assert gap(t, pi, p, lag=2) > 0
        print(f"three-state boundary   h={.5+u:.4f}   gap(1)=0   gap(2)={gap(t, pi, p, lag=2):.10f}")


def lagged_score():
    p = np.array([.12, .55, .89])
    pi = np.array([.27, .34, .39])
    alpha = .97
    t = alpha*np.eye(3)+(1-alpha)*np.tile(pi, (3, 1))
    var = pi@(p-pi@p)**2
    obs = [1-p, p]
    for m in [1, 2, 12, 90]:
        middle = np.linalg.matrix_power(t, m)
        means = np.zeros(3)
        for a, b, c, d in product((0, 1), repeat=4):
            mass = obs[a]*(t@(obs[b]*(middle@(obs[c]*(t@obs[d])))))
            means += (a-d)*(b-c)*mass
        close(means, alpha*(1-alpha**m)*(var+(p-pi@p)**2))
        close(pi@means, 2*gap(t, pi, p, ignored=m))
    print("four-reading score   4 lags x 3 starting states verified by all 16 outcomes")


def cyclic_case():
    for r in range(2, 9):
        p = np.full(r, .25)
        p[0] = .75
        def word(bits, times):
            levels = p[(np.arange(r)[:, None]+np.array(times)[None, :]) % r]
            return np.prod(np.where(bits, levels, 1-levels), axis=1).mean()
        for k in range(2, r):
            times = np.arange(k)
            for bits in product((0, 1), repeat=k):
                for j in range(1, k):
                    close(word(bits, times), word(bits, times+(times >= j)))
        a = np.array([[word([1, 1], [0, i+j+1]) for i in range(r)] for j in range(r)])
        assert np.linalg.matrix_rank(a) == r
        close(word([1, 1], [0, r])-word([1, 1], [0, r-1]), .25/r)
    print("rotating marker   ranks 2 through 8 passed every shorter one-gap check")


def power_bound(base, n, upper):
    scale = 10**24
    assert scale % base.denominator == 0
    value = int(scale*base)
    result = scale
    offset = scale-1 if upper else 0
    while n:
        if n & 1:
            result = (result*value+offset)//scale
        value = (value*value+offset)//scale
        n //= 2
    return F(result, scale)


CAPS = [(10000, 29444, 65, 456, F(46, 1000)),
        (100000, 294444, 65, 4533, F(19, 1000)),
        (1000000, 2944439, 81, 36354, F(276, 10000))]


def same_bound(inv, length, blocks, switch, upper):
    """Directed bounds for every window getting the same majority label."""
    scale = 10**24
    r = int(switch)
    trans = np.array([[inv-r, r], [r, inv-r]], dtype=object)
    z = np.diag([3, 1]).astype(object)@trans
    o = np.diag([1, 3]).astype(object)@trans
    counts = np.eye(2, dtype=object)[None, :, :]
    for _ in range(length):
        new = np.zeros((len(counts)+1, 2, 2), dtype=object)
        new[:-1] += counts@z
        new[1:] += counts@o
        counts = new
    den = (4*inv)**length
    assert all(v == den for v in counts.sum(axis=(0, 2)))
    cut = (length+1)//2
    a = counts[:cut].sum(axis=0)
    assert np.array_equal(a[::-1, ::-1], counts[cut:].sum(axis=0))
    # Start in a fair hidden bit. Complement symmetry cancels the factor two.
    a = (a*scale+(den-1 if upper else 0))//den
    offset = scale-1 if upper else 0
    out = np.eye(2, dtype=object)*scale
    while blocks:
        if blocks & 1:
            out = (out@a+offset)//scale
        a = (a@a+offset)//scale
        blocks //= 2
    return F(int(out.sum()), scale)


def certificate():
    print("h          lower n   L    blocks   upper n    false alarm <=   miss <=")
    for inv, lower, length, blocks, fallback in CAPS:
        h = F(1, inv)
        n = blocks*length
        assert length % 2 == 1
        assert power_bound(1-h, lower-2, False) > F(1, 19)
        assert power_bound(1-h, lower-1, True) <= F(1, 19)
        alarm = 1-(1-fallback)*same_bound(inv, length, blocks, False, False)
        miss = (1-fallback)*same_bound(inv, length, blocks, True, True)
        assert max(alarm, miss) < F(1, 20)
        def round_up(value):
            digits = -(-value*10**10//1)
            return f"0.{digits:010d}"
        print(f"{float(h):.0e}   {lower:10d} {length:3d} {blocks:8d} {n:9d}"
              f"    {round_up(alarm)}   {round_up(miss)}")


def simulate(h, length, blocks, fallback, runs=4096):
    # Draw geometric runs and binomial window counts. Starting low is
    # equivalent to a stationary fair initial bit by complement symmetry.
    rng = np.random.default_rng(5212026)
    n = blocks*length
    batch = 128
    assert runs % batch == 0
    misses = alarms = 0
    for _ in range(runs//batch):
        delta = np.zeros((batch, blocks+1), dtype=np.int64)
        t = rng.geometric(h, size=batch)
        sign = 1
        while (t < n).any():
            rows = np.flatnonzero(t < n)
            whole, after = np.divmod(t[rows], length)
            delta[rows, whole] += sign*(length-after)
            delta[rows, whole+1] += sign*after
            t[rows] += rng.geometric(h, size=len(rows))
            sign = -sign
        high = np.cumsum(delta[:, :-1], axis=1)
        assert high.min() >= 0 and high.max() <= length
        count = rng.binomial(high, .75)+rng.binomial(length-high, .25)
        label = 2*count > length
        changed = np.any(label != label[:, :1], axis=1)
        misses += np.count_nonzero(~changed & (rng.random(batch) >= fallback))
        null = 2*rng.binomial(length, .25, size=(batch, blocks)) > length
        changed = np.any(null != null[:, :1], axis=1)
        alarms += np.count_nonzero(changed | (rng.random(batch) < fallback))
    print(f"simulation only   h={h:g}   {runs} sequences per hypothesis"
          f"   false alarms={alarms}   misses={misses}")


if __name__ == "__main__":
    check_bounds()
    cyclic_case()
    lagged_score()
    certificate()
    simulate(1e-5, 65, 4533, .019)

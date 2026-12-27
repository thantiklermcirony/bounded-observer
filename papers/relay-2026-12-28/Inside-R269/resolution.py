"""Finite tables from ideal gap outcomes. NumPy only, durations in units of D."""

import os
if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"

import numpy as np


def weights(m):
    j = np.arange(m+1)
    b = np.where(j, np.sqrt(2.), 1.)
    r = np.maximum(1., np.hypot(j[:, None], j))
    return np.outer(b, b)/r


def table(x, y, prob, m):
    k = np.pi*np.arange(m+1)[:, None]
    return (np.cos(k*x)*prob) @ np.cos(k*y).T


def invisible(m):
    # Trapezoid weights with alternating signs. All k=0,...,m cancel.
    n = m+1
    x = np.arange(n+1)/n
    signed = 2*(-1.)**np.arange(n+1)/n
    signed[[0, -1]] *= .5
    P, Q = np.maximum(signed, 0), np.maximum(-signed, 0)
    assert abs(P.sum()-1.) < 1e-14 and abs(Q.sum()-1.) < 1e-14
    err = np.max(abs(table(x, .4+0*x, signed, m)))
    assert err < 3e-13
    # The sawtooth is a Lipschitz witness. Cumulative differences give a
    # nearest-neighbour transport of exactly the same cost.
    witness = (-1.)**np.arange(n+1)/(2*n)
    lower = witness @ signed
    upper = np.sum(abs(np.cumsum(signed)[:-1]))/n
    assert abs(lower-1/n) < 1e-14 and abs(upper-lower) < 1e-14
    return lower


def simplex(z):
    # Subtract a common threshold and clip to obtain a probability vector.
    v = np.sort(z)[::-1]
    theta = (np.cumsum(v)-1)/np.arange(1, v.size+1)
    return np.maximum(z-theta[np.flatnonzero(v > theta)[-1]], 0)


def fit(data, w):
    # One finite feasible estimate. No convergence assumption enters the bound.
    modes = data.shape[0]
    n = 2*modes
    x = (np.arange(n)+.5)/n
    F = np.cos(np.pi*np.outer(np.arange(modes), x))
    scale = np.ones(modes)*2/n
    scale[0] = 1/n
    inverse = F.T*scale
    initial = inverse @ data @ inverse.T
    state = simplex(np.r_[initial.ravel(), 1.-data[0, 0]])
    y = state.copy()
    step = 1/(n*n*np.max(w)**2)
    for k in range(360):
        residual = F @ y[:-1].reshape(n, n) @ F.T-data
        grad = F.T @ (residual*w**2) @ F
        nxt = simplex(y-step*np.r_[grad.ravel(), 0.])
        y = nxt+(k/(k+3))*(nxt-state)
        state = nxt
    assert min(state) >= 0 and abs(state.sum()-1) < 1e-12
    grid = state[:-1].reshape(n, n)
    return x, grid, F @ grid @ F.T


def sample(rng, target, count):
    # A miss contributes zero. Hits contribute +1 or -1.
    mass = target[0, 0]
    hits = rng.binomial(count, mass)
    same = rng.binomial(hits, np.clip((1+target/mass)/2, 0., 1.))
    return (2*same-hits)/count


def replay(m, rng):
    x = np.array([.14, .17, .36, .73, .82])
    y = np.array([.72, .15, .42, .39, .86])
    p = np.array([.09, .18, .21, .22, .14])
    target = table(x, y, p, m)
    w = weights(m)
    shots = m**4
    count = np.ceil((shots-w.size)*w/w.sum()).astype(int)
    assert np.min(count) > 0 and count.sum() <= shots
    data = sample(rng, target, count)
    t, grid, fitted = fit(data, w)
    noise = np.linalg.norm((data-target)*w)
    gap = np.linalg.norm((fitted-data)*w)
    direct = np.linalg.norm((fitted-target)*w)
    assert direct <= noise+gap+1e-12
    bound = min(2., 6/(m//2+1)+np.sqrt(1+2/np.pi**2)*(noise+gap))
    # Distance to the five true sites, capped at one with miss score zero.
    cost = np.ones_like(grid)
    for a, b in zip(x, y):
        cost = np.minimum(cost, abs(t[:, None]-a)+abs(t-b))
    test = max(abs(grid.sum()-p.sum()), np.sum(cost*grid))
    assert test <= bound+1e-12
    print(f"{m:3d} {w.size:8d} {count.sum():10d} {noise:11.6f} {gap:10.6f}"
          f" {test:11.6f} {bound:11.6f} {invisible(m):11.6f}")


def binary_bound(rng):
    # Check the summed KL inequality for arbitrary binary queries including
    # queries with highly unbalanced probabilities.
    cases = 0
    for m in (4, 16, 64, 256):
        for scale in (1., .075, 1.e-5):
            for _ in range(50):
                g = rng.random((2, m))*scale
                signs = rng.choice([-1., 1.], size=m)
                diff = signs*(g[0]-g[1])/(2*m)
                u = np.mean(g)+.5*np.sum(diff)
                v = u-diff
                kl = u*np.log(u/v)+(1-u)*np.log((1-u)/(1-v))
                assert kl.sum() <= 4/m+1.e-11
                cases += 1
    print(cases, "binary-query checks of the summed information bound")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rng = np.random.default_rng(269)
    print("Synthetic gap scores, five atoms and 16% misses. D=1.")
    print("  m settings   launches       noise   residual  test lower  W upper  blind pair")
    for m in (8, 16, 32, 64):
        replay(m, rng)
    binary_bound(rng)

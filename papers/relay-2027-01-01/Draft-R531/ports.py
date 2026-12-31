"""Inside.md: synthetic star tests and sample bounds. Python 3.11+, NumPy.
No trial data, simulation, file writes or network access.
"""
from fractions import Fraction as F
from math import ceil, comb, log, log1p, sqrt

import numpy as np

TOL = 2e-11


def same(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=TOL)


def signs(bits):
    return 1 - 2 * ((np.arange(1 << bits)[:, None] >> np.arange(bits)) & 1)


def cost(n, h=1):
    return (1 - np.sqrt(1 - 8*h/(9*n))) / 2


def best(n):
    return cost(n) / (1 + cost(n))


def star(n, tau):
    eye = np.eye(n+1)
    patterns = {(0, 0, 0)}
    for i in range(1, n+1):
        for j in range(3):
            patterns.add(tuple(i if r == j else 0 for r in range(3)))
    assert len(patterns) == 3*n + 1
    words = signs(n)
    psi = (eye[0] + words @ eye[1:] / sqrt(n)) / sqrt(2)
    same((psi**2).sum(axis=1), 1)
    effects = {}
    for y in (1, -1):
        rows = eye[0]/sqrt(2*n) + y*eye[1:]/sqrt(2)
        effects[y] = (1-tau)*rows[:, :, None]*rows[:, None, :]
        same((1-tau)*(psi @ rows.T)**2, (1-tau)/n*(words == y))
    same(tau*eye + sum(effects.values()).sum(axis=0), eye)
    return effects


def exhaustive(n):
    """All raw sign tables, both anchor orientations, every possible fresh word."""
    raw = signs(3*(n+1)).reshape(-1, 3, n+1)
    anchors = raw[:, :, 0]
    z = anchors.prod(axis=1)
    d = raw[:, :, 1:] * anchors[:, :, None]
    h = (d.max(axis=1) != d.min(axis=1)).sum(axis=1)
    bad = (z < 0) | (h > 0)
    for s in (1, -1):
        for split in range(n+1):
            count = 4 * comb(n, split) * 6**split * 2**(n-split)
            assert np.count_nonzero((z == s) & (h == split)) == count
    assert (~bad).sum() == 4 * 2**n
    eye = np.eye(n+1)
    for tau in (0.01, best(n), 1/(n+1)):
        effects = star(n, tau)
        gamma = min(tau, (1-tau)*cost(n))
        assert gamma <= best(n) + TOL
        # Direct losses use actual triples of returned signs with no ratios.
        loss = (tau*(z < 0))[:, None, None] * eye
        for j in range(3):
            responses = raw[:, j, 1:] * np.delete(anchors, j, axis=1).prod(axis=1)[:, None]
            same(responses, z[:, None]*d[:, j])
            for y, effect in effects.items():
                loss += np.einsum("wi,iab->wab", (responses != y)/3, effect)
        mu = z[:, None]*d.mean(axis=1)
        norm = np.linalg.norm(mu, axis=1)
        same(norm**2, n-8*h/9)
        center = tau*(z < 0) + (1-tau)/2
        expected = np.repeat(center[:, None], n+1, axis=1)
        expected[:, 0] -= (1-tau)*norm/(2*sqrt(n))
        expected[:, -1] += (1-tau)*norm/(2*sqrt(n))
        same(np.linalg.eigvalsh(loss), expected)
        state = (eye[0] + (mu/norm[:, None]) @ eye[1:])/sqrt(2)
        minimum = tau*(z < 0) + (1-tau)*cost(n, h)
        same(np.einsum("wij,wj->wi", loss, state), minimum[:, None]*state)
        same(expected[:, 0], minimum)
        same(minimum[~bad], 0)
        same(minimum[bad].min(), gamma)
        same(minimum[(z < 0) & (h == 0)], tau)
        same(minimum[(z > 0) & (h == 1)], (1-tau)*cost(n))
        # Operator inequality for each (table,U) before any averaging.
        for u in signs(n):
            error = sum(effect[u != y].sum(axis=0) for y, effect in effects.items())
            joint = np.linalg.eigvalsh(loss + error)[:, 0]
            wrong = (d != u).any(axis=(1, 2))
            assert np.all(joint >= gamma*wrong - TOL)
            mismatches = (d[~bad, 0] != u).sum(axis=1)
            same(joint[~bad], (1-tau)*(1-np.sqrt(1-mismatches/n)))
    print(f"n={n}: {len(raw)} raw tables, {len(raw)*2**n} table-word pairs per anchor choice")


def sample_plans():
    """Exact rational bracketing of the first T passing the indicated bound."""
    n, b = 16, F(1, 20)
    gamma = best(n)
    star(n, gamma)  # All 65,536 calibrated states at the optimal anchor.
    lo, hi = F(1389164573, 10**11), F(1389164574, 10**11)
    # sqrt(17/18) = (1-3*gamma)/(1-gamma), decreasing in gamma.
    assert 0 < lo < hi < F(1, 3)
    assert ((1-3*hi)/(1-hi))**2 < F(17, 18) < ((1-3*lo)/(1-lo))**2
    assert lo < gamma < hi
    print(f"n=16: 49 patterns, gamma={gamma:.13f}, bad limit at loss 1/10000={0.0001/gamma:.6%}")
    for k, slope, target in ((0, F(1), 6628), (5, F(2, 3), 21803)):
        T = ceil(log(.01/3**k)/log1p(-gamma*float(b*slope)))
        assert T == target
        upper = 1 - slope*b*lo
        lower = 1 - slope*b*hi
        assert 100*3**k * upper.numerator**T <= upper.denominator**T
        assert 100*3**k * lower.numerator**(T-1) > lower.denominator**(T-1)
        bound = 3**k * (1-gamma*float(b*slope))**T
        print(f"b=0.05 k={k}: T={T}, joint event bound={bound:.10f}")


if __name__ == "__main__":
    for size in (1, 2, 3):
        exhaustive(size)
    sample_plans()

"""R424. Exact enumeration of configurations at small size in floating point.
Python 3.11 and NumPy. No Monte Carlo or external data.
"""
from itertools import combinations
from math import exp, log, sqrt
import numpy as np


def kl(p, q):
    return p*log(p/q) + (1-p)*log((1-p)/(1-q))


def count_distribution(weights, columns, n):
    return np.bincount(columns.astype(int), weights=weights, minlength=n+1)


def tiny_chain(m, d, t):
    size = 2*m + 1
    a = np.diag(np.full(size-1, 1/8), 1)
    a = a + a.T
    a[m, m] = d
    e, v = np.linalg.eigh(a)
    return (v*np.exp(-1j*t*e)) @ v.conj().T


def configurations(u):
    """All position subsets. Propagate each fixed-number Slater state."""
    n = len(u)
    occ = ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1)
    prob = np.zeros((len(occ), len(occ)))
    prob[0, 0] = 1
    for k in range(1, n+1):
        subsets = np.array(list(combinations(range(n), k)))
        masks = (1 << subsets).sum(axis=1)
        for x, mask in zip(subsets, masks):
            minors = u[subsets[:, :, None], x[None, None, :]]
            prob[mask, masks] = abs(np.linalg.det(minors))**2
    assert np.max(abs(prob.sum(axis=1)-1)) < 2e-12
    assert np.max(abs(prob.sum(axis=0)-1)) < 2e-12
    return occ, prob


def coupling_check(occ, prob, m):
    """Check stochastic insertion bounds at every initial subset and right cut."""
    for cut in range(m+1, len(occ[0])):
        tally = occ[:, cut:].sum(axis=1)
        counts = np.stack([count_distribution(row, tally, m) for row in prob])
        tails = np.cumsum(counts[:, ::-1], axis=1)[:, ::-1]
        for site in range(len(occ[0])):
            before = np.flatnonzero(occ[:, site] == 0)
            after = before + (1 << site)
            assert np.min(tails[after]-tails[before]) > -2e-12
            assert np.max(tails[after, 1:]-tails[before, :-1]) < 2e-12


def law(u, occ, prob, m, p, q):
    left = occ[:, :m+1].sum(axis=1)
    right = occ[:, m+1:].sum(axis=1)
    weights = p**left * (1-p)**(m+1-left) * q**right * (1-q)**(m-right)
    joint = weights[:, None] * prob
    assert abs(joint.sum()-1) < 2e-12
    net = right[None, :] - right[:, None]
    actual = np.bincount((net+m).ravel(), weights=joint.ravel(), minlength=2*m+1)
    lam = np.linalg.svd(u[m+1:, :m+1], compute_uv=False)**2
    mu = lam.sum()
    a, b = p*(1-q), q*(1-p)
    prediction = np.array([1.])
    for v in lam:
        prediction = np.convolve(prediction, [v*b, 1-v*(a+b), v*a])
    assert np.max(abs(actual-prediction)) < 2e-12
    assert abs((net*joint).sum() - mu*(p-q)) < 2e-12
    return joint, net, actual, mu


def tests(m, d, t):
    u = tiny_chain(m, d, t)
    occ, prob = configurations(u)
    coupling_check(occ, prob, m)
    total = 0
    shown = None
    for p, q in [(0.75, 0.25), (0.55, 0.45), (0.65, 0.35), (0.5, 0.5)]:
        joint, net, actual, mu = law(u, occ, prob, m, p, q)
        assert mu <= t/8 + 2e-12
        r = sqrt(p*q)/(sqrt(p*q)+sqrt((1-p)*(1-q)))
        _, _, ref, _ = law(u, occ, prob, m, r, r)
        cost = kl(r,p) + kl(r,q)
        assert abs(cost + 2*log(sqrt(p*q)+sqrt((1-p)*(1-q)))) < 2e-12
        assert cost < 4*(p-q)**2 + 2e-12
        assert np.max(abs(ref-ref[::-1])) < 2e-12
        assert ref[:m].sum() > (1-exp(-2*r*(1-r)*mu))/4 - 2e-12
        if mu >= .75:
            assert ref[:m].sum() > .05
        assert np.dot(ref, np.log(ref/actual)) < mu*cost + 2e-12
        for gap in range(1, m+1):
            between = occ[:, m+1:m+gap].sum(axis=1)
            for x in range(m+1):
                b0 = occ[:, x:m+1].sum(axis=1)
                excess = net - b0[:, None] - between[None, :]
                right = occ[:, m+gap:].sum(axis=1)
                rank = occ[:, x:].sum(axis=1)
                assert np.array_equal(excess, right[None, :]-rank[:, None])
                # Mark the occupied site x by conditioning. No rank is selected.
                crosses = excess >= 0
                tagged = joint * (occ[:, x]/p)[:, None]
                yes = tagged[crosses].sum()
                assert abs(tagged.sum()-1) < 2e-12
                assert joint[excess >= 1].sum() - 2e-12 <= yes
                assert yes < joint[crosses].sum() + 2e-12
                assert yes < (1-q)*mu + 2e-12
                assert 1-yes > actual[:m].sum() - 2e-12
                if x == m-1 and gap == 1 and p == .65:
                    shown = yes
                total += 1
    return total, mu, shown


def budgets():
    assert 2/3 - .41 - 2/16 - .1 - .02 > 0
    assert .2 - .4 + 2/16 + .01 < 0
    assert (1-exp(-2*(3/16)*.75))/4 > 1/20
    assert 3*log(2)/4 > .5
    assert 8*(1+2*sqrt(2)) < 31 and 64/(3/8) < 200
    for i in range(25, 75):
        for j in range(i+1, 76):
            p, q = j/100, i/100
            r = sqrt(p*q)/(sqrt(p*q)+sqrt((1-p)*(1-q)))
            v = p*(1-q)+q*(1-p)
            cost = kl(r,p)+kl(r,q)
            assert .25 <= r <= .75 and v >= 3/8
            assert cost <= 4*(p-q)**2
    print("Margin and entropy checks passed, 1275 interior density pairs")


if __name__ == "__main__":
    budgets()
    cases = 0
    print("7 sites, all initial and final subsets")
    print("d        time     total transmission   tag crossing at x=-1,D=1,p=.65,q=.35")
    for d, t in [(0, 6.), (0, 17.), (-.125, 17.), (.875, 17.), (1.125, 17.)]:
        count, mu, yes = tests(3, d, t)
        cases += count
        print("%6.3f   %5.1f        %.7f             %.7f" % (d, t, mu, yes))
    print("Tagged probability comparisons:", cases)
    print("Current laws, inclusion, entropy and tag bounds passed")

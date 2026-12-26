"""R199. Soft photon angles after imposing a total lab energy cut.

Synthetic events. Directions are three discrete marks and the infrared tail
below EPS is omitted in the Monte Carlo only. All energies are in cutoff units.
Run python -B inclusive.py with Python 3.12, NumPy and assertions enabled.
"""
from math import atanh, exp, gamma, log, sqrt
import numpy as np

B, Z = 0.8, 0.36
D, LOW, HIGH = 0.45, 0.04, 0.23
EPS = 1e-8
PAIR = np.array([(1 + Z)**2, (1 - Z)**2])
P = np.r_[0.62 * PAIR / PAIR.sum(), 0.38]
H = np.array([1 - Z, 1 + Z, 1.0])
N = 240_000
assert D <= H.min() and HIGH * H.max() < D
rng = np.random.default_rng(199379)


def projection(pair):
    x, y = np.sqrt(pair[:2])
    return (x - y) / (x + y)


def cdf(d):
    return exp(-np.euler_gamma * B) / gamma(B + 1) * d**B


def budget_band(h, order=48):
    x, w = np.polynomial.legendre.leggauss(order)
    t = log(HIGH / LOW)
    energy = LOW * np.exp((x + 1) * t / 2)
    return float(w @ (1 - h * energy / D)**B * t / 2)


def generate():
    """Unconditioned Poisson events, sorted by event, then marked."""
    k = rng.poisson(B * log(1 / EPS), size=N)
    row = np.repeat(np.arange(N), k)
    e = EPS ** rng.random(row.size)
    mark = np.searchsorted(P.cumsum()[:-1], rng.random(row.size))
    code = 3 * row + mark
    energy = np.bincount(code, e, minlength=N*3).reshape(N, 3)
    inside = (e >= LOW) & (e <= HIGH)
    hit = code[inside]
    n = np.bincount(hit, minlength=N*3).reshape(N, 3)
    top = np.full(N, -1)
    peak = np.zeros(N)
    np.maximum.at(peak, row[inside], e[inside])
    best = inside & (e == peak[row])
    top[row[best]] = mark[best]
    return energy, n, top


def close_mc(sample, expected):
    """Seeded check with generous tolerances, no hypothesis test on data."""
    se = sample.std(axis=0) / sqrt(len(sample))
    assert np.all(np.abs(sample.mean(axis=0) - expected) < 6*se + 1e-6)


def test_energy(energy, counts, top):
    total = energy.sum(axis=1)
    cut = total <= D
    close_mc(cut, cdf(D))
    close_mc((total <= D/2)[cut], 0.5**B)
    # The omitted tail can dominate exceptionally soft events. Exclude
    # totals below 0.01 for the ideal calorimeter comparison only.
    use = cut & (total >= 0.01)
    shares = energy[use] / total[use, None]
    val = total[use]
    cov = (np.diag(P) - np.outer(P, P)) / (B + 1)
    for f in [shares, shares[val <= D/2], shares[val > D/2]]:
        close_mc(f, P)
        delta = f - P
        close_mc(delta[:, :, None] * delta[:, None, :], cov)
    p = shares[:, 0].mean()
    b_spread = p*(1 - p)/shares[:, 0].var() - 1
    b_slope = -log((total[cut] <= D/2).mean())/log(2)
    print(f'{N} synthetic events. Lab acceptance {cut.mean():.5f}, exact {cdf(D):.5f}.')
    print(f'B input {B:.3f}, two cuts {b_slope:.3f}, calorimeter spread {b_spread:.3f}.')
    print('Three means and nine covariance entries checked in two total-energy bins and pooled.')
    target = P * B * budget_band(1)
    close_mc(counts[cut], target)
    best = top[cut & (top >= 0)]
    marks = np.eye(3)[best]
    close_mc(marks, P)
    z_count = projection(counts[cut].mean(axis=0))
    z_top = projection(marks.mean(axis=0))
    z_click = projection((counts[cut] > 0).mean(axis=0))
    z_energy = projection(shares.mean(axis=0))
    assert abs(z_click - Z) > 0.025
    print(f'Projection input {Z:.4f}, photon counts {z_count:.4f}, hardest {z_top:.4f}, energy fractions {z_energy:.4f}.')
    print(f'One click per sector per event gives {z_click:.4f}.')
    # In a band above half the budget two hits are impossible. The
    # existing band allows multiples. Ratio distortion follows even
    # conditional on exactly two band photons.
    double = (counts.sum(axis=1) == 2) & cut
    assert double.sum() > 1000
    close_mc(counts[double] > 0, 1 - (1-P)**2)
    assert 0 < projection(1-(1-P)**2) < Z


def test_direction_cost(energy, counts):
    cut = energy @ H <= D
    close_mc(cut, cdf(D) * exp(-B * (P @ np.log(H))))
    factor = np.array([budget_band(h) for h in H])
    assert np.max(abs(factor - [budget_band(h, 96) for h in H])) < 1e-12
    predicted = B * P * factor
    close_mc(counts[cut], predicted)
    z = projection(predicted)
    assert z - Z > 0.02
    assert abs(projection(predicted/factor) - Z) < 1e-12
    bound = -B/4 * log(1 - H.max()*HIGH/D)
    assert abs(atanh(z) - atanh(Z)) < bound
    print(f'Direction-dependent cost. Exact apparent projection {z:.4f}, simulated {projection(counts[cut].mean(axis=0)):.4f}.')


def test_unknown_cost():
    """Infer individual ray costs from two lab bands. Check a third."""
    x, w = np.polynomial.legendre.leggauss(40)
    bands = [(0.04, 0.08), (0.15, 0.23), (0.09, 0.14)]

    def response(h, band):
        lo, hi = bands[band]
        r = log(hi/lo)
        e = lo * np.exp((x+1)*r/2)
        return ((1 - h[:, None]*e/D)**B) @ w * (r/2)

    truth = np.linspace(0.48, 1.88, 150)
    amp = rng.uniform(0.001, 2.0, len(truth))
    count = [amp * response(truth, i) for i in range(3)]
    ratio = count[1]/count[0]
    lo = np.full_like(truth, D)
    hi = np.full_like(truth, 1.9)
    for _ in range(50):
        h = (lo + hi)/2
        larger = response(h, 1)/response(h, 0) > ratio
        lo = np.where(larger, h, lo)
        hi = np.where(larger, hi, h)
    fit_amp = count[0]/response(h, 0)
    assert np.max(abs(h - truth)) < 1e-11
    assert np.max(abs(fit_amp*response(h, 2)/count[2] - 1)) < 1e-11
    print('150 unknown ray costs recovered from two noiseless bands and checked on a third.')


def test_apertures():
    x, w = np.polynomial.legendre.leggauss(48)
    for _ in range(300):
        beta = rng.uniform(0.01, 0.96)
        lo, hi = np.sort(rng.uniform(-1, 1, 2))
        mu = lo + (x + 1)*(hi - lo)/2
        # Positive even-paired response can vary across a finite opening.
        common = w * np.exp(rng.uniform(-2, 2)*mu) * (1-mu**2)
        pair = np.array([common @ (1 / (1-s*beta*mu)**2) for s in (1, -1)])
        z = projection(pair)
        assert beta*lo <= z <= beta*hi
        delta = 0.05
        shifted = projection(pair * (1 + rng.uniform(-delta, delta, 2)))
        assert abs(atanh(shifted)-atanh(z)) <= log((1+delta)/(1-delta))/4
    print('300 finite-aperture intervals and multiplicative error bounds passed.')


if __name__ == '__main__':
    assert __debug__ and abs(projection(P) - Z) < 1e-14
    energy, counts, top = generate()
    test_energy(energy, counts, top)
    test_direction_cost(energy, counts)
    test_apertures()
    test_unknown_cost()

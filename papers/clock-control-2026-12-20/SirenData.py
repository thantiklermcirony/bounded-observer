"""Replay a GW170817 distance comparison. Python 3.9+, no dependencies.

Default uses only the histogram and summaries derived below. Optional
--archive fetches both public files into memory, checks their SHA-256,
rebuilds every count and checks unbinned ratios against the bin envelopes.
Data: LIGO Scientific Collaboration and Virgo Collaboration, P1800061-v11.
https://dcc.ligo.org/LIGO-P1800061/public/    doi:10.1103/PhysRevX.9.011001
Host: Cantiello et al., https://arxiv.org/abs/1801.06080, Table 1, Eq. 1, 3.
See SirenData.md for the conditioning and limits of this statistic.
"""
import argparse
import gzip
import hashlib
from math import erf, exp, expm1, fsum, log, sqrt
from statistics import NormalDist, median
from urllib.request import urlopen

BASE = "https://dcc.ligo.org/public/0150/P1800061/011/"
DIGEST = {
    "low": "c641b776bc4a65fc101d84989b8f12597d2936031219c65d69a5c824d69c464a",
    "high": "619c3469e23a3fb324bc6f2cf12229c15cac907e424c2fc4f134294cdca4bb2c",
}
# First floor(10*d_Mpc), consecutive counts, and (count, floor(10*median))
# for absolute cosine of theta_JN in [0.7,0.8), [0.8,0.9), [0.9,1).
DATA = {
    "low": (146, """
1 1 0 0 0 0 0 2 2 0 0 0 0 0 0 0 2 0 1 0 1 0 0 0
1 1 1 0 2 1 1 0 2 0 2 3 1 1 0 1 1 0 3 2 2 1 0 2
0 3 2 5 1 2 0 1 1 0 2 1 2 3 2 0 2 4 2 5 2 2 5 2
6 3 4 1 6 3 6 2 4 1 2 5 7 9 4 5 4 3 4 2 2 5 3 7
4 9 7 6 7 5 3 3 6 0 10 3 6 2 6 5 8 2 5 6 9 8 6 4
3 5 8 3 8 9 5 9 8 4 8 12 3 6 3 6 7 5 6 8 5 8 12 5
17 14 10 9 13 13 13 8 14 12 7 12 11 17 12 12 14 3 13 8 11 11 6 11
15 13 10 19 10 10 11 17 10 8 6 11 14 19 14 11 8 15 10 16 19 10 17 19
22 15 16 11 16 21 21 17 18 22 12 17 14 21 17 17 21 11 18 23 20 24 16 21
11 25 22 13 21 14 28 22 27 17 18 20 18 34 20 19 14 18 24 17 17 23 12 16
17 16 30 20 22 17 22 21 32 29 22 20 16 27 27 25 21 21 18 30 22 20 22 16
24 13 24 25 31 26 25 27 23 16 34 32 26 24 29 24 25 29 23 30 30 27 24 32
24 26 28 29 32 27 25 24 29 27 26 26 20 28 24 20 30 14 19 20 27 25 21 13
25 12 16 14 10 19 18 15 18 2 9 8 15 6 8 1 7 7 5 7 1 2 7 2
2 2 2 4 3 2 1 1 0 0 0 3 0 0 0 0 0 0 0 2 0 1
""", ((720, 355), (948, 396), (1284, 440))),
    "high": (149, """
1 0 0 0 0 0 0 0 0 0 0 1 0 0 1 0 0 1 0 0 1 0 0 0
1 2 0 0 0 1 0 0 0 2 0 0 2 1 1 1 1 0 1 0 0 0 1 2
2 2 1 2 0 1 0 1 3 2 2 2 1 2 0 2 2 1 1 5 4 4 2 1
1 1 3 3 3 2 1 4 3 2 5 4 3 3 5 3 1 1 2 3 4 4 5 2
3 5 4 7 5 6 5 8 5 5 5 3 6 9 10 4 6 7 5 11 8 8 8 6
10 14 9 14 11 5 9 11 10 12 11 12 12 14 15 5 10 11 12 10 12 14 17 16
18 13 11 25 10 18 18 18 9 11 18 18 13 17 13 23 11 18 20 13 12 19 13 24
27 25 21 20 22 32 35 26 31 20 19 23 20 33 18 22 23 16 19 28 40 35 26 26
29 25 28 19 22 24 26 43 35 27 32 33 39 24 26 34 41 45 42 34 30 35 39 34
35 34 45 46 34 56 48 43 55 46 50 51 38 54 56 42 49 39 47 46 53 57 54 43
55 53 51 58 65 47 60 51 48 46 59 56 57 76 67 72 66 71 72 61 56 66 68 64
59 73 69 69 68 70 80 79 82 74 74 79 82 75 71 84 72 77 99 75 89 85 62 88
73 100 74 110 79 82 82 93 76 88 89 85 83 76 65 67 59 70 64 63 75 63 44 55
44 48 41 43 38 34 29 37 27 37 20 22 17 18 13 18 15 16 6 6 4 7 8 8
4 6 4 3 0 7 0 2 1 2 0 1 0 1 0 0 0 0 0 0 0 0 0 1
""", ((1326, 357), (2353, 397), (4079, 440))),
}
MU, SIG = 40.7, 2.36  # Mpc. Same rounded Gaussian used in PRX Sec. III A.


def read_archive(spin, hist, groups):
    url = BASE + spin + "_spin_PhenomPNRT_posterior_samples.dat.gz"
    with urlopen(url, timeout=60) as stream:
        raw = stream.read()
    assert hashlib.sha256(raw).hexdigest() == DIGEST[spin]
    header, *lines = gzip.decompress(raw).decode("ascii").splitlines()
    assert header.split()[:2] == ["costheta_jn", "luminosity_distance_Mpc"]
    rows = [tuple(map(float, s.split()[:2])) for s in lines]
    from collections import Counter
    assert Counter(int(10*x) for c, x in rows) == hist
    for k, expected in enumerate(groups, 7):
        g = [x for c, x in rows if k/10 <= abs(c) < (k+1)/10]
        assert (len(g), int(10*median(g))) == expected
    return [x for c, x in rows]


def combine(pair1, pair2):
    (x, sx), (y, sy) = pair1, pair2
    return (x*sy**2 + y*sx**2)/(sx**2+sy**2), sx*sy/sqrt(sx**2+sy**2)


def host():
    m, sm = combine((30.041, .056), (29.999, .068))
    optical = -2.887+2.16*(1.329-1.4), sqrt(.05**2+(2.16*.027)**2)
    infrared = -2.914+6.7*(.259-.27), sqrt(.05**2+(6.7*.014)**2)
    M, sM = combine(optical, infrared)
    mod, sd = m-M, sqrt(sm**2+sM**2)
    d = 10**((mod-25)/5)
    assert abs(mod-33.046) < .001 and abs(sd-.076) < .001
    assert abs(d-MU) < .06 and abs(sqrt(1.4**2+1.9**2)-SIG) < .005
    print(f"F110W AB m={m:.4f}, M={M:.4f}, modulus={mod:.4f} +/- {sd:.4f} mag")
    print(f"Rebuilt d={d:.3f} Mpc, adopted d={MU} +/- {SIG} Mpc")


def xi(rho, n, zmax=.01):
    """RK4 in redshift, state (H^2, R) from TwoSkies section 4."""
    def rhs(z, y):
        e, r = y
        w = 1+z
        return ((4*e-r/3)/w, (3*(1+r*r/162)*e-rho*w**3-r**3/486)/(w*e*r/27))

    h, y = zmax/n, (1., 9.)
    for j in range(n):
        z = j*h
        def step(v, scale):
            return tuple(x+h*scale*dx for x, dx in zip(y, v))
        k = rhs(z, y)
        l = rhs(z+h/2, step(k, .5))
        m = rhs(z+h/2, step(l, .5))
        p = rhs(z+h, step(m, 1))
        y = step([(u+2*v+2*w+t)/6 for u, v, w, t in zip(k, l, m, p)], 1)
    return sqrt(1.5/(1+y[1]**2/162))


def weight(x, scale, mu):
    return exp(-.5*((x/scale-mu)/SIG)**2)/(scale*x*x)


def envelope(hist, a, b, mu):
    """Floating-point bounds for all sample placements in the bins.

    Bound sum(wA-wB) separately from sum(wB), retaining their near cancellation
    in the numerator. log(wA/wB) is quadratic, vertex at mu/(1/b+1/a).
    """
    def excess(x):
        t = log(b/a) + (1/b-1/a)*x*((1/b+1/a)*x-2*mu)/(2*SIG**2)
        return expm1(t)
    low = high = denom_lo = denom_hi = 0.
    for i, n in hist.items():
        x, y = i/10, (i+1)/10
        # Closest and farthest possible radii for the Gaussian in wB.
        far = max(abs(x/b-mu), abs(y/b-mu))
        near = max(0, x/b-mu, mu-y/b)
        vmin = n*exp(-.5*(far/SIG)**2)/(b*y*y)
        vmax = n*exp(-.5*(near/SIG)**2)/(b*x*x)
        denom_lo += vmin
        denom_hi += vmax
        vertex = min(y, max(x, mu/(1/b+1/a)))
        terms = [v*excess(u) for v in (vmin, vmax) for u in (x, y, vertex)]
        low += min(terms)
        high += max(terms)
    ends = [1+u/v for u in (low, high) for v in (denom_lo, denom_hi)]
    return min(ends), max(ends)


def main(archive=False):
    host()
    a, b = [xi(r, 32) for r in (3, 2)]
    assert max(abs(t-xi(r, 16)) for r, t in [(3, a), (2, b)]) < 1e-12
    assert abs((xi(3, 4, 1e-5)-xi(2, 4, 1e-5))/1e-5-1/9) < 1e-5
    print(f"z=0.01, Xi_A={a:.9f}, Xi_B={b:.9f}, difference={a-b:.9f}")
    print(f"At {MU} Mpc, delta={MU*(a-b):.5f} Mpc, sigma/delta={SIG/(MU*(a-b)):.2f}")
    print(f"Equivalent gain ratio g_A/g_B={a/b:.8f}")
    # Conditional classification experiment. Exact GW x fixed at 40.7 Mpc,
    # one independent Gaussian EM datum, equal prior weights on the two means.
    gap = MU*(1/b-1/a)
    hit = .5*(1+erf(gap/(2*sqrt(2)*SIG)))
    assert .503 < hit < .504
    print(f"Perfect x={MU} Mpc, EM mean separation={gap:.5f} Mpc, best success={hit:.7f}")
    target = gap/(2*NormalDist().inv_cdf(.95))
    assert .013 < target < .014
    print(f"95% success in this experiment needs sigma <= {target:.5f} Mpc ({target/MU:.3%})")
    for spin, (start, counts, groups) in DATA.items():
        hist = {start+j: n for j, n in enumerate(map(int, counts.split())) if n}
        total = sum(hist.values())
        assert total == {"low": 3952, "high": 9117}[spin]
        raw = read_archive(spin, hist, groups) if archive else None
        print(f"{spin} spin, N={total}. Inclination groups (N, lower edge of median bin in Mpc)")
        print("  " + "  ".join(f"({n}, {d/10:.1f})" for n, d in groups))
        print("  EM mean (Mpc)   S_A/S_B midpoint    bin envelope")
        for mu in (MU, MU-1.9, MU+1.9):
            sa, sb = [fsum(n*weight((i+.5)/10, t, mu) for i, n in hist.items())
                      for t in (a, b)]
            lo, hi = envelope(hist, a, b, mu)
            assert .996 < lo <= sa/sb <= hi < 1.004
            if raw:
                ua, ub = [fsum(weight(x, t, mu) for x in raw) for t in (a, b)]
                assert lo <= ua/ub <= hi
            print(f"  {mu:13.1f}   {sa/sb:.7f}           [{lo:.7f}, {hi:.7f}]")
    if archive:
        print("Both archives verified. All unbinned ratios inside the envelopes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", action="store_true", help="also check public source files online")
    main(parser.parse_args().archive)

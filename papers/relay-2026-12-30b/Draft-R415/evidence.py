"""R415. Replay measured summaries and a conditional third-delay calculation.

Python 3.11, standard library. All decimal table entries are read as fractions.
No downloads. See Evidence.md for protocols, error conventions and limitations.
"""

from fractions import Fraction as F
from itertools import product
from math import cos, pi


def data(row):
    return tuple(map(F, row.split()))


def fmt(xs):
    return "  ".join(f"{float(x):.8f}" for x in xs)


def scores(name, q):
    """Disagreements for signs (Q1, -Q2, Q3), in order 12, 23, 13."""
    assert all(0 <= u <= 1 for u in q)
    k = 2 * sum(q) - 3
    print(name)
    print("  q12 q23 q13       ", fmt(q))
    print("  K min(q) mean(q)  ", fmt((k, min(q), sum(q)/3)))
    return k


def nmr():
    # Majidy et al. https://arxiv.org/pdf/1907.05489v2#page=12
    # Table II. Second set, INM, E column. Each row gives center and error.
    readings = (data(".57 .03"), data(".56 .02"), data("-.29 .02"))
    q = [(1 + sign*c)/2 for (c, _), sign in zip(readings, (1, 1, -1))]
    k = scores("NMR, second set, ideal negative measurement", q)
    assert k == F("1.42") and min(q) == F(".645")
    print("  scaled bars       ", fmt(e/2 for c, e in readings))
    print("  individual bars treated as simultaneous limits, sensitivity only")
    print("  K range           ", fmt(k+s*sum(e for c, e in readings) for s in (-1,1)))
    print("  minimum range     ", fmt(min(p+s*e/2 for p, (c,e) in zip(q,readings))
                                     for s in (-1,1)))
    # Fit only the two lag correlations. The means are not fitted.
    x0 = (readings[0][0]+readings[1][0])/2
    y0 = (1+readings[2][0])/2
    x1 = max(c-e for c, e in readings[:2])
    x2 = min(c+e for c, e in readings[:2])
    c, e = readings[2]
    y1, y2 = (1+c-e)/2, (1+c+e)/2
    return (x0, y0), (x1, x2, y1, y2)


def probabilities(row, total):
    # Fractional coincidence averages. Signs are ordered ++, +-, -+, --, etc.
    weights = data(row)
    assert sum(weights) == F(total)
    return dict(zip(product((1,-1), repeat={4:2, 8:3}[len(weights)]),
                    (w / F(total) for w in weights), strict=True))


def photons():
    # Joarder et al. https://arxiv.org/pdf/2105.11881v2#page=27
    # Table IV, representative data, runs 1, 2 and 3. Normalize separately.
    p23 = probabilities("41644.94 10725.33 12334.57 35954.40", "100659.24")
    p13 = probabilities("22977.20 30456.67 35541.98 19814.86", "108790.71")
    p123 = probabilities("34430.15 8957.09 2203.34 9067.37 "
                         "10218.37 1900.90 10171.06 30126.35", "107074.63")
    q12 = sum(w for (a,b,c), w in p123.items() if a==b)
    q23 = sum(w for (b,c), w in p23.items() if b==c)
    q13 = sum(w for (a,c), w in p13.items() if a!=c)
    t23 = sum(w for (a,b,c), w in p123.items() if b==c)
    t13 = sum(w for (a,b,c), w in p123.items() if a!=c)
    mono = sum(w for (a,b,c), w in p123.items() if a==-b==c)
    k = scores("Photons, separate runs per paper", (q12,q23,q13))
    kt = scores("Photons, all three marginals of run 3", (q12,t23,t13))
    print("  shift 13, shift 23, mono", fmt((q13-t13, q23-t23, mono)))
    assert k > 1 and min(q12,q23,q13) < F(2,3)
    assert kt == 1-4*mono <= 1
    assert k-kt == 2*(q13-t13+q23-t23)


def next_same(x, y):
    """Physical probability of the same sign after three ticks, no relabelling."""
    assert -1 < x < 1 and x*x <= y <= 1
    a, b = (x+y)/(1+x), (x-y)/(1-x)
    lo, hi = (x+y)*a-y, y-(x-y)*b
    # Independent exact check of both spectra, including the one-qubit endpoint.
    for endpoint, node, third in ((-1, a, lo), (1, b, hi)):
        weight = (x-node)/(endpoint-node)
        assert 0 <= weight <= 1 and -1 <= node <= 1
        moments = [weight*endpoint**j+(1-weight)*node**j for j in (1,2,3)]
        assert moments == [x,y,third]
    out = ((1-3*x+4*lo)/2, (1-3*x+4*hi)/2)
    assert 0 <= out[0] <= out[1] <= 1
    return out


def predict(point, box):
    print("Conditional calculation only, no third-lag observations")
    print("  x y at center     ", fmt(point))
    print("  same after 3 ticks", fmt(next_same(*point)))
    x1, x2, y1, y2 = box
    print("  x_lo x_hi y_lo y_hi", fmt(box))
    # y >= x^2, 1/2 < (x+y)/(1+x) < 1, (x-y)/(1-x) > 0 throughout.
    assert x2*x2 <= y1 and x1+2*y1 > 1 and y2 < x1 < x2 < 1
    print("  box, spectral     ", fmt((next_same(x1,y1)[0], next_same(x1,y2)[1])))
    print("  box, one qubit    ", fmt((next_same(x2,y1)[1], next_same(x1,y2)[1])))
    print("  nominal 3pi/10, ideal transverse rotation x q13 s3",
          fmt((cos(3*pi/10), (1-cos(6*pi/10))/2, (1+cos(9*pi/10))/2)))
    assert next_same(F(1,2), F(1,4)) == (0,0)


if __name__ == "__main__":
    point, box = nmr()
    photons()
    predict(point, box)
    print("Exact checks passed.")

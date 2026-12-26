"""High precision numerical checks for R220 Timing.md, using mpmath 1.3.0.

Run python -B timing.py with assertions enabled. No input files or writes.
Uses exact population targets up to numerical approximation. The inverse
test checks one local fit and makes no statistical or global claim.
"""

import mpmath as mp


def cumulative(rate, y):
    """Fraction of a decaying intensity written by fractional time y."""
    return mp.expm1(-rate * y) / mp.expm1(-rate)


def ratios(cuts, clock, kappa, d0, d1, d2, g1, g2):
    """Return all Z_i. Each dimensional rate here is already multiplied by T."""
    # Taylor coefficients of exp(M*y) e_0, with the reference damping in M.
    m0 = -(kappa + clock) / 2 - 1j * d0
    m1 = -clock / 2 - 1j * d1
    m2 = -clock / 2 - 1j * d2
    u, v = -1j * g1, -1j * g2
    a, b, c = 1, 0, 0
    primitive = [0]
    for j in range(1, 76):
        primitive.append(a / mp.mpf(j))
        a, b, c = ((m0*a + u*b) / j,
                   (u*a + m1*b + v*c) / j,
                   (v*b + m2*c) / j)
    final = mp.fsum(primitive)
    return [mp.polyval(primitive[::-1], y) / final for y in cuts]


def check_table(cuts):
    """Independent pass through the three chains for each duration in the paper."""
    published = {
        1: ("0.00291266777", "0.000104285487"),
        3: ("0.00257824737", "0.0000971850247"),
        5: ("0.00252646716", "0.0000959711916"),
        10: ("0.00251926174", "0.0000956294573"),
    }
    y = cuts[-1]
    weight = mp.mpf("0.8")**2
    limits = (weight*(y - y**5)/120, weight*mp.mpf("0.2")*(y - y**6)/720)
    previous = (mp.inf, mp.inf)
    print("duration  max|delta Z|/T^4 (link)  max|delta Z|/T^5 (frequency)")
    for power in (*published, 18):
        t = mp.mpf(2) ** (-power)

        def model(g2="0.8", d2="0.3"):
            data = ("0.6", "1.2", "0.4", "-0.75", d2, "1", g2)
            return ratios(cuts, *(mp.mpf(x)*t for x in data))

        ref = model()
        assert max(abs(a-b) for a, b in zip(ref, model(g2="-0.8"))) < mp.mpf("1e-58")
        cut = model(g2="0")
        assert max(abs(a-b) for a, b in zip(cut, model(g2="0", d2="-3"))) < mp.mpf("1e-58")
        row = []
        for k, other in enumerate((cut, model(d2="0.5")), start=4):
            diffs = [abs(a-b) / t**k for a, b in zip(ref, other)]
            best = 1 if k == 4 and power <= 3 else 2
            assert max(diffs) == diffs[best]
            row.append(max(diffs))
        errors = [abs(x / limit - 1) for x, limit in zip(row, limits)]
        assert all(e < p for e, p in zip(errors, previous))
        previous = errors
        if power in published:
            assert all(abs(x / mp.mpf(z) - 1) < mp.mpf("5e-9")
                       for x, z in zip(row, published[power]))
            print(mp.nstr(t, 12), *(mp.nstr(x, 9) for x in row))
    assert max(previous) < mp.mpf("1e-6")
    print("limit", *(mp.nstr(x, 12) for x in limits))


def port_record(cuts, parameters):
    """Generate populations independently of ratios(), by direct field quadrature."""
    clock1, clock2, kappa, d0, d1, d2, g1, g2 = parameters
    generator = -1j * mp.matrix([[d0, g1, 0], [g1, d1, g2], [0, g2, d2]])
    generator[0, 0] -= kappa / 2
    # Static complex gains, absent from both fits below.
    A, B, C = (2+1j) / mp.mpf(4), (1-2j) / mp.mpf(4), mp.mpf("0.9")
    nodes, weights = mp.gauss_quadrature(20, "legendre")
    bins = []
    lo = 0
    for hi in (*cuts, mp.mpf(1)):
        mass = [mp.mpf(0)] * 7
        for x, w in zip(nodes, weights):
            y = lo + (1+x) * (hi-lo) / 2
            p = A * mp.sqrt(kappa) * mp.expm(generator*y)[0, 0]
            r = B * mp.sqrt(clock1) * mp.exp(-clock1*y/2)
            c = C * mp.sqrt(clock2) * mp.exp(-clock2*y/2)
            amplitudes = (p, r, p+r, p-r, p+1j*r, p-1j*r, c)
            for j, base in enumerate((3, 3, 6, 6, 6, 6, 1)):
                mass[j] += w * (hi-lo) * abs(amplitudes[j])**2 / (2*base)
        bins.append(mass)
        lo = hi
    assert 0 < mp.fsum(mp.fsum(row[:6]) for row in bins) < 1
    assert 0 < mp.fsum(row[6] for row in bins) < 1
    return bins


def infer(bins):
    """Local population fit with no duration, rates, gains or cut times supplied."""
    def fractions(f):
        values = [f(row) for row in bins]
        return [mp.fsum(values[:j]) / mp.fsum(values) for j in range(1, len(bins))]

    u = fractions(lambda p: p[1])
    target_v = fractions(lambda p: p[6])[:2]
    target_z = fractions(lambda p: p[2]-p[3] + 1j*(p[4]-p[5]))

    def positions(r):
        return [-mp.log1p(x * mp.expm1(-r)) / r for x in u]

    def clock_error(r, s):
        return [cumulative(s, y)-v for y, v in zip(positions(r), target_v)]

    r, s = mp.findroot(clock_error, (mp.mpf(".10"), mp.mpf(".20")))
    cuts = positions(r)

    # Products as in Timing.md, expressed in units of T instead of lambda.
    def signal_error(kap, delta, w1, v1, w2, v2):
        args = (kap, delta, v1/w1, v2/w2, mp.sqrt(w1), mp.sqrt(w2/w1))
        residuals = [x-y for x, y in zip(ratios(cuts, r, *args), target_z)]
        return [z.real for z in residuals] + [z.imag for z in residuals]

    # Quartic interpolant of Z with endpoints (0,0), (1,1).
    matrix = mp.matrix([[y**k for k in range(1,5)] for y in (*cuts, mp.mpf(1))])
    c1, c2, c3, c4 = mp.lu_solve(matrix, mp.matrix([*target_z, 1]))
    a = 2*c2/c1
    b = (a*a - 6*c3/c1).real
    v = (24*c4/c1 - a**3 + 2*b*a).imag
    start = (-2*a.real-r, -a.imag, b, v, b*r**2, mp.mpf(0))
    kap, delta, w1, v1, w2, v2 = mp.findroot(signal_error, start, maxsteps=25)
    assert r > 0 and s > 0 and kap > 0 and w1 > 0 and w2 > 0
    return cuts, (r, s, kap, delta, v1/w1, v2/w2, mp.sqrt(w1), mp.sqrt(w2/w1))


def check_drift():
    """A signal-only transmission perturbation O(T^4) can hide the link."""
    eta = mp.mpf("0.8")

    def amplitude(t, g):
        h = mp.matrix([[0, 1, 0], [1, 0, g], [0, g, 0]])
        m = -1j*h
        m[0, 0] -= mp.mpf("0.6")
        return mp.expm(m*t)[0, 0].real

    for power in (4, 8, 12):
        t = mp.mpf(2)**(-power)
        a0, a1 = amplitude(t, 0), amplitude(t, mp.mpf("0.8"))
        transmission = eta*a0/a1
        assert 0 < transmission < 1
        assert abs(eta*a0 - transmission*a1) < mp.mpf("1e-60")
        scaled = (1-transmission/eta)/t**4
        assert abs(scaled - mp.mpf("0.64")/24) < t


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (omit -O).")
    with mp.workdps(65):
        cuts = tuple(map(mp.mpf, ("0.25", "0.5", "0.8")))
        check_table(cuts)
        check_drift()
        # T = 1/8. Supply only the four rows of seven port probabilities to infer().
        true = tuple(mp.mpf(x)/8 for x in (".6", "1.8", "1.2", ".4", "-.75", ".3", "1", ".8"))
        record = port_record(cuts, true)
        recovered_cuts, recovered = infer(record)
        error = max(abs(a-b) for a, b in zip((*cuts, *true), (*recovered_cuts, *recovered)))
        assert error < mp.mpf("1e-40")
        print("PASS: four bins recover 3 cut fractions and 8 scaled parameters within 1e-40.")
        print("PASS: table, short-time limits, sign invariance, disconnected site and drift.")


if __name__ == "__main__":
    main()

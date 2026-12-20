"""Finite spectral tests for Sampled.md. Run python -B Sampled.py."""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q


def powers(c, s, end):
    """Real and imaginary parts of (c+i s)^n."""
    x, y = c*0+1, s*0
    out = [(x, y)]
    for _ in range(end):
        x, y = x*c-y*s, x*s+y*c
        out.append((x, y))
    return out


def weights(c, s, n):
    """Coefficients of the measured half-responses. Merge repeated lags."""
    a, b = powers(c, s, n)[n]
    assert 2*abs(a) <= 1 and s > 0 and b != 0
    w = defaultdict(lambda: c*0)
    for k, h in [(n, (1-2*a*a)/b**3), (2*n, a/(2*b**3))]:
        w[k] += h/2
        w[k-1] += c*h/4
        w[k+1] += c*h/4
    w[1] += s/2
    return {k: x for k, x in w.items() if k and x}


def score(w, data):
    return sum(a*data[j] for j, a in w.items())


def ring():
    """First column of S_j = chi(j)/2 on the 12-cell axial ring."""
    p = [Q(0)]*12
    v = [Q(x, 4) for x in (6, -4, 1, 0, 0, 0, 0, 0, 0, 0, 1, -4)]
    out = [p, v]
    for _ in range(10):
        p, v = v, [(6*v[j]+v[j-1]+v[(j+1) % 12])/4-p[j] for j in range(12)]
        out.append(v)
    assert all(sum(row) == 0 for row in out)
    return out


def read_ring():
    # Use exact rational impulse records. Only the evaluation of radicals
    # and projections below uses 80-digit decimal arithmetic.
    rows = ring()
    r = D(3).sqrt()
    cos = [x/2 for x in (D(2), r, D(1), D(0), D(-1), -r, D(-2))]
    cos += cos[-2:0:-1]
    tol = D('1e-65')
    total = opposite = D(0)
    minima = [D(0)]  # No phase certificate is needed at the uniform mode.
    print("Axial index, lag n, final sample, minimum variance")
    for j, n in enumerate((5, 3, 2, 2, 2, 1), 1):
        m = 2-2*cos[j]
        c = 1-m/8
        s = (1-c*c).sqrt()
        w = weights(c, s, n)
        data = [sum(D(v.numerator)/v.denominator*cos[j*x % 12]
                    for x, v in enumerate(row)) for row in rows]
        bound = score(w, data)
        predicted = 2*(m**3/(16-m)).sqrt()
        assert abs(bound-predicted) < tol
        assert max(w) == 2*n+1 and len(w) <= 7
        factor = (1 if j == 6 else 2)
        total += factor*bound
        opposite += (-1)**j*factor*bound
        minima.append(bound)
        print(j, n, max(w), format(bound, '.12f'))

        # Opposite phases add variance, with zero change in every S_j.
        # Use the perturbation that maximizes the measured deficit.
        eta = D('0.00001')
        noisy = [v-eta if w.get(k, 0) >= 0 else v+eta for k, v in enumerate(data)]
        error = eta*(1+sum(map(abs, w.values())))
        gap = predicted+eta-score(w, noisy)
        assert abs(gap-error) < tol
        assert D('0.002') > 2*error+tol
        assert gap+D('0.002') < error*1000
    print("Mean plane variance at equality:", format(total/12, '.12f'))
    print("Opposite-plane covariance at equality:", format(opposite/12, '.12f'))
    assert D('0.00157609030027') < opposite/12 < D('0.00157609030028')
    assert 0 < total/12 < 8
    print("All six error bounds attained. Extra variance 0.002 resolved at 1e-5, inconclusive at 1e-2.")

    # The unused trace can sit entirely on even or odd spatial modes.
    # The two placements attain opposite ends of the interval.
    baseline = minima+minima[-2:0:-1]
    for j in (1, 2):
        variances = baseline[:]
        variances[j] += D('0.012')
        variances[-j] += D('0.012')
        extra = (sum(variances)-total)/12
        assert abs(extra-D('0.002')) < tol
        for d in range(12):
            difference = sum(cos[d*k % 12]*(v-b)
                             for k, (v, b) in enumerate(zip(variances, baseline)))/12
            assert abs(difference) <= extra+tol
            if d == 6:
                assert abs(difference-(-1)**j*extra) < tol
    print("Both ends of the opposite-plane interval are attained at trace excess 0.002 per plane.")


def phases():
    """Rational unit-circle samples, including both signs and endpoints."""
    yield Q(-1), Q(0)
    for k in range(-15, 16):
        t = Q(k, 5)
        yield (1-t*t)/(1+t*t), 2*t/(1+t*t)


def controls():
    count = 0
    for c, s in phases():
        if s <= 0:
            continue
        n = next(k for k, (x, _) in enumerate(powers(c, s, 20)) if 2*abs(x) <= 1)
        w = weights(c, s, n)
        for x, y in phases():
            f = [v for _, v in powers(x, y, max(w))]
            gap = 1-score(w, f)
            # Ancilla amplitude squared for one unit of spectral mass.
            echo = (1-c*x-s*y)**2+(s*x-c*y)**2
            assert echo == 2*(1-c*x-s*y)
            assert 4*gap >= echo
            assert (gap == 0) == ((x, y) == (c, s))
            count += 1
    print(count, "exact rational phase pairs passed, including the one-tick echo bound.")
    # A two-lag test alone is blind to an alias at theta + pi for n=2.
    c, s = Q(3, 5), Q(4, 5)
    v = powers(c, s, 5)
    u = powers(-c, -s, 5)
    assert v[2] == u[2] and v[4] == u[4]
    assert score(weights(c, s, 2), [y for _, y in u]) == 0
    # Two positive energy gaps pi/2 and 3pi/2, each of weight 1/1000.
    pair = [powers(Q(0), Q(sign), 20) for sign in (1, -1)]
    assert all((a[1]+b[1])/1000 == 0 for a, b in zip(*pair))
    print("The added lags exclude the n=2 alias. A positive-energy pair hides from impulse data.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    with localcontext() as ctx:
        ctx.prec = 80
        read_ring()
    controls()

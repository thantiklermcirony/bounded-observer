"""Five Twin settings, exact rational tests. Standard library only."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product

if not __debug__:
    raise RuntimeError('Run without -O')

# Matrix tuples represent t -> (a*t+b)/(c*t+d), up to a common multiplier.
def point(M, t):
    a, b, c, d = M
    assert c*t+d != 0
    return Q(a*t+b, c*t+d)


def inverse(M):
    a, b, c, d = M
    assert a*d != b*c
    return d, -b, -c, a


def compose(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def chart(a, b, c):
    assert len({a, b, c}) == 3
    return b-c, -a*(b-c), b-a, -c*(b-a)


def detector(u, v, w, z):
    # u,v accepted positives and w,z total acceptances, on right and left.
    assert 0 <= u <= w <= 1 and 0 <= v <= z <= 1 and u*z != v*w
    return v-u, u, z-w, w


def physical(M):
    a, b, c, d = M
    assert d*(c+d) > 0
    assert all(0 <= point(M, p) <= 1 for p in [0, 1])
    inverse(M)


pairs = [(0, 3), (1, 2), (2, 1), (3, 0), (0, 1)]


def predict(x, F, settings=pairs):
    return [point(F, Q(x[i], x[i]+x[j])) for i, j in settings]


def solve(y, given_r=None):
    assert all(0 <= v <= 1 for v in y)
    if given_r is None:
        a, b, c, d, fifth = y
        assert (a-c)*(b-d) != 0
        ratio2 = Q((a-b)*(c-d), (a-c)*(b-d))
        assert ratio2 > 1
        r = Q(isqrt(ratio2.numerator), isqrt(ratio2.denominator))
        assert r*r == ratio2  # All generated examples have rational r.
    else:
        a, b, d, fifth = y
        r = given_r
    assert r > 1
    k = (r-1)/(r+1)
    H = compose(inverse(chart(a, b, d)), chart(Q(1), -k, Q(-1)))
    t = point(inverse(H), fifth)
    assert t > 0
    lam = ((1+k)/t-2)/(1-k)
    assert 0 < lam < 1
    f = [(1+lam*v)/2 for v in (1, -k, k, -1)]
    F = compose(H, (2, -1, 0, lam))
    physical(F)
    expected = predict(f, F)
    if given_r is not None:
        del expected[2]
    assert expected == y
    return f, F, r, lam


def spectrum(rho):
    assert len(rho) == 4 and all(0 < v < 1 for v in rho)
    b, a, A, B = sorted(1/v-1 for v in rho)
    assert 0 < b < a < A < B and b+B == a+A
    return (a+A)/2, a*A, b*B


def joint(f, rho):
    C, PA, PB = spectrum(rho)
    L = PA/(f[0]-f[1])
    assert L == PB/(f[0]-f[2])
    delta2 = 4*(C*C-L*f[0])
    assert delta2 > 0
    h = sorted(1/v-1 for v in rho)
    for i, lower, upper in [(1, h[1], h[2]), (2, h[0], h[3])]:
        assert delta2+4*L*f[i] == (upper-lower)**2
        assert (1+C)-(upper-lower)/2 == 1+lower
        assert (1+C)+(upper-lower)/2 == 1+upper
    return L, delta2


F0 = detector(Q(1, 8), Q(1, 2), Q(3, 4), Q(2, 3))
channels = [F0, detector(0, 1, 1, 1), detector(1, 0, 1, 1),
            detector(Q(3, 5), Q(1, 10), Q(2, 3), Q(2, 5))]


def sweep():
    grid = list(product(range(4), repeat=2))
    n = 0
    for x in [(1672, 1648, 1656, 1632), (2172, 2064, 2148, 2040),
              (19, 8, 14, 3), (100002, 100000, 100001, 99999)]:
        for F in channels:
            y = predict(x, F)
            f, recovered, r, lam = solve(y)
            assert f == [Q(t, x[0]+x[3]) for t in x]
            assert predict(f, recovered, grid) == predict(x, F, grid)
            assert point(F, 0) == point(recovered, 0)
            assert point(F, 1) == point(recovered, 1)
            n += 1
    print('PASS', n, 'exact five-setting reconstructions, all 16 ordered pairs per case')


def controls():
    rho = [1/(1+h) for h in [Q(9, 5), Q(1, 10), Q(19, 10), Q(1, 5)]]
    C, PA, PB = spectrum(rho)
    r = PA/PB
    k = (r-1)/(r+1)
    v = [1, -k, k, -1]
    # Different strength origins, identical first four readings AND spectra.
    F1 = compose(F0, (2, 1, 0, 4))
    Ys = []
    for lam, F in [(Q(2, 5), F0), (Q(4, 5), F1)]:
        f = [(1+lam*t)/2 for t in v]
        y = predict(f, F)
        assert solve(y)[0] == solve(y[:2]+y[3:], r)[0] == f
        L, delta2 = joint(f, rho)
        print('lambda', lam, 'L', L, 'delta^2 / m^2', delta2, 'readings', *y)
        Ys.append(y)
    assert Ys[0][:4] == Ys[1][:4] and Ys[0][4] != Ys[1][4]
    print('PASS four opposite settings and identical gap fractions hide the origin')
    # All measured probabilities valid, extrapolation to a pure right tag invalid.
    bad = predict([(1+Q(2, 5)*t)/2 for t in v], (20, -1, 0, 20))
    assert all(0 < y < 1 for y in bad)
    for label, test in [
            ('unphysical detector endpoint', lambda: solve(bad)),
            ('negative squared detuning', lambda: joint([(1+Q(1, 4)*t)/2 for t in v], rho)),
            ('repeated detector output', lambda: solve([Q(1, 2)]*5))]:
        try:
            test()
        except AssertionError:
            print('rejected', label)
        else:
            raise AssertionError(label)


if __name__ == '__main__':
    sweep()
    controls()

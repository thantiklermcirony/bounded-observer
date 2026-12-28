"""R358. Synthetic two-call controls and exact tail bounds. Standard library."""
from fractions import Fraction as F
from math import comb, sqrt
from cmath import exp


def gap(d):
    return (abs(d)*sqrt(4+d*d)-d*d)/8


def inner(u, v):
    return sum(a.conjugate()*b for a, b in zip(u, v))


def witness(c, d):
    assert c*c+d*d <= 1+1e-14
    err = gap(d)
    h, l, r = 1/sqrt(2), sqrt(.5-2*err), 2*sqrt(err)
    j = 1j if d >= 0 else -1j
    cols = [(h, h, 0), (-j*l, j*l, r), (h*r, -h*r, -j*sqrt(2)*l)]
    for k, u in enumerate(cols):
        for n, v in enumerate(cols):
            assert abs(inner(u, v)-(k == n)) < 1e-13
    a = [h*z for z in cols[0]]
    b = [h*z for z in cols[1]]
    events = [abs(inner(path, path).real-abs(path[1])**2) for path in (a, b)]
    events += [abs(path[1])**2 for path in (a, b)]
    assert max(abs(x-y) for x, y in zip(events, [.25, .25+err, .25, .25-err])) < 1e-13
    # Average the interference term only. A mean phase is not a unitary.
    def last(z):
        return abs(a[1])**2+abs(b[1])**2+2*(z*a[1]*b[1].conjugate()).real
    probs = [last(z) for z in (1, -1, complex(c, d))]
    assert max(abs(x-y) for x, y in zip(probs, [.5-err, .5-err, .5+err])) < 1e-13
    assert abs(4*err**2 - d*d*(.25-err)) < 1e-13
    return err


def upper(n, p, k):
    a, b = p.numerator, p.denominator
    return F(sum(comb(n, j)*a**j*(b-a)**(n-j) for j in range(k, n+1)), b**n)


def decision(joint, phase):
    if len(joint) != 4 or len(phase) != 3 or sum(joint) != 400:
        raise ValueError("Four joint counts summing to 400 and three separate final counts")
    if not all(type(k) is int and 0 <= k <= 400 for k in [*joint, *phase]):
        raise ValueError("Use integer counts in [0,400]")
    return min(joint) >= 68 and min(phase) >= 168 and max(phase) <= 232


def certify():
    # Each count is a separate binary event. No independence across events assumed.
    drift = F(1, 200)
    q, half = F(1, 4), F(1, 2)
    reject = 4*upper(400, 1-q+drift, 333) + 6*upper(400, half+drift, 233)
    # At least one of the seven witnesses for any small device is fixed in advance.
    miss = F(3, 20)
    assert F(19, 20)**2*(q-miss) > 4*miss**2
    accept = max(upper(400, q-miss+drift, 68), upper(400, half-miss+drift, 168))
    assert accept < F(4171, 10**6) and reject < F(7171, 10**6)
    assert decision([68, 110, 110, 112], [168, 200, 232])
    assert not decision([67, 111, 110, 112], [168, 200, 232])
    assert not decision([100]*4, [167, 220, 232])
    assert not decision([100]*4, [168, 220, 233])
    print('1600 launches. Conditional drift <= 0.005. |Imaginary mean| >= 0.95.')
    print(f'Small-model pass upper bound {float(accept):.10f}')
    print(f'Target fail upper bound {float(reject):.10f}')


if __name__ == '__main__':
    for k in range(101):
        for n in range(80):
            z = (k/100)*exp(2j*3.141592653589793*n/80)
            witness(z.real, z.imag)
    print('8080 noisy switch settings checked. All saturating unitaries pass.')
    for d in (0, .5, .95, 1):
        print(f'|d|={d:.2f}  sharp gap={witness(0, d):.10f}')
    certify()

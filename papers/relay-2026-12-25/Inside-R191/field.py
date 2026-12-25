"""R191. Exact design inequalities and independent illustrative propagation.

Python 3.10+, standard library. Run with python -B field.py.
The ODE integration is a numerical check, separate from the rational bounds.
"""
from fractions import Fraction as F
from math import cos, cosh, expm1, isclose, pi, sin, sinh, sqrt, tan, tanh


def bounds():
    # Two different admissible local kinetic signs have opposite curvature.
    h, k = F(1), F(1, 2)
    pmin, pmax, qmax, fmax = 1, 2, k*k, 0
    g = h*h*qmax/(2*pmin)
    e = (h*fmax/pmin + g)/(1-g)
    beta = h*h/(2*pmin)*((1+e)/(1-e))**2
    assert e == F(1, 7) and beta == F(8, 9)
    load = F(1, 128)
    # W(t) = [4t(1-t)]^3 has area 16/35.
    mass = 64*(F(1, 4)-3*F(1, 5)+3*F(1, 6)-F(1, 7))
    assert mass == F(16, 35) and 2*load*beta < 1
    cb = h*mass*mass*(1-e)**4/(4*pmax*(1+e)**2)
    margin = 2*load**2*cb/((1+load*beta)*(1+2*load*beta))
    assert margin == F(6561, 5082917000)
    assert margin > 4*F(3, 10**7)
    # Frozen matter check for the p = 1 example.
    L = F(5, 4)
    r = 2*load/k**2
    assert r == F(1, 16)
    slope, curve = 4*L*r, 24*L**2*r
    assert min(1-slope, 4-4*slope-curve, 8-slope-curve) > 0
    print(f"curvature margin >= {margin} = {float(margin):.12g}")
    return float(margin)


def pulse(t):
    return (4*t*(1-t))**3


def local_return(sign, setting, n, offset=0, width=1):
    # p = +/-1, Q = 1/4. On [a,b] propagate the chosen baseline wall.
    # Below b the pulse is zero and the baseline has Y(L)=1, Y'(L)=0.
    # State (u,flux), flux = p*u'. Exact constant-coefficient transfers.
    k = 0.5
    if sign == 1:
        u, flux = cos(k), k*sin(k)
    else:
        u, flux = cosh(k), k*sinh(k)
    for j in range(n):
        t = ((j+0.5)/n-offset)/width
        w = sqrt(k*k + setting*(pulse(t) if 0 < t < 1 else 0))
        phase = w/n
        c, s = (cos(phase), sin(phase)) if sign == 1 else (
            cosh(phase), sinh(phase))
        u, flux = c*u+sign*s*flux/w, -w*s*u+c*flux
    S = (1j*k*u-flux)/(1j*k*u+flux)
    assert abs(abs(S)-1) < 1e-12
    readout = -1j*k*(1-S)/(1+S)
    assert abs(readout + flux/u) < 1e-12
    return readout.real


def signed_curvature(margin):
    for sign in (1, -1):
        prev = None
        for n in (2048, 4096):
            f = [local_return(sign, j/128, n) for j in range(3)]
            d = f[2]-2*f[1]+f[0]
            assert abs(f[0]) < 1e-11 and f[0] < f[1] < f[2]
            assert sign*d > margin
            if prev is not None:
                assert isclose(d, prev, abs_tol=2e-11)
            prev = d
        print(f"p={sign:+d}  F = " + ", ".join(f"{v:.11f}" for v in f)
              + f"  second difference = {d:+.11g}")


def translated_comparison():
    # A common unknown monotone scale preserves the identity of the middle value.
    f = F(1, 128)
    q = F(1, 4)
    s = F(1, 512)
    mass = F(4, 35)
    g = q/2
    e = (f+g)/(1-g)
    beta = ((1+e)/(1-e))**2/2
    assert s*beta < 1
    fs = f+s*mass*(1+e)**2/(1-s*beta)
    gs = (q+s)/2
    es = (fs+gs)/(1-gs)
    assert fs < F(1, 100) and es < F(1, 5)
    z = F(1, 5)
    lower = (z-(2*z+z*z)*(q+s))/2-(1+z)*F(1, 100)
    assert lower > F(1, 32)
    margin = s*mass/4/32
    assert margin == F(1, 573440)
    # Unloaded and loaded frozen stress conditions over the pulse supports.
    xmax = F(3, 4)
    a, b = xmax*16*s*4, xmax**2*384*s*4
    assert min(1-a, 4-4*a-b, 8-a-b) > 0
    print(f"translated pulse sign margin at s=1/512 > {margin}")
    for sign in (1, -1):
        n = 8192
        left, right = [local_return(sign, float(s), n, x, 0.25)
                       for x in (0, 0.25)]
        assert min(left, right) > 0
        assert sign*(right-left) > margin
        print(f"p={sign:+d}  left={left:.11f}  right={right:.11f}")


def inverse_example():
    # Recover p, Q from two scalar squared amplitudes at rational points.
    for j in range(1, 66):
        t = F(j, 65)
        p, dp = 2-t*t, -2*t
        w = 2*(6-5*t*t)/(3-t*t)
        y0, d0, dd0 = t, 1, 0
        y1, d1, dd1 = (3*t-t**3)/2, (3-3*t*t)/2, -3*t
        assert p*dd0+dp*d0 + 2*y0 == 0
        assert p*dd1+dp*d1 + (2+w)*y1 == 0
        assert w > 0 and y0 > 0 and y1 > 0
        # The sign of each root is set by the right-end normalization.
        g0, g1 = y0*y0, y1*y1
        dy0, dy1 = 2*y0*d0/(2*g0)*y0, 2*y1*d1/(2*g1)*y1
        integral = 2*t**3-t**5
        assert w*y0*y1 == 6*t**2-5*t**4
        recovered = -integral/(y0*dy1-dy0*y1)
        assert recovered == p
        assert -(dp*dy0+recovered*dd0)/y0 == 2
    print("two-background reconstruction identities at 65 rational points")


def rank_margin():
    A = 4096
    r = F(2*5*22, 3*7*A)  # pi < 22/7
    assert 4-135*r > 0 and 8-141*r > 0
    delta = (15*r/4+5*r*r/4)/A
    assert 0 < delta < 1
    # exp(delta)-1 <= delta/(1-delta). Numerical comparison for clarity.
    assert expm1(float(delta)) <= float(delta/(1-delta))
    err = 2*delta/(1-delta)+3*A*r*r/8
    assert err < F(11, 1000)
    print(f"relative reflection error < {float(err):.10f}")
    return float(err)


def sweep(j, n):
    A = 4096
    r = 2*j*pi/(3*A)
    w0 = sqrt(1+r)
    u, v = sin(A*w0)/w0, cos(A*w0)
    for i in range(n):
        t = (i+0.5)/n
        W = 1-t**3*(10-15*t+6*t*t)
        w = sqrt(1+r*W)
        c, s = cos(A*w/n), sin(A*w/n)
        u, v = c*u+s*v/w, -w*s*u+c*v
    return (1j*u-v)/(1j*u+v)


def finite_rank_check(err):
    prev = None
    for n in (8192, 16384):
        baseline = sweep(0, n)
        row = [sweep(j, n)/baseline for j in range(6)]
        assert all(abs(z-(-1)**j) < err for j, z in enumerate(row))
        if prev is not None:
            assert max(abs(w-z) for w, z in zip(prev, row)) < 1e-7
        prev = row
    print("real relative returns = " + ", ".join(f"{z.real:+.7f}" for z in row))


if __name__ == "__main__":
    signed_curvature(bounds())
    translated_comparison()
    inverse_example()
    finite_rank_check(rank_margin())

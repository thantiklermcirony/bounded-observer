"""Numerical checks of Finite.md, in the generous-cap example a=w=s=1.
Only standard library functions are used. The proof uses continuous profiles.
"""
from math import exp, expm1, hypot, log1p, pi, sinh, sqrt

t = sqrt(1.5)
rho = (4 + t) / 2
k = 1 / (2 * sqrt(t))
v0 = sqrt(rho / 3)
H = hypot(v0, k)
Lc = 2.0


def step(x):
    if x <= 0 or x >= 1:
        return float(x >= 1), 0.0
    a, b = exp(-1 / x), exp(-1 / (1 - x))
    return a / (a + b), a*b*(x**-2 + (1-x)**-2)/(a+b)**2


def S(x):
    return sinh(k*x) / k


def volume(x):
    return pi*(sinh(2*k*x) - 2*k*x)/k**3


def check_clock(slope, Z, density, required):
    # Worst orientation of the target two-form
    B2 = t * Z**2 * max(slope**2, Z**2)
    assert 2*density - slope**2 - 2*Z**2 - B2 >= required**2 - 1e-9


def collar_speed(u, r):
    y = k*(1-step(u/Lc)[0])
    return hypot(1, r*y)


def check(R, n):
    F = R + 0.5
    r0 = S(R)
    r = S(R+1)
    d = 1 / n
    half_energy = rho*volume(R+1)
    f = R
    for j in range(n):
        x = d*(j+0.5)
        slope = 1-step(x)[0]
        check_clock(slope, S(f+d*slope/2)/S(R+x), rho, 1)
        f += d*slope
    assert abs(f-F) < 1e-10
    for j in range(round(n*Lc)):
        u = j*d
        h = collar_speed(u, r)
        rm = r + d*h/2
        p = collar_speed(u+d/2, rm)
        c, dc = step((u+d/2)/Lc)
        y, dy = k*(1-c), -k*dc/Lc
        v = hypot(v0, y)
        theta = 3*v + rm*y*dy/(p*v)
        assert abs(dy) <= rho and 0 <= theta <= 3*H + 1e-12
        check_clock(0, S(F)/rm, rho, 1)
        half_energy += d*4*pi*rm**2*rho
        r += d*p

    # Closed turn
    r1, closed = r, 2*half_energy
    for j in range(2*n):
        c, dc = step((j+0.5)*d/2)
        p, dp = 1-2*c, -dc
        rm = r + d*p/2
        v = sqrt(v0**2 + (p*p-1)/rm**2)
        b = v+(dp/rm-(p*p-1)/rm**2)/v
        assert abs((1-p*p-2*rm*dp)/rm**2 + v*v+2*b*v-rho) < 1e-11
        assert 0 <= b+2*v <= 3*v0
        check_clock(0, S(F)/rm, rho, 1)
        closed += d*4*pi*rm**2*rho
        r += d*p
    assert abs(r/r1-1) < 1e-10

    # AF return. Invert the primitive of 1/A at the integrated step speed.
    e = 1/(1+F)
    factor = k*e/(1+e)
    L = log1p(e*expm1(k*F)/(1+e))/factor
    count = round(n*(L+1))
    du = (L+1)/count
    D = flux = added = 0
    mu = v0**2*r1**3
    for j in range(count):
        u = (j+0.5)*du
        c = step(u)[0]*step(L+1-u)[0]
        z = log1p((1+e)/e*expm1(factor*(D+c*du/2)))/k
        D += c*du
        A = (exp(-k*z)+e)/(1+e)
        density = A*A + (1+t/2)*exp(-2*k*z)
        r = r1+u
        check_clock(-c*A, S(F-z)/r, density, A)
        v = sqrt((mu+du*r*r*density/2)/r**3)
        assert (density + 3*v*v)/(2*v) < 3*v0 + 1e-8
        flux += du*4*pi*S(F-z)**2*c*A
        mu += du*r*r*density
        added += du*r*r*density
    assert abs(D-L) < 1e-8
    assert abs(flux/volume(F)-1) < 5/n**2
    density = ((exp(-k*F)+e)/(1+e))**2 + (1+t/2)*exp(-2*k*F)
    for j in range(n):
        x = (j+0.5)*d
        r = r1+L+1+x
        dm = d*r*r*density*(1-step(x)[0])**2
        mu += dm
        added += dm
    af = half_energy + 4*pi*added
    rt = 4*max(mu, r)
    for j in range(n):
        x = (j+0.5)*d
        c, dc = step(x)
        r = rt*(1+x)
        v = sqrt(mu/r**3)*(1-c)
        p2 = 1-mu*(1-(1-c)**2)/r
        assert p2 > 0 and abs(r*(1-p2+r*r*v*v)/mu-1) < 1e-10
        assert abs(sqrt(mu/r**3)*(1.5*(1-c)-(1+x)*dc)) <= 3*H
    return closed/r0**2, af/r0**2, mu/r0**3, abs(flux/volume(F)-1)


def check_neck(n):
    # Trace on the negative-p ramps, and logarithmic reduction of v
    yc, ramp, A0 = k/4, 2, 10
    for j in range(n):
        x = (j+0.5)/n
        c, dc = step(x)
        assert yc*dc/ramp < min(rho, 3*v0*(H-hypot(v0, yc)))
        assert 0 <= v0*(3*c + dc/A0) <= 3*H
        for y, dy in ((yc*c, yc*dc/ramp), (yc*(1-c), -yc*dc/ramp)):
            v = hypot(v0, y)
            for r in (10, 1e6):
                theta = 3*v - r*y*dy/(hypot(1, r*y)*v)
                assert 0 <= theta <= 3*H
    rs = exp(-A0)/(2*v0)
    for d in (rs/4, rs/40, rs/400):
        mu = v0**2*(2*d)**3
        for j in range(n):
            x = 1-(j+0.5)/n
            r = d*(1+x)
            mu -= rho*step(x)[0]**2*r*r*d/n
            assert mu/r < 0.5
        assert v0**2*d**3 <= mu <= 8*v0**2*d**3
        print(f"d={d:.6g}  mu={mu:.6g}  mu/d^3={mu/d**3:.6g}")


if __name__ == "__main__":
    print(" R   steps/unit  Eclosed/rR^2   Eaf/rR^2    mu/rR^3    rel.flux error")
    for R in (5, 10, 15, 20):
        for n in (200, 400):
            closed, af, mass, err = check(R, n)
            print(f"{R:2} {n:9} {closed:15.5f} {af:12.5f} {mass:11.5f} {err:15.3g}")
    check_neck(400)


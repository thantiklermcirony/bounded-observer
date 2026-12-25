"""R188 local wave construction. Python standard library. Run with assertions."""
from cmath import exp as cis_exp
from math import (ceil, comb, cos, exp, factorial, fsum, log, log2, pi,
                  sin, sqrt)
from itertools import product


def cis(x):
    return cis_exp(1j*x)


mu = 2.5
r = pi*sqrt(7/15)
d = .2
N = 3
eta = 1/36
lam = 768768
h = pi/8


def verify_string():
    # Positive harmonics doubled. Remainder O(cutoff^-3).
    f2 = [(sin(pi*n*d)/(pi*n*d))**4 for n in range(1, 10001)]
    a0 = 2*fsum(f2)
    a1 = 2*fsum(z*(-1)**n for n, z in enumerate(f2, 1))
    a2 = 2*fsum(z*n*n/(n*n-mu*mu) for n, z in enumerate(f2, 1))
    assert abs(a0-7/3) < 1e-11 and abs(a1+1) < 1e-11
    assert abs(a2+10/pi**2) < 1e-11 and abs(a0+r*r*a2/2) < 2e-11
    # Integral over two sound circuits. Check isolated mode closure.
    steps = 1024
    for phase in [0., .63, 2.]:
        for n in [1, 2, 3, 4, 7, 43]:
            q = sum((1+r*cos(2*pi*mu*2*j/steps+phase))
                    * cis(2*pi*n*2*j/steps) for j in range(steps))/steps
            assert abs(q) < 1e-12

    # Independent real-space triangle cross-correlation (c=L=1).
    def overlap(t):
        w = abs(t % 1-.5)/d
        return (max(2-w, 0)**3-4*max(1-w, 0)**3)/(6*d)

    def mixed(shift, phase):
        steps = 20000
        return fsum(overlap(j/steps) *
                    (1+r*cos(2*pi*mu*(j/steps-shift)+phase))
                    for j in range(2*steps)
                    if shift <= j/steps <= shift+2)/steps
    for offset in [-.10, -.063, 0, .035, .1]:
        for phase in [0., .38, 1.]:
            assert abs(mixed(offset, phase)-2) < 1e-10
    bad = mixed(.25, 0.)
    assert abs(bad-2) > 1e-3
    print("Static, cross and cosine sums: %.8f %.8f %.8f" % (a0, a1, a2))
    print("15 in-gap starts preserve integral 2. Delayed by T/4: %.8f" % bad)


def weyl(s):
    # Apply individual displacements/rotations in physical time order.
    z = 0j
    p = 0.
    alpha = sqrt(h/2)
    beta = -alpha
    w = cis(-pi*s/2)
    for op, value in [('D', -beta), ('R', w.conjugate()), ('D', -alpha),
                      ('R', w), ('D', beta), ('R', w.conjugate()),
                      ('D', alpha), ('R', w)]:
        if op == 'D':
            p += (value*z.conjugate()).imag
            z += value
        else:
            z *= value
    assert abs(z) < 1e-14 and abs(p-h*sin(pi*s/2)) < 1e-14
    return cis(p)


def verify_weyl():
    for s in range(-75, 76):
        weyl(s/25)
    for x, y, z in product([1, -1], repeat=3):
        assert abs(weyl(x+y+z)-cis(-h*x*y*z)) < 1e-14

    def observe(u, w, v=0):
        return sqrt(1-v*v)*weyl(1+u+w)*weyl(-1+u+w).conjugate()
    a, b, c, d0 = [observe(*uw) for uw in product([1, -1], repeat=2)]
    score = (abs(a*d0-b*c)+abs(a*d0)+abs(b*c))/2
    split = (observe(1, -1, 1/43)*observe(1, -1, -1/43).conjugate()).real
    assert abs(score-2) < 1e-14 and abs(split-1+43**-2) < 1e-14
    print("Weyl loop score %.8f, population %.8f" % (score, split))


def B(n):
    return 4**(3*n)*factorial(3*n)**2/factorial(6*n+1)


linear = -lam*eta*B(1)


def phi(s):
    # Independent binomial expansion for the original square-root integral.
    u = 1.
    answer = []
    for n in range(1, 24):
        u *= (1.5-n)/n * (eta*s/N)
        answer.append(u*B(n))
    return -2*N*lam*fsum(answer)


def coefficients(M, P, kappa):
    # Ordinary complex Taylor series then expand sin^n into harmonics.
    z = [0.]*(M+1)
    if P == 1:
        z[1] = h
    else:
        arcs = [0.]*(M+1)
        for j in range((M+1)//2):
            arcs[2*j+1] = comb(2*j, j)/(4**j*(2*j+1)*kappa)
        powers = arcs[:]
        b = .5
        for n in range(2, M+1):
            powers = [fsum(arcs[k]*powers[j-k] for k in range(1, j+1, 2))
                      for j in range(M+1)]
            b *= (1.5-n)/n
            c = -2*N*lam*b*(eta/N)**n*B(n)/P
            for j in range(n, M+1):
                z[j] += c*powers[j]
    g = [1+0j]
    for j in range(1, M+1):
        g.append(sum(1j*n*z[n]*g[j-n] for n in range(1, j+1))/j)
    assert sum(map(abs, g)) < 2
    coeff = [0j]*(2*M+1)
    for n in range(M+1):
        for j in range(n+1):
            coeff[M+2*j-n] += g[n]*comb(n, j)*(-1)**j/(2j)**n
    assert sum(map(abs, coeff)) <= 2
    return coeff


def reflect(a, v):
    d0 = 2*sum(t.conjugate()*x for t, x in zip(a, v))
    return [x-d0*t for t, x in zip(a, v)]


def check_correction(s, coeff, kappa, P, eps):
    M = len(coeff)//2
    pad = sqrt(1-sum(map(abs, coeff))/2)
    # Work in the common output basis before the final local basis change.
    a = [(c/abs(c) if c else 1)*sqrt(abs(c)/2)*cis(-j*kappa*s)
         for j, c in enumerate(coeff, -M)]+[pad, 0.]
    b = [sqrt(abs(c)/2) for c in coeff]+[0., pad]
    state = [-z for z in reflect(a, reflect(b, a))]
    target = cis(h*sin(pi*s/2) if P == 1 else (phi(s)-linear*s)/P)
    err = sqrt(fsum(abs(x-target*y)**2 for x, y in zip(state, b)))
    assert P*err <= eps/2
    return err


def budget(P, eps):
    if P == 1:
        kappa = pi/2
        M = 0
        while exp(h)*h**(M+1)/factorial(M+1) > eps/12:
            M += 1
    else:
        kappa = pi/12
        bound = 2*N*lam*B(2)*(1-sqrt(1-1/18)-1/36)/P
        assert exp(bound) < exp(.610) < 2
        M = ceil(2*log2(24*P/eps))
        assert 2*2**(-(M+1)/2) <= eps/(12*P)
    coeff = coefficients(M, P, kappa)
    for i in range(-30, 31):
        check_correction(i/10, coeff, kappa, P, eps)
    a = kappa/(4*pi)
    b = a*(1+r)
    sigma = sqrt(pi*sqrt(2500/3))
    mean = 4*pi*(7/3)*(M+a*(1+36*r/11))
    q = mean + 2*sigma*sqrt(log(36*b*P*sigma/eps))
    assert 18*b*P*sigma*exp(-(q-mean)**2/(4*sigma**2)) < .500001*eps
    exposure = 18*b*P*q + (3*abs(linear) if P != 1 else 0.)
    print("P=%4d eps=%.0e M=%2d Q=%.3f exposure<=%d" %
          (P, eps, M, q, ceil(exposure)))
    return M, ceil(exposure)


if __name__ == "__main__":
    verify_string()
    verify_weyl()
    assert budget(1, 1e-3) == (5, 1710)
    assert budget(1, 1e-6) == (7, 2245)
    assert budget(1024, 1e-3) == (50, 1901125)
    assert budget(1024, 1e-6) == (70, 2627254)
    print("PASS")

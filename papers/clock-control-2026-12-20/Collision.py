"""Finite-range collision bounds, mass-shell samples and the encoded read.
Standard library. No experimental data or wave-packet evolution.
"""
from cmath import exp
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import comb, cos, pi, sqrt


M_PLUS, M_MINUS = 17*10**49, 3*10**49
D = M_PLUS-M_MINUS
T = F(5, 4)
w = F(1, 10**14)


def bounds(B, L):
    assert 2/w < M_MINUS
    assert B**2/(32*F(M_MINUS)) + B/F(256) < B/F(64)
    assert F(26, B) < w and F(1300, B**2) < w*w
    # Bounds on derivatives of U(q) and the demodulated packet times U.
    derivatives = [1]
    for j in range(4):
        derivatives.append(sum(comb(j, k)*2*7**k*derivatives[j-k] for k in range(j+1)))
    assert derivatives == [1, 2, 18, 190, 2410]
    assert all(d <= 10**j for j, d in enumerate(derivatives))
    # Dispersion and inverse derivatives in the momentum box, in units of B.
    ka2 = F(2, 32**2)
    assert 4*ka2 == F(1, 128)
    f2, f3 = 16*ka2, 96*ka2
    assert f2 == F(1, 32) and f3 == F(3, 16)
    assert 8*f2 <= F(1, 4) and 96*f2*f2+16*f3 < 4
    assert 2*2*(1+3+1+1)**2 < 200
    delta = 147/(2*M_MINUS*w*w)+392/(B*L*L)
    eps = delta+32*(24/w)**4/B**3
    eta = (F(16, B)**2*49/w**2 + F(4, B)**2*196/w**2
           + F(32, B)**2*196/L**2)
    alpha = 3*eta+1568/(B**2*L**2)+2*(T+w)*delta
    assert eps < F(2, 10**8) and eta < F(1, 10**20)
    assert alpha < F(5, 10**8)
    assert 2*(7/w+delta) < 15/w
    cook = F(4, 10**18)
    assert 400**2 * F(2, 3)*(4*w)**3 < cook**2
    vector = cook+alpha+F(3, 2)*eps
    assert vector < F(81, 10**9) and vector**2 < F(7, 10**15)
    assert 2*vector < F(2, 10**7)
    off = (30/w+42/w**2)/D+2*cook
    assert off < F(1, 10**16)
    detuned = 2*(vector+F(4, 3)*F(22, 7)*10**8*w)
    assert detuned < F(9, 10**6)
    print(f"B={B:.0e}  L={float(L):.0e}")
    print(f"  dispersion {float(eps):.8g}  cutoff {float(eta):.8g}  match {float(alpha):.8g}")
    print(f"  state bound {float(vector):.8g}  binary mean error {float(2*vector):.8g}")
    print(f"  unmodulated contrast bound {float(off):.8g}")
    print(f"  mean error with detuning up to 1e8 below {float(detuned):.8g}")


def shells(B):
    """Invert F independently by bisection using all three on-shell energies."""
    with localcontext() as ctx:
        ctx.prec = 125
        b = Decimal(B)
        worst = Decimal(0)
        cases = 0
        for e in (-b/8, -1, 0, b/19, b/8):
            for v, tag, k1, k2 in ((0, 0, 0, 0), (b/4, b/4, b/32, b/32),
                                   (-b/4, b/5, b/87, 0), (b/12, b/5, b/106, b/71)):
                # Take tag momentum along z and transverse momenta along x, y.
                v, tag, k1, k2 = map(Decimal, (v, tag, k1, k2))
                target = M_PLUS+b+e
                for m in (M_PLUS, M_MINUS):
                    K = b+(M_PLUS-m)
                    low, high = -b/4, b/4
                    for _ in range(360):
                        u = (low+high)/2
                        p1, p2 = (K+u+v)/2, (v-K-u)/2
                        t1 = (p1*p1+k1*k1).sqrt()
                        t2 = (p2*p2+k2*k2).sqrt()
                        energy = (m*m+tag*tag).sqrt()+t1+t2
                        if energy > target:
                            high = u
                        else:
                            low = u
                    assert p1 >= b/4 and -p2 >= b/4
                    assert abs((p1+p2+tag)-(v+tag)) < Decimal("1e-70")
                    assert Decimal(127)/128 <= (p1/t1-p2/t2)/2 <= 1
                    worst = max(worst, abs(energy-target))
                    cases += 1
        # Absolute residuals after subtracting the common ~1e50 energy.
        assert worst < Decimal("1e-66")
        print(f"  {cases} on-shell checks, absolute energy mismatch below 1e-66")


def read():
    # Composite Simpson integration of g after rescaling q by w.
    n = 512
    pulse = lambda x: (4/3)*cos(pi*x/2)**4
    area = (2/(3*n))*sum((1 if i in (0, n) else 4 if i % 2 else 2)
                          * pulse(-1+2*i/n) for i in range(n+1))
    assert abs(area-1) < 1e-14
    # U=(I+ZO)/sqrt(2). Compare tag populations with equatorial means.
    for axis in (-2.1, -0.34, 0., .7, 2.5):
        z = exp(1j*axis)
        for p in (0., .03, .5, .86, 1.):
            for phase in (-2., 0., .5, 2., 3.14):
                a, b = sqrt(p), exp(1j*phase)*sqrt(1-p)
                c, d = (a+z.conjugate()*b)/sqrt(2), (b-z*a)/sqrt(2)
                mean = 2*(b.conjugate()*z*a).real
                assert abs(abs(c)**2-abs(d)**2-mean) < 2e-15
                assert abs((c-z.conjugate()*d)/sqrt(2)-a) < 2e-15
                assert abs((d+z*c)/sqrt(2)-b) < 2e-15
    print("Pulse area, reversible read and five equatorial axes checked.")


if __name__ == "__main__":
    for baseline, width in ((2*10**26, F(1, 10**8)), (2*10**38, w)):
        bounds(baseline, width)
        shells(baseline)
    read()

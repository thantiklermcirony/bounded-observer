"""Check the reduced logarithmic metric calculations of Metric.md."""
from fractions import Fraction as Q
from math import cos, sin, pi, sqrt, fsum, log, isclose


def arctan_bounds(x):
    even_terms = [(-1)**j*x**(2*j+1)/(2*j+1) for j in range(18)]
    return sum(even_terms), sum(even_terms[:-1])


def margins():
    # Machin's formula, alternating series, all arithmetic in this part exact.
    a, b = arctan_bounds(Q(1, 5))
    c, d = arctan_bounds(Q(1, 239))
    lo, hi = Q(314159, 100000), Q(314160, 100000)
    assert lo < 16*a-4*d < 16*b-4*c < hi
    G, w = 32, Q(1, 4)
    i0 = 3*G**2/(2*w)
    i2 = G**2/(2*w**3)
    assert i0 == 6144 and i2 == 32768
    assert i0*(i0+i2*hi**2) < 45000**2
    K = 10**6
    top = i0/(K*lo)
    low = 9*i0/(11*K*hi)
    assert top < Q(1956, 10**6) and low > Q(160, 100000)
    vac = (16+(2500+hi**2/6)/49+hi**2/98)/(32*K*K*lo**2)
    linear = (2+Q(1, 49))*45000/(K*K*lo**2)
    assert vac+linear < Q(97, 10**6)**2
    assert vac+linear+top**2 < Q(196, 100000)**2
    print("Exact margins for K=10^6, hbar=1, G=32, width=1/4")
    print("Mean matter change < .001956, SD < .000097, RMS < .00196")
    print("At t=5 the mean exceeds .00160")
    N = 4096
    assert (N*w)**2 > 2*hi**2
    assert 2*G**2*hi**3/(3*w**6*N**6) < Q(14, 10**8)**2
    assert (N+Q(1,98))/(2*K*lo) < Q(66,100000)
    assert Q(50,49)/(4*K*lo) < Q(1, K)
    zero = (G**2/lo + Q(1,2) + Q(25,49))/(4*K*lo*(1-Q(1,K)))
    nonzero = i0*(2+Q(1,98))/(8*K*lo*(1-Q(66,100000)))
    assert zero+nonzero < Q(6,10000)
    assert 1/(1-Q(6,10000)) < Q(1001,1000)
    print("Timed weight, mean cutoff 4096: trace distance < 1.4e-7, exp moment < 1.001")


def vacuum(a, b):
    # K=hbar=1 in all normalized expressions below.
    ha, hb, dt = 1/(6+a), 1/(6+b), b-a
    r = dt % pi
    zero = dt**2+2500*(ha-hb)**2
    pairs = (ha-hb)**2*pi**2/6 + 2*ha*hb*r*(pi-r)
    return zero/(32*pi**2), pairs/(32*pi**2)


def mode(a, b, n):
    import cmath
    ha, hb = 1/(6+a), 1/(6+b)
    A = (b-a)*n/(2*pi)+(ha-hb)/(4*pi*n)
    B = (ha*cmath.exp(2j*n*(a-1))-hb*cmath.exp(2j*n*(b-1)))/(8*pi*n)
    assert A > 2*abs(B)
    freq = sqrt(A*A-4*abs(B)**2)
    lam = 2*abs(B)/(A+freq)
    return A, B, freq, lam


def direct_mode_integral(a, b, n, steps=4096):
    # Integrate the physical stress against the classical oscillator.
    # First term is the a^dag a coefficient. Second is the a^dag a^dag term.
    import cmath
    def terms(t):
        z = cmath.exp(1j*n*(t-1))/sqrt(2*n)
        p = (1j*n-1/(6+t))*z
        return (abs(p)**2+n*n*abs(z)**2)/(2*pi), (p*p+n*n*z*z)/(4*pi)
    dt = (b-a)/steps
    A = B = 0
    for j in range(steps+1):
        c, d = terms(a+j*dt)
        w = 1 if j in (0, steps) else (4 if j%2 else 2)
        A += c*w
        B += d*w
    return A*dt/3, B*dt/3


def spectra():
    for a, b in [(1., 1.125), (2., 4.5), (1., 1+pi), (1., 5.)]:
        for n in [1, 2, 4, 7]:
            A, B, freq, lam = mode(a, b, n)
            u, v = direct_mode_integral(a, b, n)
            assert abs(A-u) < 1.e-9 and abs(B-v) < 1.e-9
            assert abs(A-freq*(1+lam**2)/(1-lam**2)) < 1.e-12
            assert abs(abs(B)-freq*lam/(1-lam**2)) < 1.e-12
        exact = vacuum(a, b)[1]
        cut = 4096
        partial = 2*fsum(abs(mode(a, b, n)[1])**2 for n in range(1, cut+1))
        upper = (1/(6+a)+1/(6+b))**2/(32*pi**2*cut)
        assert -1.e-15 < exact-partial < upper+1.e-15
    print("16 direct physical stress integrals and 4 pair sums passed")
    print("Short intervals from a=1. Pair variance divided by cusp estimate")
    for j in (4, 8, 12, 16):
        dt = 2.**(-j)
        ratio = vacuum(1, 1+dt)[1]/(dt/(16*pi*49))
        print("2^-%d  %.8f" % (j, ratio))
    assert abs(ratio-1) < 1.e-5
    # At K=10^6 in the original vacuum even one high mode diverges for s=1.
    n = 10**9
    A, B, freq, lam = mode(1, 5, n)
    assert log(lam)+freq/10**6 > 1
    print("Single mode n=10^9 crosses the exponential-moment threshold at K=10^6")


def gcoef(n):
    if n == 0:
        return 32/sqrt(pi)
    z = n/4
    return 32*sqrt(2/pi)*pi**2*sin(z)/(z*(pi**2-z*z))


def pulse(dt, cut=4096):
    g2 = [gcoef(n)**2 for n in range(cut+1)]
    assert isclose(fsum(g2), 6144, rel_tol=1.e-12)
    assert isclose(fsum(n*n*v for n, v in enumerate(g2)), 32768*pi*pi, rel_tol=1.e-7)
    h = 1/(7+dt)
    mean = []
    fluct = []
    for n, v in enumerate(g2):
        w = max(n, 1)
        s = sin(n*dt)/n if n else dt
        c = cos(n*dt)
        mean.append(v*(dt-h*s*s/2))
        fluct.append(v*(w*(dt*dt+(dt-h*s*s)**2)+h*h*s*s*c*c/w))
    m = fsum(mean)/(4*pi)
    var = fsum(fluct)/(16*pi*pi)+sum(vacuum(1, 1+dt))
    return m/1.e6, sqrt(var)/1.e6


if __name__ == "__main__":
    margins()
    spectra()
    print("Launch series through n=4096. Time, mean D, SD D")
    for dt in (0.125, 1., 2., 3., 4.):
        m, sd = pulse(dt)
        assert 0 < m < .001956 and 0 < sd < .000097
        print("%.3f  %.10f  %.10f" % (1+dt, m, sd))

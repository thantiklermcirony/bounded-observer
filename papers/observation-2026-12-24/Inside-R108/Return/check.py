"""R108 Return. Reproduce sufficient bounds with rational arithmetic."""
from fractions import Fraction as F
from math import comb

# Dimensionless times and comoving distances use the endpoint separation.
guide = 32
sender = F(31, 2)
receiver = F(33, 2)
T = 8
bits = 72
pi_lo, pi_hi = F(3141, 1000), F(22, 7)
alpha = 2**18
beta_hi = pi_hi/(2*alpha)
K = 10**23
M = 10**84
L = 10**18
B = 4*(alpha+1)
Emax = 48*B**2
C = 2*10**14
d = 2*10**43


def up(x, places):
    n = -((-F(x)*10**places)//1)
    k = 10**places
    return f"{n//k}.{n%k:0{places}d}"


def atan(q):
    lower = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(10))
    return lower, lower+F(1, 21*q**21)


def path():
    x, y = atan(5)
    v, w = atan(239)
    assert pi_lo < 16*x-4*w < 16*y-4*v < pi_hi
    a = F(1, 2) + F(1, 8)
    assert 0 < 1-a < 1+a < 3 < 6-a < 6+a < 7
    assert ((6-a)-(1+a))/3 > receiver-sender == 1
    assert 2*T < 2*min(sender, guide-receiver)
    assert T*d < F(1, 100)*10**60
    print("Direct null time between 0.5 and 3 separation units")
    print("Final window 7 to 8 separation units. No reflections.")
    print("Latest example delay =", T*d)


def detector():
    assert F(128, 35) < 4 and 8*pi_hi < 26 and 32*pi_hi < 101
    assert beta_hi < 1
    H = sum(F(1, j) for j in range(1, 512))
    integral = F(128, 35)**2 * F(comb(16, 8), 2**16)
    assert H < F("6.82") and 3*integral < 8
    assert 1-(pi_hi/64)**2/2 > F(99, 100)
    variance = ((H+F(100, 99))/2 + F(guide*8, 512))/pi_lo
    assert variance < F("1.42")
    loss = F("1.42")*beta_hi**2
    assert loss < F(52, 10**12)
    print("Reference bit error <=", up(loss, 15))
    return loss


def necessary(error):
    p = F(6, 10**11)+error
    x = pi_lo/2-F("1.56")
    assert 0 < x < 1 and 1-x*x/2+x**4/24 < 1-2*p
    minimum = F("1.56")**2*(1-2*p)/(4*p)
    assert minimum > 99*10**8
    assert pi_lo*minimum/768 > 4*10**7
    assert 16/minimum+error < F(2, 10**9)
    print("Matched design at <=6e-11 error needs alpha^2 > 9.9e9")


def energy():
    assert F(guide, 6) < 3**2
    assert 2*3*T*B**2 == Emax and Emax < 7**2*B**2
    # Free clocks + constant positive floor + field + cross form.
    h_max = (pi_hi/4)*(2*K+1) + guide*B**2 + 2*Emax + 2*3*7*B**2
    assert h_max < 2*K
    assert F(bits*2*K, d) < F(1, 10**17)
    print("Mean proper energy of all guides and clocks at example size < 1e-17")


def clock():
    # Real pulse functions in Parseval's bound.
    assert 3*B**2 < (2*10**6)**2
    assert (2*10**6)**2 * guide/pi_lo < (7*10**6)**2
    assert 2*(1+pi_hi)/pi_lo < 3  # sine series for the commutator
    assert 24*(alpha+1)**2 < 3*10**12
    assert 2*3*10**12 + 2*(7*10**6)**2 < C
    deriv = 16*52*C+101
    eta = 2*(F(8, 1)/(pi_lo*(K+1)))**8
    tail = eta * deriv**8
    energy_tail = eta * (2*10**6)*(deriv+26)**8
    sq = (2*tail)**2 + 2*T*B*3*(7*B*tail+energy_tail)
    assert sq < F(1, 10**24)
    print("Clock projection norm error < 1e-12")
    return F(1, 10**12)


def carried(error):
    assert 1-(pi_hi/64)**2/2 > F(99, 100)
    assert 1-(pi_hi/32)**2/2 > F(99, 100)
    assert F(99, 100)**4/pi_hi > F(1, 4)
    tail = F(16, alpha**2) + error
    assert tail < F(1, 10**9)
    minimum = pi_lo*alpha**2 / (32*3*8)
    assert minimum > 28*10**7
    # Off-pulse work by both clock couplings at the two comparison times.
    cross = 2*3*7*B**2*error
    assert cross < 50 and minimum*(1-tail)-2*cross > 27*10**7
    print("Low first-mode count at time 3 has probability <=", up(tail, 15))
    print("Wave energy then exceeds 2.8e8 / separation with probability > 1-1e-9")
    print("Constant scale: clock mean decrease then > 2.7e8 / separation")


def finite_channel():
    # Vector distance for a spectral cutoff, followed by a number cutoff.
    assert guide/pi_lo**2 < 4
    sq = F(4*T*B*7*B*2, 10**42)
    assert M == (10**42)**2 and sq < F(1, 10**26)
    assert M < 2**280 and 281/pi_lo < 10**2
    X = 2*T*B*10
    assert L > 12*X**2
    assert L > 100 and F(4, 2**100) < F(1, 10**26)
    print("Finite approximation per-bit event probability error < 2e-13")
    return F(2, 10**13)


def replay():
    # Optional numerical cross-check. No floats enter the certificates above.
    from math import comb, fsum, pi, prod, sin
    print("Standing-wave check, 4096 modes (diagnostic only)")
    for r in (0.5, 1, 3):
        spacing = int(2*guide*r)
        ene, phase, var = [], [], []
        for n in range(1, 4097):
            k = pi*n/guide
            x = n/spacing
            if n % spacing:
                pulse = sin(pi*x)/(pi*x)/prod(1-(x/j)**2 for j in range(1, 5))
            else:
                pulse = comb(8, 4-n//spacing)/70 if n//spacing <= 4 else 0
            a, b = sin(k*float(sender))*pulse, sin(k*float(receiver))*pulse
            ene.append(a*a/guide)
            phase.append(2*a*b*sin(5*k/r)/(pi*n))
            var.append(b*b/(pi*n))
        e, c, v = map(fsum, (ene, phase, var))
        assert abs(e-r*(128/35)**2*comb(16, 8)/2**17) < 1e-10
        assert abs(c-0.5) < 1e-10 and 0.25 < v < 1.42
        print(f"R={r}: G={c:.7f}, variance={v:.7f}, energy/alpha^2={e:.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    path()
    ideal = detector()
    energy()
    eps = clock()
    carried(eps)
    necessary(eps)
    cutoff = finite_channel()
    assert bits*(ideal+eps+cutoff) < F(4, 10**9)
    print("72-bit continuum error <=", up(bits*(ideal+eps), 15))
    print("72-bit finite approximation error <=", up(bits*(ideal+eps+cutoff), 15))
    replay()
    print("PASS")

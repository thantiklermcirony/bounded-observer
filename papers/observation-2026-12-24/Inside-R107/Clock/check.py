"""R107 Clock. Exact rational enclosures for a finite autonomous instrument."""
from fractions import Fraction as F
from math import comb, factorial

d, m, p = 256, 22, 12
K, N = 2**18, 2**40
a0, a1 = F(2, 5), F(13, 20)
g0, g1 = F(99, 100), F(101, 100)
b = F(1, 50)
delta = F(1, 25)
pi0, pi1 = F(3141, 1000), F(22, 7)
h0, h1 = F("1.38"), F("1.39")
ell = F(2, 5)


def rounded(x, places=10, up=True):
    k = 10**places
    n = -((-x*k)//1) if up else (x*k)//1
    return f"{n//k}.{n%k:0{places}d}"


def exp_bounds(x):
    assert 0 <= x <= 4
    y = sum(x**i / factorial(i) for i in range(30))
    return y, y + x**30 / factorial(30) / (1-x/31)


def atan_bounds(q):
    y = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(10))
    return y, y+F(1, 21*q**21)


def geometry():
    l, u = atan_bounds(5)
    v, w = atan_bounds(239)
    assert pi0 < 16*l-4*w < 16*u-4*v < pi1
    assert exp_bounds(h0)[1] < 4 < exp_bounds(h1)[0]
    l, u = exp_bounds(F("1.6"))
    v, w = exp_bounds(F(2))
    z, _ = exp_bounds(F("3.1"))
    assert F("4.95") < l < u < 5 and 7 < v < w < F("7.4") and z > 22
    assert a0/(4*u) > F(1, 50)
    assert a1*(w-1/w+u-1/u)*g1/4 < 2  # elapsed at x=2, B also bounds E
    assert a0*(z-1/l)*g0/4 > F("2.1")  # elapsed at x=3.1, E also bounds B
    tmax = F("2.1")/g0
    assert tmax+a1/(4*l) < F("2.2")  # E max r, variation smaller
    assert a1*(u+1/l)/4 < F("0.84")  # B initial r
    assert (a1/2)**2+(tmax-a0*(l-1/l)/4)**2 < F("1.69")**2
    assert F("0.84")+F("1.69")-a0 < F("2.2")  # B variation
    assert -F("1.6")+b < -h1 and h1 < F("1.55")
    assert F("1.55")+ell < 2-b and F("3.1")+b < pi0
    assert exp_bounds(b)[1] < F("1.022")
    assert 1/exp_bounds(b)[1] > F("0.979")
    print("Common elapsed-time readout [2,2.1] periods lies within x in (2,3.1)")


def reading():
    C = F(1)
    for j in range(1, 5):
        C /= 1 + (h1/(2*pi0*j))**2
    assert C > F("0.93")
    # Independent +/-1% gains and an optional additional +/-1% duration error.
    low, high = F("0.979"), F("1.022")
    t = F(3, 4)*a0*C
    lower = t*low*g0**2/4
    upper = F(3, 4)*a1*high*g1**2*F(5, 4)
    diff_E = t*low*(g0**2-g1**2/2)
    diff_B = t*F(5, 4)*(2*low*g0**2-high*g1**2)
    assert lower > delta and upper < 1-delta
    assert diff_E > 3*delta and diff_B > 3*delta
    print("Both dial centers strictly within",
          rounded(lower, 6, False), "and", rounded(upper, 6), "turns")
    print("Minimum E and B decision margins before dial noise >",
          rounded(diff_E, 6, False), rounded(diff_B, 6, False), "turns")
    # Integer construction of each initial dial state.
    c = [1]
    for _ in range(p):
        v = [0]*(len(c)+m-1)
        for i, x in enumerate(c):
            for j in range(m):
                v[i+j] += x
        c = v
    assert len(c) == 253 and len(c) <= d
    assert sum(c) == m**p and d*sum(x*x for x in c) >= m**(2*p)
    assert pi0*delta - (pi1*delta)**3/6 > 3*delta
    error = 2*d/(3*delta*m)**(2*p)
    assert error < F(1, 5000)**2
    print("Two-dial ideal error probability <=", rounded(error, 12))


def trigger():
    height = F(128, 35)
    peak = 2*pi1*g1*(d-1)*height
    assert peak < 6000 and pi1*height/ell < 30
    assert peak*F(9, 2) + pi1*height/ell < 27000
    assert 8*pi1/h0 < 63 and 8*pi1/ell < 63 and 4*pi1/b < 629
    # Derivative of exp(629 z + sum(27000*63^(l-1) z^l/l!)).
    e = [1]
    for j in range(1, 9):
        e.append(629*e[-1]+sum(comb(j-1, l-1)*27000*63**(l-1)*e[j-l]
                              for l in range(1, j+1)))
    tail = F(e[8], (K+1)**8)
    # Band forcing uses the multiplication norm over the entire interval.
    err = (2+F("4.7")*30+F("2.1")*6000)*tail
    assert err < F(1, 4000)
    print("Trigger uniform tail norm <=", rounded(tail, 12))
    print("Trigger final vector error <=", rounded(err, 12))
    return err


def supply():
    # Orthogonal source packet on a period-8 torus.
    assert 2*(2*pi1)**2 < 9**2
    assert 50*F("4.7") < 250
    D = 2*K+31
    err = F(250*9*D, N)
    assert err < F("0.00108")
    total_energy = pi1*N/4+50*D+6000
    assert total_energy < 10**12
    assert 50*D+6000 < 34*10**6
    assert (50*D+6000)/(pi0*(N+1)/8) < F(8, 100000)
    system = (2*K+1)*d**2*2**17
    total = system*N**2
    assert (system-1).bit_length() == 53 and (total-1).bit_length() == 133
    print("Source final vector error <=", rounded(err, 12))
    print("Instrument dimension", system, "including 17 blank memory bits")
    print("Instrument + source dimension", total)
    print("Positive total energy < 10^12 / clock period")
    print("Maximum net source energy change < 0.00008 of initial mean")
    return err


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run with assertions enabled")
    geometry()
    reading()
    t, s = trigger(), supply()
    # Project the vector onto the event of an incorrect or inaccurate record.
    ideal = F(1, 5000)
    assert (ideal + F(1, 4000))**2 < F(1, 4000000)
    assert (ideal + F(1, 4000) + F("0.00108"))**2 < F(1, 400000)
    print("Prescribed input failure probability <=", rounded((ideal+t)**2, 12))
    print("Finite autonomous model failure probability <=", rounded((ideal+t+s)**2, 12))
    print("PASS")

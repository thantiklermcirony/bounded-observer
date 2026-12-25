"""Finite ring check of autonomous wave/pair conversion. Python 3 standard library."""
from fractions import Fraction as Q
from math import sqrt, hypot, factorial, pi

T, STEP, ORDER = 32, 0.5, 24
Q0, MESH, LAM = 3/4, 1/64, 1/16
KS = [n*MESH for n in range(-64, 17)]
L = len(KS)*MESH
C2 = L/(2*pi)
SIGNS = ((1, 1), (1, -1), (-1, -1), (-1, 1))


def check(c):
    if not c:
        raise AssertionError("autonomous transfer check failed")


def spin_weights(k):
    # Pauli conjugation changes the signs of x and z on the occupied spinor.
    a, b = hypot(1, k+Q0), hypot(1, k)
    weights = [(1-(x+z*(k+Q0)*k)/(a*b))/2 for x, z in SIGNS]
    check(min(weights) >= -1e-14 and abs(sum(weights)-2) < 1e-14)
    return [max(0, w) for w in weights]


def evolve(ds, vs):
    # Matrix-free evolution by exp(-i H STEP), with the common energy removed.
    # H = [[0, vs^T], [vs, diag(ds)]]. Phases in vs can be removed separately.
    check(len(ds) == len(vs) and sum(v*v for v in vs) <= LAM*LAM*C2+1e-15)
    check(max(map(abs, ds))+LAM*sqrt(C2) < 4.5)
    a, b = 1.0, [0j]*len(ds)
    for _ in range(round(T/STEP)):
        aterm, bterm = a, b
        for order in range(1, ORDER+1):
            z = -1j*STEP/order
            na = z*sum(v*x for v, x in zip(vs, bterm))
            bterm = [z*(d*x+v*aterm) for d, x, v in zip(ds, bterm, vs)]
            aterm = na
            a += na
            b = [x+y for x, y in zip(b, bterm)]
    p = sum(abs(x)**2 for x in b)
    check(abs(abs(a)**2+p-1) < 1e-11)
    return p


def family(offset, change):
    totals = []
    for spin in range(4):
        ds, vs = [], []
        for k in KS:
            w = spin_weights(k)[spin]/4
            gap = hypot(1, k+Q0)+hypot(1, k)-Q0
            for sign in (-1, 1):
                ds.append(gap + (sign*2*offset if change else 0))
                vs.append(LAM*sqrt(w*MESH/(2*pi)))
        totals.append(evolve(ds, vs))
    # Two choices of the first Pauli matrix have the same probabilities.
    return 2*sum(totals)


def main():
    # Exact continuum slope at k=0, -3/4. The spin overlap is 1/10 at both.
    q, s, b = Q(3, 4), Q(5, 4), Q(3, 4)
    check(1+q*q == s*s and 1+s-2*b == q)
    overlap = (1-1/s)/2
    summed, single = 2/(q/s), 2*(overlap/4)/(q/s)
    check((summed, single) == (Q(10, 3), Q(1, 12)))
    print(f"Continuum weak-transfer coefficients. All vertices {summed}, one {single}.")

    gap = hypot(2, Q0)-Q0
    upper = 4*LAM**2*(4*C2)/gap**2
    lower = (19/24)**2*LAM**2*T/(2*pi)
    check(MESH <= 1/(2*T) and abs(T/STEP-round(T/STEP)) < 1e-12)
    check(LAM*sqrt(C2)*T <= 1 and lower > upper)
    check(T/STEP*(4.5*STEP)**(ORDER+1)/factorial(ORDER+1) < 1e-13)
    print(f"Ring with {len(KS)} occupied momentum labels at spacing 1/64.")
    print(f"Bounds for sum of 16 probabilities. One root >= {lower:.8f}, gap <= {upper:.8f}.")
    same0 = family(0, False)
    swap0 = family(0, True)
    same1 = family(0.75, False)
    swap1 = family(0.75, True)
    check(abs(same0-same1) < 1e-12 and abs(same0-swap0) < 1e-12)
    check(same0+swap0 <= upper and same1+swap1 >= 2*lower)
    print(f"Shift 0. Neutral {same0:.8f}, changing {swap0:.8f}, sum {same0+swap0:.8f}.")
    print(f"Shift 3/4. Neutral {same1:.8f}, changing {swap1:.8f}, sum {same1+swap1:.8f}.")

    # Discrete embedded-state analogue. Two detunings of opposite signs.
    d0 = 2*hypot(1, Q0/2)-2*0.75-Q0
    d1 = hypot(1, 1+Q0)+hypot(1, 1)-2*0.75-Q0
    w0, w1 = sqrt(d1/(d1-d0)), sqrt(-d0/(d1-d0))
    check(d0 < 0 < d1 and abs(d0*w0*w0+d1*w1*w1) < 1e-14)
    check(abs(w0*w0+w1*w1-1) < 1e-14)
    # Include the two exact zero detunings as well. The source vertex vanishes there.
    p = evolve([d0, d1, 0, 0], [LAM*d0*w0, LAM*d1*w1, 0, 0])
    bound = 4*LAM**2/(1+LAM**2)**2
    check(0 < p <= bound)
    print(f"Balanced coupling. At T=32 transfer {p:.8f}, all-time bound {bound:.8f}.")


if __name__ == "__main__":
    main()

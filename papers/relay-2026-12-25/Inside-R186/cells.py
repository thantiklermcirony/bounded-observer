"""R186 Cells. Exact rational certificates. Python 3 standard library."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, prod

LAM = 165325
NTERMS = 46
DENSITY = [F(16561, 2088), F(159049, 14964)+6, F(1531441, 363636)]
GAP = [F(1), F(-3), F(2)]


def interval(z):
    return z, z


def plus(x, y):
    return x[0]+y[0], x[1]+y[1]


def times(x, scalar):
    a, b = x
    return (scalar*a, scalar*b) if scalar >= 0 else (scalar*b, scalar*a)


def minus(x, y):
    return plus(x, times(y, -1))


def display(x, places=8):
    n = 10**places
    def fmt(num):
        return ("-" if num < 0 else "") + str(abs(num)//n) + "." + str(abs(num)%n).zfill(places)
    return "[" + fmt(x[0]*n//1) + ", " + fmt(-(-x[1]*n//1)) + "]"


def atan(q):
    a = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(20))
    return a, a+F(1, 41*q**41)


PI = minus(times(atan(5), 16), times(atan(239), 4))
assert F("3.14159") < PI[0] <= PI[1] < F(22, 7)
z = F(1, 3)
log_lo = 2*sum(z**(2*j+1)/(2*j+1) for j in range(34))
LOG = log_lo, log_lo + 2*z**69/(69*(1-z*z))


def multiply(p, q):
    terms = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            terms[i+j] += a*b
    return terms


def moment(t, order):
    # order = 0 for T, 1 for T', 2 for -T''. The variable is 1/a.
    assert 0 <= t <= 2 and order in (0, 1, 2)
    A, B, C = [a+t*b for a, b in zip(DENSITY, GAP)]
    assert min(A, B, C) > 0 and F(50, 3) < A+B/2+C/4 < A+B+C < F(100, 3)
    y = [A/25-1, B/25, C/25]
    p = [[F(1)], GAP, multiply(GAP, GAP)][order]
    coeff = F(1)
    alpha = F(1, 2)-order
    exact, ln_coeff = F(0), F(0)
    for j in range(NTERMS):
        assert abs(coeff) <= j+1
        exact += coeff * (p[0] + sum(p[r]*(1-F(1, 2**(r-1)))/(r-1)
                                     for r in range(2, len(p))))
        if len(p) > 1:
            ln_coeff += coeff*p[1]
        p = multiply(p, y)
        coeff *= (alpha-j)/(j+1)
    ans = plus(interval(exact), times(LOG, ln_coeff))
    tail = z**NTERMS * ((NTERMS+1)/(1-z)+z/(1-z)**2)
    return times(plus(ans, (-tail, tail)), LAM*[F(5), F(1, 10), F(1, 500)][order])


@lru_cache(None)
def energy_phase(t):
    return moment(t, 0)


def phases(n):
    a, b, c = (energy_phase(F(l, n)) for l in range(3))
    L = plus(times(minus(b, a), n), times(PI, 448))
    delta = times(minus(minus(times(b, 2), a), c), n)
    return L, delta


def cosine(x):
    # Cosine is decreasing on [0,pi]. Enclose by alternating sums.
    lo, hi = x
    assert 0 < lo <= hi < PI[0]
    def series(t, size):
        return sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(size))
    return series(hi, 12), series(lo, 11)


def agreement(L, delta):
    near = minus(L, delta)
    assert near[1] < 0 or near[0] > 0
    if near[1] < 0:
        near = times(near, -1)
    return plus(interval(F(1, 2)), times(minus(cosine(L), cosine(near)), F(1, 4)))


def free_test():
    L1, D1 = phases(1)
    L2, D2 = phases(2)
    L3, D3 = phases(3)
    Linf = plus(moment(0, 1), times(PI, 448))
    gamma = moment(0, 2)
    assert F("3.14158") < D1[0] <= D1[1] < PI[0]
    assert agreement(L1, D1)[0] > F("0.9802")
    assert F("1.064") < L2[0] <= L2[1] < Linf[0] <= Linf[1] < F("1.846")
    assert 0 < D2[0] <= D2[1] < PI[0]/2 and L2[0]-D2[1]/2 > 0
    assert F("3.11912") < gamma[0] <= gamma[1] < F("3.11913")
    assert D3[1] < F("1.0422")
    print("N     L_N+448pi                   N*Delta_N                   ideal win probability")
    for n in (1, 2, 3, 4, 10, 100):
        L, delta = phases(n)
        prob = agreement(L, delta)
        assert n*delta[0] > gamma[1]
        assert n == 1 or (prob[1] < F(1, 2) and delta[1] < D1[0]/n)
        print(f"{n:3d}   {display(L)}    {display(times(delta,n))}    {display(prob)}")
    print("L_infty+448pi", display(Linf))
    print("Gamma", display(gamma))
    assert F("1.0035")**2*gamma[1] < PI[0] and F("1.0037")**2*gamma[0] > PI[1]
    # For phases at most Delta_2, any pair of complementary Pauli axes.
    x = D2[1]/2
    assert 0 < x < 1 and (3+x-x**3/6+x**5/120)/4 < F("0.927")
    # Keep the Z axes and change only the two equatorial phase settings.
    x = D3[1]/2
    assert 0 < x < 1 and (1+x-x**3/6+x**5/120)/2 < F("0.749")


def fixed_controls():
    # Common baseline and derivative bounds used in the transfer estimate.
    A, B, C = DENSITY
    a = F(3, 4)
    assert A+B*F(4, 9)+C*F(4, 9)**2 > 16
    assert 0 < B-6 < B < 17 and 0 < C < F(9, 2) and C+4 < 9
    assert 17/a**2+9/a**3 < 60 and 17+18 < 60
    assert 34/a**3+27/a**4 < 200 and 34+54 < 200
    w, p = F(1, 10), PI[1]
    assert 2*p/(LAM*w) < F(1, 2500)
    assert 2*p**2/(LAM*w**2) < F(1, 50) and 4*p**3/(LAM*w**3) < 1
    assert F(60, 8)+F(1, 50) < 8 and F(200, 8)+F(60**2, 256)+1 < 41
    assert F(1, 4)/a**2+F(57, 8)+F(3, 4)*4 < 11
    pulse = 4*p/20000
    assert pulse < F("0.00063")
    def transfer(n):
        b = F(1, 4*n*LAM)
        def eps(length):
            D = 11*b*length
            assert D < 1
            return (b+(D+b)*(1+b)/(1-D))/2
        return prod(1+2*eps(s) for s in (F(1, 8),)*4+(F(1),))-1
    assert F("0.9802") - 4*transfer(1) > F("0.98")
    delta = transfer(2)
    assert 0 < delta < F("0.000021")
    assert 2*(delta+delta**2) < 4*delta
    assert pulse+4*delta < F("0.00071")
    print("Unchanged pulse norm error cap", display(interval(pulse), 10))
    print("Five-interval transfer error cap for N>=2", display(interval(delta), 10))
    print("Win ceiling incl. pulses and either second-order rule",
          display(interval(F(1, 2)+pulse+4*delta), 10))


def response(volumes, groups):
    n = len(volumes)
    assert sorted(i for group in groups for i in group) == list(range(n))
    P = [[F(0)]*n for _ in range(n)]
    for group in groups:
        for i in group:
            for j in group:
                P[i][j] = F(volumes[j], sum(volumes[k] for k in group))
    return P


def square(P):
    return [[sum(x*y for x,y in zip(row, col)) for col in zip(*P)] for row in P]


def partition_test():
    v = [2, 3, 4, 1]
    groups = [(0, 1), (2, 3)]
    P = response(v, groups)
    assert all(sum(row) == 1 for row in P) and square(P) == P
    assert all(v[i]*P[i][j] == v[j]*P[j][i] for i in range(4) for j in range(4))
    assert [tuple(j for j, x in enumerate(row) if x) for row in P] == [groups[i//2] for i in range(4)]
    I = response(v, [(i,) for i in range(4)])
    W = [[(x+y)/2 for x,y in zip(ri,rp)] for ri,rp in zip(I,P)]
    assert square(W) != W
    print("Unequal-volume partition test passed. Soft mixture fails idempotence.")


if __name__ == "__main__":
    free_test()
    fixed_controls()
    partition_test()
    print("All rational bounds passed.")

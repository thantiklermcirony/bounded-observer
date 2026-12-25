"""R179 finite estimates. Exact rational majorants on Fock columns.
Python 3.10+, standard library. No number cutoff in the theorem.
"""
from fractions import Fraction as F
from math import factorial, prod, isqrt


def check(ok):
    if not ok:
        raise AssertionError("resonance check failed")


def add(*xs):
    out = {}
    for x in xs:
        for n, w in x.items():
            out[n] = out.get(n, 0) + w
    return out


def scale(x, c):
    return {n: w*c for n, w in x.items()}


def p(x, j=0):
    # Majorant for relative momentum. Hidden scales squared enter hidden().
    # Basis n is i^n (a-dagger)^n |0>, no factorial normalization.
    out = {}
    for n, w in x.items():
        for change, weight in [(1, 1), (-1, n[j])]:
            if weight:
                k = n[:j] + (n[j]+change,) + n[j+1:]
                out[k] = out.get(k, 0) + w*weight
    return scale(out, F(1001, 1000)) if j == 0 else out


def hidden(x):
    return scale(add(*(p(p(x, j), j) for j in range(1, len(next(iter(x)))))), F(9, 16))


def V(x):
    c = F(1, 12) if len(next(iter(x))) == 2 else F(1, 24)
    return scale(p(hidden(x)), c)


def R(x):
    Z = hidden(x)
    return add(scale(p(p(Z)), F(1, 32)), scale(Z, F(3, 32)), scale(hidden(Z), F(9, 512)))


def squared(x):
    return sum(w*w*prod(factorial(j) for j in n) for n, w in x.items())


def ceil_sqrt(q, scale=100):
    a = q*scale**2
    n = isqrt(a.numerator//a.denominator)
    k = n if n*n == a else n+1
    check((k-1)**2 < a <= k*k)
    return F(k, scale)


def columns(active):
    # A has one active label. B has four. Uncoupled spectators factor.
    a = (1,) + (0,)*active
    cluster = (a, (0, 2)) if active == 1 else (a,)
    bounds = [F(0)]*4
    for src in cluster:
        # The normalized source has coefficient <= 1 in this basis.
        y = {src: F(1)}
        s = {}
        for n, w in V(y).items():
            if n in cluster:
                continue
            if active == 1:
                d = abs(2*n[0]+n[1]-2)
                gap = d-F(abs(n[0]-src[0]), 10**6)
                check(gap >= F(1999, 1000))
            else:
                # sqrt(18/17) > 1.027. For n_rel>=2, the gap is larger.
                check(n[0] in (0, 2) and sum(n[1:]) in (0, 2))
                if n[0] == 0 and sum(n[1:]) == 2:
                    gap = F(1, 20)
                else:
                    gap = F(1999, 1000)
            s[n] = w/gap
        for j, col in enumerate((s, V(s), R(y), R(s))):
            bounds[j] += squared(col)
    return tuple(ceil_sqrt(t) for t in bounds)


def dynamics():
    # Worst-case kinematics. Lambda=1/10000, normalized rates hbar=p0=1.
    lam = F(1, 10000)
    check(F(18, 17) > F(1027, 1000)**2)
    check(F(1027, 1000)*2-F(2000001, 1000000) > F(1, 20))
    check(F(2000001, 2000000) < F(1001, 1000)**2)
    for d in (1, 4):
        b = F(1, 8) if d == 1 else F(1, 16)
        m = 1+b
        bound = F(1, 12) if d == 1 else F(1, 24)
        check(b*b/(2*m**4) < bound**2)
        check(F(9, 8)*m/4 <= F(9, 16)**2)
        check(d*b*b == F(1, 64))
        check(b <= F(3, 8)**2)
        if d == 1:
            check(b/(2*m) == F(1, 18))
        S, VS, RE, RS = columns(d)
        # Exact rational ceiling on the norm error for t<=18*pi/lambda.
        err = lam*(2*S+18*F(22, 7)*(VS+S/17+RE+lam*RS))
        check(err < F(8, 1000))
        print("Active modes", d, "| S, VS, R-cluster, RS:", S, VS, RE, RS)
        print("Uniform evolution norm error cap:", err, "approx.", format(float(err), ".9f"))


def preparation():
    # Product vacuum endpoint comparison. Squared overlap >=1-1/2048.
    w = 1-F(1, 2048)
    check(w > (1-F(23, 1000)**2/2)**2)
    # Sum b<=1/4, k^2=9/8. Rest bound in units M^{-1}.
    check(F(9, 8) < F(11, 10)**2)
    check(F(11, 10)*(F(1, 4)/4+F(1, 8)/2) < 1)
    check(F(9, 8)/4*(1+2*F(1, 4))/8 < 1)
    check(10 < F(7, 2)**2 and 2*25 < 100)
    print("Endpoint norm cost <0.023. Low-energy preparation allowance <0.001.")


def readout():
    d = F(32, 1000)
    # Two center boundaries. Average discrepancy <= 4 sigma/t_star.
    sigma = F(2)+9*F(22, 7)/10000
    center = 4*sigma/(9*3*10000)
    check(center < F(1, 20000))
    w = F(1, 8)
    q = F(1, 20000)
    check((F(353, 1000))**2 < w-q)
    acceptance = (F(353, 1000)-d)**2
    check(acceptance > F(1, 10))
    # r = actual/reference Rabi frequency, detuning error <=1e-6.
    check(F(999, 1000)**2 < 1-F(1, 2000000))
    check(1+F(1, 2000000)+F(9, 100)**2 < F(1005, 1000)**2)
    check(F(9, 100)**2/(1-F(1, 2000000)) < F(82, 10000))
    for detuned in (False, True):
        angle = F(1, 200) if detuned else F(0)
        offset = F(82, 10000) if detuned else F(0)
        miss = w*offset + F(11, 7)**2*(angle**2*w+(1+angle)**2*w**3/3)
        conditional = (ceil_sqrt(miss+q, 100000)+d)**2/acceptance
        check(conditional < (F(8, 100) if detuned else F(6, 100)))
        print("Conditional A hit lower bound", 1-conditional, "approx.", format(float(1-conditional), ".7f"),
              "detuning allowance", "1e-6" if detuned else "0")
    check(d*d/acceptance < F(11, 1000))
    print("Acceptance lower bound", float(acceptance),
          "| conditional B hit upper bound", d*d/acceptance, "approx.", format(float(d*d/acceptance), ".7f"))
    check(3*F(8, 100)**2 < F(2, 100))
    check(3*F(11, 1000)**2 < F(4, 10000))


if __name__ == "__main__":
    dynamics()
    preparation()
    readout()
    print("PASS. Rational finite estimates. Decimal displays rounded. No observations used.")

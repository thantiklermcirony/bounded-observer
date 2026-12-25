"""Matched spectra comparison. Standard library, rational Fock estimates."""
from fractions import Fraction as F
from resonance import p, add, scale, squared, ceil_sqrt, check

x = (F(1, 2), F(1), F(2))
A = (F(1, 16), F(1, 8), F(1, 32))
B = (F(1, 8), F(1, 32), F(1, 16))
unit = 100000
a = (1, 0, 0, 0)
c = (0, 0, 2, 0)


def upper(z):
    return ceil_sqrt(z, unit)


def mixed(x, weights):
    return add(*(scale(p(p(x, i), i), w) for i, w in enumerate(weights, start=1)))


def bounds(b):
    k2 = tuple(F(9, 8)*u*u for u in x)
    omega2 = tuple(v/(1+t) for v, t in zip(k2, b))
    h2 = tuple(v*(1+t)/4 for v, t in zip(k2, b))
    ev = (F(2),) + tuple(upper(v) for v in omega2)
    vs = tuple(upper(v*t*t/(8*(1+t)**3)) for v, t in zip(k2, b))
    bs = tuple(t*upper(h) for t, h in zip(b, h2))
    ds = tuple(upper(t*h) for t, h in zip(b, h2))

    def V(y):
        return p(mixed(y, vs))

    def R(y):
        z = mixed(y, ds)
        return add(scale(p(p(mixed(y, bs))), F(1, 4)), scale(z, F(1, 4)),
                   scale(mixed(z, ds), F(1, 8)))

    def gap(n, src):
        changes = tuple(i-j for i, j in zip(n, src))
        val = sum(e*i for e, i in zip(ev, changes))
        return abs(val)-F(sum(map(abs, changes)), unit)

    cluster = (a, c) if b == A else (a,)
    totals = [F(0)]*4
    gaps = []
    for src in cluster:
        y = {src: F(1)}
        s = {}
        for n, v in V(y).items():
            if n in cluster:
                continue
            g = gap(n, src)
            check(g > 0)
            gaps.append(g)
            s[n] = v/g
        for j, z in enumerate((s, V(s), R(y), R(s))):
            totals[j] += squared(z)
    return min(gaps), tuple(ceil_sqrt(t, 1000) for t in totals)


def compare():
    check(sorted(A) == sorted(B))
    prod_a = sorted(v*w for v, w in zip(A, x))
    prod_b = sorted(v*w for v, w in zip(B, x))
    check(prod_a == prod_b == sorted(A))
    check(sum(t*t for t in A) == F(21, 1024))
    check(A != B)
    print("Common unordered k/k0, b and bk/k0 lists verified. tr(B^2)=21/1024.")
    check(F(9, 8)*x[1]**2/(1+A[1]) == 1)
    check(F(9, 8)*x[0]**2/(1+B[0]) == F(1, 4))
    check(A[1]/(2*(1+A[1])) == F(1, 18))
    # Product of individual squared vacuum overlaps, squared again.
    w2 = F(1)
    for b in A:
        r = upper(1+b)
        w2 *= 4*r/(1+r)**2
    prep = F(241, 10000)
    check(w2 > (1-prep**2/2)**4)
    print("Common rest-to-moving vacuum norm cost below 0.0241.")
    lam = F(1, 10000)
    check(1+F(1, 2000000) < F(1001, 1000)**2)
    check(F(1001, 1000)/18 < F(1, 17))
    for b in (A, B):
        gap, (s, v, r, z) = bounds(b)
        check(gap > (F(97, 100) if b == A else F(88, 1000)))
        err = lam*(2*s+18*F(22, 7)*(v+s/17+r+lam*z))
        d = F(33 if b == A else 27, 1000)
        check(prep+err < d)
        print("A" if b == A else "B", "| gap lower bound", gap,
              "| S, VS, R-columns, RS:", s, v, r, z)
        print("Dynamical error cap", err, "approx.", format(float(err), ".9f"))
        center_error = F(1, 20000)
        check(4*(2+9*F(22, 7)*lam)*lam/27 < center_error)
        w = F(1, 8)
        check(F(353, 1000)**2 < w-center_error)
        accept = (F(353, 1000)-d)**2
        check(accept > F(1, 10))
        print("Acceptance lower bound", accept)
        if b == A:
            for near in (False, True):
                rad = F(1, 200) if near else F(0)
                off = F(82, 10000) if near else F(0)
                check(1+F(1, 2000000)+F(9, 100)**2 < F(201, 200)**2)
                check(1-F(1, 2000000) > F(199, 200)**2)
                check(F(9, 100)**2/(1-F(1, 2000000)) < F(82, 10000))
                miss = w*off+F(11, 7)**2*(w*rad**2+(1+rad)**2*w**3/3)
                hit = 1-(upper(miss+center_error)+d)**2/accept
                check(hit > (F(929, 1000) if near else F(946, 1000)))
                print("A hit lower bound", hit, "approx.", format(float(hit), ".8f"),
                      "detuning", "1e-6" if near else "0")
        else:
            hit = d*d/accept
            check(hit < F(7, 1000))
            print("B hit upper bound", hit, "approx.", format(float(hit), ".8f"))


if __name__ == "__main__":
    compare()
    print("PASS. Rational upper and lower bounds. Decimal approximations only.")

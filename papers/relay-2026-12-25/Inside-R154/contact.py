"""R154 exact energy accounts and a floating-point threshold scattering check."""
from fractions import Fraction as Q
from itertools import product
from math import atanh, pi, sqrt


def check(value):
    if not value:
        raise AssertionError("contact check failed")


def point(u, a):
    # Exact parametrization P=(u-1/u)/2, s=(u+1/u)/2.
    P, s = (u-1/u)/2, (u+1/u)/2
    energy = s + a/s
    v = P/s * (1-a/s**2)
    hess = (1-a+(1+2*a)*P**2)/s**5
    beta = P/energy
    check(s*s == 1+P*P and abs(v) < 1 and hess > 0 and abs(beta) < 1)
    check(P-energy*v == P*a*a/s**4)
    return P, energy, v, beta


def available(i, j):
    P, F, _, beta = i
    P2, F2, _, _ = j
    return beta*(P2-P)-(F2-F)


def exact():
    a = Q(25, 32)
    i, j = point(Q(2), a), point(Q(5, 2), a)
    P, F, v, beta = i
    P2, F2, _, _ = j
    h, eps = P2-P, (P2-P)/F
    p, q = (F+P)/2, (F-P)/2
    W = available(i, j)
    check(P == Q(3, 4) and v == Q(3, 10) and beta == Q(2, 5))
    check(eps == Q(4, 25) and W == Q(9, 1450) and F2-F == Q(33, 290))
    check(P+eps*p == P2-eps*q and F+eps*p == F2+eps*q+W)
    for z in (P/2, h/2, eps*p, eps*q):
        check((200*z).denominator == 1)
    check(p+eps*p-(F2+P2)/2 == W/2)
    check(q-eps*q-(F2-P2)/2 == W/2)
    print(f"Exact P={P} F={F} velocity={v} beat={beta} epsilon={eps}")
    print(f"Right input {eps*p}, left output {eps*q}, momentum gain {h}")
    print(f"Ray energy lost {eps*(p-q)}, pair gain {F2-F}, storage gain {W}")
    print(f"New threshold return budget {available(j,i)}, cycle {W+available(j,i)}")

    count = 0
    for coef in (Q(0), Q(1, 2), a):
        pts = [point(Q(n, 5), coef) for n in range(2, 13)]
        for cycle in product(pts, repeat=3):
            w = sum(available(cycle[k-1], cycle[k]) for k in range(3))
            check(w <= 0 and (w == 0) == (len(set(cycle)) == 1))
            count += 1
    print(f"Exact closed three-step accounts checked {count}")


def channel(a, eps, sign, t):
    P, s = 0.75, 1.25
    F = s+a/s
    h = sign*eps*F
    s2 = sqrt(1+(P+h)**2)
    # Rationalize the energy difference to avoid subtracting nearly equal energies.
    cost_per_eps = sign*F*(2*P+h)/(s+s2)*(1-a/(s*s2))
    W_per_eps = sign*P-cost_per_eps
    x, y = t*eps, (t+W_per_eps)*eps
    if y <= 0:
        return W_per_eps, 0.0
    check(0 < x < 1 and y < 1)
    r, s = sqrt(x), sqrt(y)
    re = 2*atanh(r)/r + 2*atanh(s)/s
    prob = 4*pi**2*r*s/((1-re)**2*(r*s)**2+pi**2*(r+s)**2)
    check(0 <= prob <= 1+1e-14)
    return W_per_eps, prob


def onset():
    print("Floating-point mode conversion. Incident excess epsilon/16.")
    print("a        epsilon      W+/eps       W-/eps        T+           T-")
    for a in (25/32, 0.0):
        for e in (1e-2, 1e-4, 1e-6, 1e-8):
            wp, tp = channel(a, e, +1, 1/16)
            wm, tm = channel(a, e, -1, 1/16)
            print(f"{a:<8g} {e:7g} {wp:13.9f} {wm:13.9f} {tp:12.9f} {tm:12.9f}")
        target = (8/9, 0.0) if a else (1.0, 1.0)
        check(max(abs(tp-target[0]), abs(tm-target[1])) < 1e-7)
    at_fixed_eps = [channel(25/32, 1e-2, 1, t)[1] for t in (1e-2, 1e-4, 1e-6, 1e-8)]
    check(all(x > y > 0 for x, y in zip(at_fixed_eps, at_fixed_eps[1:])))
    print("Fixed epsilon=0.01, favorable orientation, t from 1e-2 down to 1e-8")
    print(" ".join(f"{x:.9f}" for x in at_fixed_eps))


if __name__ == "__main__":
    exact()
    onset()

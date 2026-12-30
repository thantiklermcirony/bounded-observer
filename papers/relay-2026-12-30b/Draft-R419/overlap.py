"""R419 Overlap.md. Standard Python 3.11, synthetic checks only."""
from fractions import Fraction as Q
from math import exp, sqrt
from random import Random


def sum_of_roots_at_least(x, y, z2):
    """Is sqrt(x)+sqrt(y) >= sqrt(z2)? Exact with rational inputs."""
    assert min(x, y, z2) >= 0
    d = z2-x-y
    return d <= 0 or d**2 <= 4*x*y


def pair(a, b, g):
    return sum_of_roots_at_least(a*b, (1-a)*(1-b), g*g)


def shared(k, p, q, v, u):
    """k exchangeable leaves and a centre. Tests arbitrary energy ranks."""
    L = 1+(k-1)*v
    assert v <= 1 and L >= k*u*u
    low, high = max(0, L-k*(1-p)), min(k*p, L)
    assert low <= high
    a = min(high, max(low, L*q))
    return sum_of_roots_at_least(a*q, (L-a)*(1-q), k*u*u)


def example():
    p, q, u = Q(1, 20), Q(4, 5), Q(3, 5)
    assert 1-2*u*u == Q(7, 25)
    assert pair(p, p, 0) and pair(p, q, u)
    assert not shared(2, p, q, 0, u)
    assert shared(2, p, q, 0, Q(1, 2))
    violation = 24*u+15*q-22-40*p
    assert violation == Q(12, 5)
    print("Three probes. All three pairs pass. No joint completion at 3/5.")
    print("Joint boundary 1/2 attained. Linear inequality violation 12/5.")

    t = Q(8, 1000)
    # Worst leaf-centre pair has the greatest separation of probabilities.
    assert pair(p-t, q+t, u+t)
    assert pair(p-t, p+t, t)
    assert 1-2*(u+t)**2-t**2-2*t*(u+t)**2 > 0
    print("All pair tests and Gram positivity persist at radius 0.008.")

    def feasible(r):
        return shared(2, p+r, q-r, r, u-r)

    a, b = Q(0), Q(1, 25)
    assert not feasible(a) and feasible(b)
    for _ in range(60):
        mid = (a+b)/2
        if feasible(mid):
            b = mid
        else:
            a = mid
    lo, hi = Q(31907994709, 10**12), Q(31907994710, 10**12)
    assert lo < a < b < hi and not feasible(lo) and feasible(hi)
    print(f"Rational brackets for the exact joint radius ({float(lo):.12f}, "
          f"{float(hi):.12f}).")


def hierarchy():
    # Choose a rational u just above the exact failure boundary and check
    # every subset size by symmetry. A subset of leaves alone always works.
    cases = 0
    for m in range(2, 65):
        p, q = Q(1, 10*m), Q(4, 5)
        u = Q(int(10**9/sqrt(2*m))+1, 10**9)
        assert m*u**2 < 1
        assert not shared(m, p, q, 0, u)
        for k in range(1, m):
            assert shared(k, p, q, 0, u)
            cases += 1
    print(f"3 to 65 probes. {cases} proper positive leaf counts passed, "
          "63 full sets failed.")


def inner(x, y):
    return sum(a.conjugate()*b for a, b in zip(x, y))


def positive_controls():
    # Independent realizations, including many complex phases and nontrivial
    # degeneracies. The first three coordinates form the selected energy group.
    rng = Random(419)
    for _ in range(500):
        states = []
        for _ in range(3):
            x = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(7)]
            norm = sqrt(inner(x, x).real)
            states.append([v/norm for v in x])
        a, b, c = states
        p1, p2, q = [inner(x[:3], x[:3]).real for x in states]
        u1, u2, v = abs(inner(a, c)), abs(inner(b, c)), abs(inner(a, b))
        assert 12*(u1+u2)+15*q <= 22+4*v+20*(p1+p2)+1.e-12
    print("500 feasible complex triples satisfied the linear witness.")


def design():
    # At the boundary of the enlarged acceptance region the certificate
    # already fails. The square-root comparison uses only rational arithmetic.
    q, v, p = Q(78, 100), Q(1, 10), Q(7, 100)
    rhs = 22+4*v+40*p-15*q
    assert rhs > 0 and 24**2*Q(34, 100) > rhs**2
    n = 35000
    tail = exp(-2*n*.01**2)
    assert .99**n <= tail
    assert tail < .000912 and 1-5*tail > .99544
    print(f"Prospective binary test, {6*n} trials. False flag < 0.000912, "
          "target detection > 0.99544.")
    print("No experimental data.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    example()
    hierarchy()
    positive_controls()
    design()

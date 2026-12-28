"""R353. Exact integer enclosures for adaptive herald and hit budgets.
Python 3.9+ standard library. No floating point is used in the assertions.
"""
from math import isqrt
from fractions import Fraction as F

DIGITS = 30
S = 10**DIGITS
TARGET = S // 100
NEED = 23
Q = F(4, 5)


def step(A, B, E):
    """Integer floor of S*T(A/S,B/S,E/S), with q=4/5."""
    if A >= B:
        return A
    if E >= S//5:
        return B
    d = 5*A - 4*B
    if d > 0 and d*d*(S-E) > 4*B*B*E:
        return A + (5*E*A*(B-A))//(S*d)
    # s = 1. Moving the floor of the radical inside the numerator is exact.
    return (B*(4*S-3*E) + isqrt(16*B*B*E*(S-E))) // (5*S)


def enclose(attempts, E, n=NEED):
    """Enclose the optimum on a grid. The Bellman map is monotone and
    nonexpansive in both continuation values in the sup norm.
    """
    assert 0 <= E <= S
    lower = [S]+[0]*n
    for a in range(1, attempts+1):
        lower = [S]+[step(lower[k], lower[k-1], E) if k <= a else 0
                    for k in range(1, n+1)]
    return lower[n], min(S, lower[n]+attempts)


def fixed(x, places=DIGITS):
    den = 10**places
    return f"{x//den}.{x%den:0{places}d}"


def bracket(attempts, places=15):
    unit = S//10**places
    lo, hi = 0, 10**places//5
    while hi-lo > 1:
        j = (lo+hi)//2
        left, right = enclose(attempts, j*unit)
        if right < TARGET:
            lo = j
        else:
            assert left > TARGET
            hi = j
    assert enclose(attempts, lo*unit)[1] < TARGET
    assert enclose(attempts, hi*unit)[0] > TARGET
    print("critical epsilon strictly between", fixed(lo, places), "and", fixed(hi, places))


def replay():
    print("R353 | q = 4/5 | all 23 heralded trials must hit | unconditional pass")
    for a in (23, 46):
        print("launch deadline", a)
        lo, hi = enclose(a, 0)
        assert F(lo, S) <= Q**NEED <= F(hi, S)
        assert enclose(a, S//5) == (S, S)
        for e in (0, S//10**6, S//10**4, 3*S//10**4):
            lo, hi = enclose(a, e)
            print(f"  epsilon = {fixed(e//10**24, 6)}   [{fixed(lo)}, {fixed(hi)}]")
            if e == S//10**6:
                assert hi < TARGET
            if a == 23:
                # Independent cross-check via the closed form f(epsilon)^23.
                root = isqrt(e*(S-e))
                base_lo = F(4*S-3*e+4*root, 5*S)
                base_hi = F(4*S-3*e+4*(root+1), 5*S)
                assert F(lo, S) <= base_hi**NEED
                assert base_lo**NEED <= F(hi, S)
        bracket(a)
    assert enclose(22, 0)[0] == 0
    assert enclose(23, 3*S//10**4)[1] < TARGET < enclose(46, 3*S//10**4)[0]
    print("Exact interval comparisons passed.")


if __name__ == "__main__":
    replay()

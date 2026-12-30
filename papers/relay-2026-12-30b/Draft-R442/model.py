"""R442. Binary dephasing, costs 1 and 2. Python 3.11.9, standard library.
Finite dimension brackets use integer counts. Only the displayed rates and
the independent checks of the power-sum expression need floating point.
"""
from fractions import Fraction as Q
from math import comb, exp2, isclose, log2, sqrt


GAMMA = log2((1 + sqrt(5))/2)
ZSTAR = exp2(-2*GAMMA)
BSTAR = 1 + ZSTAR


def entropy(z):
    if z == 0 or z == 1:
        return 0.
    return -z*log2(z) - (1-z)*log2(1-z)


def optimum(b):
    z = max(ZSTAR, min(b-1, .5))
    x = min(1., b/(1+z))
    return x, z, x*entropy(z)


def log_partition(u):
    return log2(exp2(-1/u) + exp2(-2/u))


def check_power():
    # Evaluate the original F_N on the analytic optimizer and a separate grid.
    print("Scaled finite power sum at t=u/N, horizons 1, 5, 64, 900")
    print("     u           z        N F_N(u/N)     max absolute discrepancy")
    for u in (.5, 1/GAMMA, 2.5):
        expected = u*log_partition(u)
        z = exp2(-2/u-log_partition(u))
        errors = []
        for n in (1, 5, 64, 900):
            t = u/n
            a = 1/(1+t)
            p, q = exp2(-1/n), exp2(-2/n)

            def value(y):
                return n*(1+t)*log2((p*(1-y))**a + (q*y)**a)

            test = value(z)
            errors.append(abs(test-expected))
            assert max(value(j/1024) for j in range(1025)) <= test + 1e-11
        assert max(errors) < 1e-11
        shown = 0. if abs(expected) < 1e-11 else expected
        print(f"{u:9.6f}   {z:.8f}   {shown:12.8f}       <1e-11")


def fib(k):
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a+b
    return a


def bracket(n, budget):
    # Lower bound at j includes a superposition over affordable words.
    # With B = b/d, replace 1-2^(-v) by min(v,1)/2 when v >= 0.
    b, d = budget.numerator, budget.denominator
    cap = n*b//d
    denom = 2*n*d
    best = 0
    depth = 0
    kept = []
    for j in range(n+1):
        count = lower = 0
        multiplicity = 1
        for k in range(min(j, cap-j)+1):
            count += multiplicity
            lower += multiplicity * min(n*d, n*b - d*(j+k))
            multiplicity = multiplicity*(j-k)//(k+1)
        if n <= 12:
            direct = [j+w.bit_count() for w in range(1 << j)]
            assert count == sum(cost <= cap for cost in direct)
            # Evaluate the exact floating support witness independently.
            strict = [cost for cost in direct if d*cost < n*b]
            witness = len(strict) - exp2(-float(budget))*sum(exp2(c/n) for c in strict)
            assert lower/denom <= witness + 1e-11
            assert count == sum(comb(j,k) for k in range(j+1) if j+k <= cap)
        if lower > best:
            best, depth = lower, j
        kept.append(count)
    if b <= d:
        assert sum(kept) == fib(cap+3)-1
    lo = max(2, (best+denom-1)//denom)
    # Each parent has rank-two loss and N-j retained ages including entry.
    hi = 2*sum((n-j+1)*c for j, c in enumerate(kept))
    assert max(kept) <= 4*n*lo
    assert lo <= hi <= 4*n*(n+1)*(n+2)*lo
    return lo, hi, depth


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    assert isclose(GAMMA*BSTAR, entropy(ZSTAR))
    print(f"golden-ratio slope={GAMMA:.9f}   prefix threshold B={BSTAR:.9f}")
    check_power()
    for budget in (Q(1), Q(7, 5), Q(8, 5)):
        b = float(budget)
        x, z, rate = optimum(b)
        grid = max(min(1., b/(1+y))*entropy(y) for y in (j/20000 for j in range(20001)))
        assert grid <= rate + 1e-12 and rate-grid < 1e-7
        if z < .5:
            u = 1/log2((1-z)/z)
            assert isclose(b/u + max(0., log_partition(u)), rate)
        else:
            assert rate == 1
        print(f"B={budget}  eps={exp2(-b):.8f}  x={x:.8f}  z={z:.8f}  rate={rate:.8f}")
        print("    N     j     log2(lower)/N    log2(tree)/N")
        for n in (12, 60, 300, 900):
            lo, hi, depth = bracket(n, budget)
            print(f"{n:5} {depth:5}      {log2(lo)/n:.8f}       {log2(hi)/n:.8f}")
            assert log2(hi)/n <= rate + log2((n+1)*(n+2))/n + 1e-12
    print("All checks passed. j maximizes the conservative finite support witness.")
    print("The tree counts the total device, including the port and red ages.")


if __name__ == "__main__":
    main()

"""Certified block counts for the matched channels of Blind.md.

Python 3.11 standard library. Run python -B power.py without optimization.
All decision inequalities use integers and fractions. The integration proof
and uniform error allowance are in Power.md. No experimental data are used.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, isqrt, prod


DEN = 1 << 19
SCALE = 10**24
GRID = 1000
N0, N1 = 148903, 148904
SIGNS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def channels(base):
    # Probabilities are (4 + entry * sqrt(3))/16 or (4 + entry)/16.
    table = Counter()
    for magnitudes in permutations(base):
        for signs in product((-1, 1), repeat=3):
            g = [a*b for a, b in zip(magnitudes, signs)]
            row = tuple(sum(a*b for a, b in zip(g, col)) for col in SIGNS)
            assert sum(row) == 0
            table[row] += 1
    assert sum(table.values()) == 48
    # Exchangeability of the four Pauli names is checked, not assumed.
    for row, count in table.items():
        assert all(table[r] == count for r in permutations(row))
    return table


def probability(pattern, table, radical):
    a = b = 0
    for row, count in table.items():
        c, d = 1, 0
        for power, x in zip(pattern, row):
            for _ in range(power):
                if radical:
                    c, d = 4*c+3*x*d, x*c+4*d
                else:
                    c *= 4+x
        a += c*count
        b += d*count
    assert b == 0
    return F(a, 48*16**sum(pattern))


def law():
    left, right = channels((1, 1, 0)), channels((2, 1, 1))
    assert all(min(row) >= -2 for row in left)
    assert all(min(row) >= -4 for row in right)
    total_words = 0
    rows = {}
    print("ordered word probabilities in units of 1/524288")
    print("counts   words    singular   full    likelihood full/singular")
    for pattern in product(range(7), repeat=4):
        n = sum(pattern)
        if n > 6 or tuple(sorted(pattern, reverse=True)) != pattern:
            continue
        p = probability(pattern, left, True)
        q = probability(pattern, right, False)
        if n < 6:
            assert p == q
            continue
        mult = factorial(n)*len(set(permutations(pattern)))//prod(map(factorial, pattern))
        total_words += mult
        a, b = p*DEN, q*DEN
        assert a.denominator == b.denominator == 1
        key = "".join(map(str, pattern))
        rows[key] = (int(a)*mult, int(b)*mult)
        print(f"{key}     {mult:4d}      {int(a):4d}    {int(b):4d}    {q/p}")
    assert total_words == 4**6 and len(rows) == 9
    assert [sum(z) for z in zip(*rows.values())] == [DEN, DEN]
    tv = F(sum(abs(a-b) for a, b in rows.values()), 2*DEN)
    assert tv == F(243, 65536)
    print(f"one-block TV={tv}   equal-prior error={(1-tv)/2}")
    return rows


def floor_scaled(x):
    return x.numerator*SCALE//x.denominator


def root(x):
    return isqrt(x.numerator*SCALE*SCALE//x.denominator)


def log_ratio(a, b):
    # Twice the first eight terms of atanh, with error below 3e-34.
    x = F(a-b, a+b)
    assert abs(x) < F(1, 100)
    return floor_scaled(2*sum(x**k/k for k in range(1, 16, 2)))


def arctan_inv(a):
    return sum(F((-1)**k, (2*k+1)*a**(2*k+1)) for k in range(24))


PI = floor_scaled(16*arctan_inv(5)-4*arctan_inv(239))
assert 3*SCALE < PI < 4*SCALE


def positive_power(x, n, up=False):
    """Directed fixed-point bounds by integer binary powering."""
    y = SCALE
    offset = SCALE-1 if up else 0
    while n:
        if n & 1:
            y = (y*x+offset)//SCALE
        n //= 2
        x = (x*x+offset)//SCALE
    return y


def affinity_checks(w):
    lo, hi = sum(w.values()), sum(w.values())+len(w)
    assert 99998*SCALE//100000 < lo < hi < 999991*SCALE//1000000
    assert 100*positive_power(lo, 2*91401) > 19*SCALE
    assert 100*positive_power(hi, 2*91402, True) < 19*SCALE
    for n, factor in [(253453, 10), (329750, 20)]:
        assert factor*positive_power(hi, n, True) < SCALE
        assert factor*positive_power(lo, n-1) > SCALE
    print(f"affinity floor in units of 1e-24   {lo}   interval width at most 9 units")
    print("affinity bounds   necessary=91402   sufficient average=253453   sufficient each=329750")
    # For the six local-axis signs the probability bias is 1/1024.
    # log(20)=4 log(2)+log(5/4) < 3 gives a convenient integer cap.
    assert sum(F(3**k, factorial(k)) for k in range(9)) > 20
    print(f"local-axis product sufficient per side   {24*1024**2} blocks")


def integral_checks(w, ell):
    """Bound fourth derivatives and cover medium frequencies by integer intervals."""
    assert all(50*(abs(x)+2) < SCALE for x in ell.values())
    weight = sum(w.values())
    # Floor errors are <=1 for weights and <=2 for logs in scaled units.
    assert abs(sum(w[k]*ell[k] for k in w))+30*SCALE < weight*SCALE//10**6
    assert 10**5*sum((w[k]+1)*(abs(ell[k])+2)**2 for k in w) < 8*weight*SCALE**2
    assert 8*(150000*F(21, 1000)**4+3*12**2+F(1, 5)**4) < 8**4
    deriv = sum(comb(4, k)*8**(4-k)*4*2**k*factorial(k) for k in range(5))
    assert F(10*deriv, 6*180*GRID**4) < F(1, 10**9)

    # Distances to integers of t*abs(logLR_j-logLR_anchor)/(2*pi).
    # The ratio is represented to within 4/SCALE, including input errors.
    anchor = "3210"
    slopes = [(abs(ell[k]-ell[anchor])*SCALE//(2*PI), w[k]*w[anchor])
              for k in ("2220", "4110", "3300", "2211", "4200", "5100", "6000")]
    target = SCALE**4//20000
    count = 0
    for mid in range(20, 10_000_001, 20):
        acc = 0
        for slope, mass in slopes:
            frac = (mid*slope) % SCALE
            distance = min(frac, SCALE-frac)-10*slope-4*(mid+10)
            if distance > 0:
                acc += mass*distance*distance
                if acc >= target:
                    break
        assert acc >= target
        count += 1
    print(f"medium frequencies   {count} certified intervals covering [10,10000010]")


def phase_step(x):
    """One grid increment. The complex error is at most 3/SCALE."""
    y = F(x, SCALE*GRID)
    assert abs(y) < F(1, 50000)
    c = sum((-1)**j*y**(2*j)/factorial(2*j) for j in range(4))
    s = sum((-1)**j*y**(2*j+1)/factorial(2*j+1) for j in range(4))
    return floor_scaled(c), floor_scaled(s)


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d)//SCALE, (a*d+b*c)//SCALE


def power(z, n):
    out = (SCALE, 0)
    while n:
        if n & 1:
            out = mul(out, z)
        n //= 2
        if n:
            z = mul(z, z)
    return out


def bayes_intervals(w, ell):
    # Each prior is the probability assigned to the singular hypothesis.
    cases = [(N0, 5000), (N1, 5000), (N1, 4991), (N1, 4997), (N1, 5003)]
    increments = [phase_step(x) for x in ell.values()]
    offsets = [phase_step(log_ratio(10000-a, a)) for _, a in cases]
    angles = [(SCALE, 0)]*len(increments)
    shifts = [(SCALE, 0)]*len(cases)
    totals = [0]*len(cases)
    for k in range(10*GRID+1):
        re = sum(v*z[0] for v, z in zip(w.values(), angles))//SCALE
        im = sum(v*z[1] for v, z in zip(w.values(), angles))//SCALE
        p = power((re, im), N0)
        powers = {N0: p, N1: mul(p, (re, im))}
        coef = 1 if k in (0, 10*GRID) else (4 if k % 2 else 2)
        for j, (n, _) in enumerate(cases):
            val = mul(powers[n], shifts[j])[0]
            totals[j] += coef*((4*GRID**2*val)//(GRID**2+4*k*k))
        angles = [mul(z, x) for z, x in zip(angles, increments)]
        shifts = [mul(z, x) for z, x in zip(shifts, offsets)]

    results = {}
    err = F(1, 10**8)
    print("Bayes risk estimates with certified absolute error below 0.00000001000")
    for (n, a), total in zip(cases, totals):
        root_prior = root(F(a*(10000-a), 10000**2))
        value = F(total*root_prior, 3*GRID*SCALE*PI)
        # Round the printed center down. Included in the common error budget.
        out = value*10**11//1
        center = F(out, 10**11)
        print(f"blocks={n}  singular prior={a}/10000   center=0.{out:011d}")
        results[n, a] = center-err, center+err
    cutoff = F(1, 20)
    assert results[N0, 5000][0] > cutoff > results[N1, 5000][1]
    a, b, c = (results[N1, j] for j in (4991, 4997, 5003))
    assert b[0] > max(a[1], c[1])
    worst = 2*b[1]-min(a[0], c[0])
    assert worst < cutoff
    print("minimax error upper bound at 148904 blocks", worst)
    print("minimum for either 5 percent criterion   148904 blocks   893424 available slots")


if __name__ == "__main__":
    data = law()
    weights = {k: root(F(a*b, DEN**2)) for k, (a, b) in data.items()}
    logs = {k: log_ratio(b, a) for k, (a, b) in data.items()}
    skip = F(240*(44+3*28),DEN)
    assert skip == F(15,256)
    mu = skip*N1
    assert (mu-8000)**2/(2*mu)>30 and 20**10>10**12
    print("Expected skip count",mu,"sufficient active-call cap",6*N1-8000)
    affinity_checks(weights)
    integral_checks(weights, logs)
    bayes_intervals(weights, logs)

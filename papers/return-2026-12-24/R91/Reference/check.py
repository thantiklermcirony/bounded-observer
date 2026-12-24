"""Finite energy reference certificates. Standard library. No floating point in proof checks."""
from fractions import Fraction as Q
from math import pi, sin, sqrt, isqrt, factorial, comb, exp

D = 17
SCALE = 10**15


def decimal(q, places=12, upper=False):
    unit = 10**places
    n = -((-q*unit)//1) if upper else (q*unit)//1
    return ('-' if n < 0 else '') + str(abs(n)//unit) + '.' + str(abs(n)%unit).zfill(places)


def interval(lo, hi, places=12):
    return '[' + decimal(lo, places) + ', ' + decimal(hi, places, True) + ']'


def cholesky(A):
    """Factor an SPD band matrix in place. A[i][i-j] is entry (i,j) for j<=i."""
    for i, row in enumerate(A):
        first = max(0, i-D+1)
        for j in range(first, i+1):
            s = row[i-j]
            for k in range(first, j):
                s -= row[i-k]*A[j][j-k]
            row[i-j] = sqrt(s) if j == i else s/A[j][0]


def solve(A, b):
    x = list(b)
    for i, row in enumerate(A):
        x[i] = (x[i]-sum(row[i-j]*x[j] for j in range(max(0, i-D+1), i)))/row[0]
    for i in reversed(range(len(x))):
        x[i] = (x[i]-sum(A[j][j-i]*x[j] for j in range(i+1, min(i+D, len(x)))))/A[i][0]
    return x


def clock_candidate(L):
    # Inverse iteration for d^2 (I-T). This only finds an integer trial vector.
    if L <= 2*D:
        w = [SCALE]*L
        for _ in range(64):
            y = apply_kernel(w)
            peak = max(y)
            w = [(v*SCALE)//peak for v in y]
        return w
    A = [[D*D-D]+[j-D for j in range(1, D)] for _ in range(L)]
    cholesky(A)
    x = [1.0]*L
    for _ in range(19):
        y = solve(A, x)
        scale = 2*max(y)
        x = [(a+b)/scale for a, b in zip(y, reversed(y))]
    return [max(1, round(SCALE*u)) for u in x]


def apply_kernel(w):
    # d^2 T = B^T B, with B the sliding sum of width d and zero extension.
    first = [0]
    for v in w:
        first.append(first[-1]+v)
    second = [0]
    for n in range(len(w)+D-1):
        sector = first[min(n+1, len(w))] - first[max(0, n-D+1)]
        second.append(second[-1]+sector)
    return [second[i+D]-second[i] for i in range(len(w))]


def two_basis_certificate(L):
    w = clock_candidate(L)
    y = apply_kernel(w)
    # Each ratio is an integer quotient with no numerical approximation.
    ratios = [Q(v, u*D*D) for u, v in zip(w, y)]
    lo, hi = (1-max(ratios))/2, (1-min(ratios))/2
    assert 0 <= lo <= hi and hi-lo < Q(1, 10**10)
    return lo, hi


def binary_candidate(L):
    # Damped Newton steps in the strictly positive orthant, used only to find weights.
    if L == 1:
        return [SCALE]
    p = [sin(pi*(i+D/2)/(L-1+D))**2 for i in range(L)]
    p = [x/sum(p) for x in p]
    for _ in range(28):
        g = [0.0]*L
        H = [[0.0]*D for _ in range(L)]
        for n in range(L+D-1):
            start, end = max(0, n-D+1), min(L, n+1)
            q = sum(p[start:end])
            a = [v/q for v in p[start:end]]
            s = sum(t*t for t in a)
            for i in range(start, end):
                t = a[i-start]
                g[i] += 2*t-s
                for j in range(start, i+1):
                    H[i][i-j] += 2*((i == j)-t-a[j-start]+s)/q
        if max(g)-min(g) < 1e-12:
            break
        dual = sum(x*y for x, y in zip(p, g))
        A = H[:-1]  # Pin a coordinate to remove the radial null direction.
        cholesky(A)
        u = solve(A, [dual-z for z in g[:-1]])+[0.0]
        su = sum(u)
        u = [y-su*x for x, y in zip(p, u)]
        alpha = min([1.0]+[-.9*x/y for x, y in zip(p, u) if y < 0])
        p = [x+alpha*y for x, y in zip(p, u)]
        p = [(x+y)/2 for x, y in zip(p, reversed(p))]
    m = max(p)
    return [max(1, round(SCALE*x/m)) for x in p]


def binary_certificate(L):
    w = binary_candidate(L)
    G, scale = [0]*L, 10**20
    for n in range(L+D-1):
        r = range(max(0, n-D+1), min(n+1, L))
        q = sum(w[i] for i in r)
        s = sum(w[i]**2 for i in r)
        for i in r:
            G[i] += ((2*w[i]*q-s)*scale)//(q*q)
    # Each coordinate was rounded down d times.
    lo = (Q(min(G), scale)-1)/(2*(D-1))
    hi = (Q(sum(wi*(g+D) for wi, g in zip(w, G)), scale*sum(w))-1)/(2*(D-1))
    assert lo <= hi
    return max(lo, Q(0)), hi


def independent_lower(m):
    # Product-state affinity <= exp(-t^2/(2m)). Upper bound via Taylor.
    ans = Q(0)
    for t in range(1, D):
        x = Q(t*t, 2*m)
        upper = sum((-x)**k/factorial(k) for k in range(23))
        ans += (D-t)*(1-upper)
    return ans/(D*D)


def independent_upper(m):
    # Fixed-point lower enclosure for sqrt(binomial probability).
    # Integer work at every k, including both tails.
    kpow = 40
    x = []
    c = 1
    for k in range(m+1):
        x.append(isqrt((c*10**(2*kpow)) >> m))
        c = c*(m-k)//(k+1)
    y = apply_kernel(x)
    success = Q(sum(a*b for a, b in zip(x, y)), D*D*10**(2*kpow))
    return (1-success)/2

def multiply(p, q):
    c = [Q(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            c[i+j] += x*y
    return c


def add(*terms):
    c = [Q(0)]*max(len(v) for _, v in terms)
    for factor, v in terms:
        for i, x in enumerate(v):
            c[i] += factor*x
    return c


def variance_lower():
    # All coefficients are rational. Array index = degree in u=sin^2(theta/2).
    t = Q(59928, 10)
    P = multiply([(-1)**j*comb(18, j) for j in range(19)],
                 [1, -Q(52422, 100000), Q(281, 10)])
    P1 = [j*x for j, x in enumerate(P) if j]
    F1 = add((1, multiply(P, [1, -2])), (2, multiply([0, 1, -1], P1)))
    F2 = multiply([0, 4, -4], multiply(P, P))
    C = add(*[(Q((-1)**j*comb(17, 2*j+1), 17),
               [0]*j+[(-1)**k*comb(8-j, k) for k in range(9-j)]) for j in range(9)])
    a = add((Q(1, 2), [1]), (Q(-1, 2), multiply(C, C)))
    b = (4*t*t+(2-3*P[1])*t)/48
    pol = add((t, F1), (-t, [1]), (-t*t, F2), (b, a))
    n = len(pol)-1
    coefs = [sum(pol[j]*Q(comb(k, j), comb(n, j)) for j in range(k+1)) for k in range(n+1)]
    assert n == 42 and coefs[:2] == [0, 0] and min(coefs[2:]) > 0
    # Asymptotic certificate. Leading polynomial for f with P=(1-u)^18(1-u/2).
    limit_p = multiply([(-1)**j*comb(18, j) for j in range(19)], [1, -Q(1, 2)])
    lead = add((Q(1, 12), a), (-1, multiply([0, 4, -4], multiply(limit_p, limit_p))))
    leading = [sum(lead[j]*Q(comb(k, j), comb(40, j)) for j in range(k+1)) for k in range(41)]
    assert len(lead) == 41 and leading[:3] == [0, 0, 0] and min(leading[3:]) > 0
    return t-b/1000


def variance_upper():
    # Search for positive amplitudes by solving a shifted band system.
    b, L = 3000004.769, 1051
    half = L//2
    A = [[(i-half)**2-5980+b*(D*D-D)/(2*D*D)]+
         [b*(j-D)/(2*D*D) for j in range(1, D)] for i in range(L)]
    cholesky(A)
    x = [exp(-((i-half)**2)/12000) for i in range(L)]
    for _ in range(6):
        y = solve(A, x)
        scale = 2*max(y)
        x = [(a+c)/scale for a, c in zip(y, reversed(y))]
    # The actual proof uses only the integers below and their reflected symmetry.
    w = [max(0, round(SCALE*v)) for v in x]
    assert w == w[::-1]
    s = sum(i*i for i in w)
    V = Q(sum((j-half)**2*i*i for j, i in enumerate(w)), s)
    error = (1-Q(sum(i*j for i, j in zip(w, apply_kernel(w))), s*D*D))/2
    assert error <= Q(1, 1000)
    return V, error


def threshold(fun, denominator, L):
    a, b = fun(L-1), fun(L)
    assert b[1] < Q(1, denominator) < a[0]
    print("1/%-5d   %4d  %s  %s" % (denominator, L, interval(*a, 10), interval(*b, 10)))


if __name__ == "__main__":
    print("d=17. X/Z average error with L=17:", interval(*two_basis_certificate(17), 10))
    print("Two-basis optimum. Target, first passing L, errors at L-1 and L")
    for denominator, L in [(10, 26), (20, 40), (100, 101), (200, 146), (1000, 337),
                           (2000, 479), (10000, 1081), (100000, 3434)]:
        threshold(two_basis_certificate, denominator, L)
    print("Binary optimum. Target, first passing L, errors at L-1 and L")
    for denominator, L in [(10, 5), (20, 10), (100, 38), (200, 60), (1000, 154),
                           (2000, 225), (10000, 526)]:
        threshold(binary_certificate, denominator, L)
    print("Independent unit-gap systems. Target, m, lower bound at m-1, upper bound at m")
    for denominator, m in [(100, 1172), (1000, 11972)]:
        lo, hi = independent_lower(m-1), independent_upper(m)
        assert hi < Q(1, denominator) < lo
        print("1/%-5d %5d  %s  %s" % (denominator, m, decimal(lo), decimal(hi, 12, True)))
    vmin = variance_lower()
    vmax, err = variance_upper()
    assert Q(2992807733, 10**6) < vmin <= vmax < Q(2992807742, 10**6)
    print("Variance infimum at average error 0.001:", interval(vmin, vmax, 6))
    print("Achieved error upper bound:", decimal(err, 14, True))

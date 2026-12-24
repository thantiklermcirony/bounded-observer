"""R113 finite registers. Standard Python, exact integer/rational comparisons."""
from fractions import Fraction as Q
from math import comb, factorial, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")

PI_LO, PI_HI = Q("3.14"), Q(22, 7)
TARGET = Q("1e-10")
K = 32


def up(x, places=15):
    t = 10**places
    n = -((-x.numerator*t)//x.denominator)
    return f"{n//t}.{n%t:0{places}d}"


def bound(D, m, b, delta, a):
    N = D-m
    assert D > 2*m and 0 < delta <= TARGET and 1 < b
    # For r >= delta on the half circle, |b cos(pi r)| <= 1.
    x = PI_LO*delta
    assert PI_HI*delta < 1 and b*(1-x*x/2+x**4/24) < 1
    # Rational upper bound on cosh(a), lower bound on cosh(N a).
    assert 0 < a < 1 and 1 + a*a/(2*(1-a*a/12)) < b
    C = sum((N*a)**(2*j)/factorial(2*j) for j in range(25))
    exact = Q(2*D, m)/C**2
    # Error of truncating positive closed-walk counts at 64 transitions.
    assert N*N*(1-1/b**2) < 16**2 and D <= 36*m
    j = 2*K+2
    tail = Q(16**j, factorial(j))/(1-Q(256, (j+1)*(j+2)))
    pair = 24*tail
    assert pair < Q("1.4e-12") and exact + pair < Q("1e-8")
    print(f"D={D} m={m} mean={(D-1)}/2")
    print("  full taper joint failure <=", up(exact))
    print("  finite sum joint failure <=", up(exact+pair))
    return exact+pair


def prefix_table(f, degree):
    # Newton coefficients of f at 0,1,...,degree. Sum the first n values.
    row = [f(j) for j in range(degree+1)]
    coefficients = []
    while row:
        coefficients.append(row[0])
        row = [b-a for a,b in zip(row,row[1:])]

    def prefix(n):
        return sum(a*comb(n, i+1) for i,a in enumerate(coefficients))
    return prefix


def state_test(D, m, b):
    # Exact weights at actual register size, without a D-entry array.
    N = D-m
    rho = 1-1/b**2
    common = lcm(*range(1,K+1))*rho.denominator**K
    weights = [(common*Q(N,k)*rho**k) for k in range(1,K+1)]
    assert all(w.denominator == 1 for w in weights)
    weights = [int(w) for w in weights]

    def interior(j):
        return sum(z*comb(j-1,k)*comb(N-j-1,k) for k,z in enumerate(weights))
    P = prefix_table(lambda j: interior(1+j), 2*K-2)
    assert 2*common + P(N-1) == 2*common*sum(comb(N,2*k)*rho**k for k in range(K+1))
    for j in (m, N//2, N-1):
        assert P(j)-P(j-1) == interior(j) == interior(N-j)

    def amplitude(j):
        if j >= N:
            j = D-1-j
        return common+P(j) if j < m else P(j)-P(j-m)

    left = prefix_table(lambda j: amplitude(j)**2, 4*K-2)
    mid = prefix_table(lambda j: amplitude(j+m)**2, 4*K-2)
    A = left(m)
    B = mid(N-m)

    def mass(j):
        if j <= m:
            return left(j)
        if j <= N:
            return A+mid(j-m)
        return 2*A+B-left(D-j)

    total = mass(D)
    assert 2*mass(D//2) == total > 0
    for j in (0, 257, m-1, m, D//3, D//2, N-1, N, D-1):
        assert mass(j+1)-mass(j) == amplitude(j)**2 > 0
        assert amplitude(j) == amplitude(D-1-j)
    print("  full-size mass table passed, integer squared norm bits", total.bit_length())


def small_walk():
    # Independently expand twice the Chebyshev polynomial divided by b^N.
    for b in (Q(7,6), Q(1)+Q(1,2**65)):
        rho = 1-1/b**2
        last, row = [2], [1,1]
        for n in range(2,19):
            new = [row[j] + row[j+1] - last[j]/b**2 for j in range(n-1)]
            last, row = row, [1]+new+[1]
            check = [sum(Q(n,k)*rho**k*comb(j-1,k-1)*comb(n-j-1,k-1)
                         for k in range(1,min(j,n-j)+1)) for j in range(1,n)]
            assert row == [1]+check+[1]
    print("34 polynomial and closed-walk comparisons passed")


def uniform():
    D = 2**60
    x = D*TARGET
    failure = 1/x+1/x**2
    assert failure < Q("1e-8")
    print(f"uniform D={D} joint failure <=", up(failure))
    gap = Q(29,2)
    assert 2*TARGET < gap/2**36 < Q(".31")
    assert 1/(4*(PI_HI*gap)**2) > Q(".00012")
    print("uniform D=2^36 worst-case error for any measurement > 0.00012")
    M = 1550000000
    assert Q(".31")/(M-1) > 2*TARGET and M*(1-Q("1e-8")) > 2**30
    G = (1-2*Q("1e-4"))/(2*TARGET)
    assert G == 4999000000
    count = Q(".001")/4096/G
    assert count < Q("4.89e-17")
    assert Q("4.89e-17")*4*PI_HI*Q(".60")**3/18 < Q("7.4e-18")
    print("continuum specification requires mean generator >=", G)


if __name__ == "__main__":
    uniform()
    small_walk()
    main = (2**36, 2**31, 1+Q(1,2**65), Q("7.5e-11"), Q("2.30e-10"))
    compact = (40_000_000_000, 1_600_000_000, 1+Q("4.9e-20"), TARGET, Q("3.13e-10"))
    for design in (main, compact):
        err = bound(*design)
        state_test(*design[:3])
        if design == main:
            assert err < Q("1.5e-11") and err + Q("9e-9") < Q("1e-8")
            assert design[3]+Q("2.5e-11") == TARGET
    print("PASS")

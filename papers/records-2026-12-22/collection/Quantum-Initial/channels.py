"""Exact coefficient and bias tests for Channels.md. Python standard library."""
from fractions import Fraction as F
from math import comb, factorial


def coefficients(N):
    # Entry n is 2**n n! times the order-n power series coefficient in s.
    # Its entries are ordinary power coefficients in q.
    A, a, b, c, x, y, z, T, f = data = [[[1]] for _ in range(9)]
    T[0] = [0]
    y[0] = [0, 1]
    for n in range(N):
        def add(*terms):
            out = [0] * max(len(p) for k, p in terms)
            for k, p in terms:
                for j, v in enumerate(p):
                    out[j] += k*v
            while len(out) > 1 and not out[-1]:
                out.pop()
            return out

        def product(P, Q):
            out = [0]*(3+n//3)
            for m in range(n+1):
                h = comb(n, m)
                for i, u in enumerate(P[m]):
                    if not u:
                        continue
                    w = h*u
                    for j, v in enumerate(Q[n-m]):
                        out[i+j] += w*v
            return out

        vals = [
            add((2, product(a, A))),
            add((3, x[n]), (-4, product(a, b))),
            add((3, product(c, c)), (-4, product(b, b))),
            add((2, product(a, c)), (-2, product(b, c))),
            add((-4, y[n])),
            add((2, x[n]), (-2, z[n]), (-4, product(b, y))),
            add((4, y[n]), (-8, product(b, z))),
            add((2, A[n])),
            add((-2, product(a, f))),
        ]
        for series, p in zip(data, vals):
            assert sum(map(abs, p)) <= 12**(n+1)*factorial(n+1)
            series.append(p)

    def row(P, n):
        return [F(u, 2**n*factorial(n)) for u in P[n]]

    for n in range(1, N+1):
        assert len(T[n])-1 <= (n-1)//3 and len(f[n])-1 <= n//3
        if n % 3 == 0:
            m = n//3
            r = F(1, 2**m*factorial(m))
            assert row(f,n)[m] == r
            assert row(A,n)[m] == (-1)**m*r
            if n < N:
                assert row(T,n+1)[m] == (-1)**m*r/(n+1)
    print("Leading q coefficients and time degrees checked through s order", N)
    return [[row(P, n) for n in range(N+1)] for P in (T, f)]


def interval(tag, lo, hi, power):
    scale = 10**power
    l, h = lo*scale//1, -((-hi)*scale//1)
    assert lo <= hi
    print(tag, l, h, "times 10^-" + str(power))


def inverse_norm(M):
    r = len(M)
    a = [row+[F(i==j) for j in range(r)] for i,row in enumerate(M)]
    for i in range(r):
        k = next(k for k in range(i,r) if a[k][i])
        a[k],a[i] = a[i],a[k]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in range(r):
            if i != j:
                a[j] = [x - a[j][i]*y for x,y in zip(a[j],a[i])]
    assert all(a[i][j]==(i==j) for i in range(r) for j in range(r))
    return max(sum(abs(x) for x in row[r:]) for row in a)


def assess(P, name):
    N = len(P)-1
    s = F(1,25)
    r = 6*s
    tail = r**(N+1)/(1-r)
    coeff = [F(0)]*max(map(len,P))
    for j, row in enumerate(P):
        for k, v in enumerate(row):
            coeff[k] += v*s**j
    print(name)
    for i in (1, 0, -1):
        v = sum(z*i**j for j,z in enumerate(coeff))
        interval("q="+str(i), v-tail, v+tail, 18)
        if i != 0:
            # Verify Chapter 18 values on endpoints.
            if name=="time":
                l = 40805171469 if i==1 else 40805811368
                assert l <= (v-tail)*10**12 and (v+tail)*10**12 <= l+1
            elif i == 1:
                upper = v
            else:
                assert 59110369 <= (upper-v-2*tail)*10**12 and (upper-v+2*tail)*10**12 <= 59110370
    bias = sum(coeff[2::2])
    interval("endpoint mean minus middle", bias-2*tail, bias+2*tail, 18)
    # Convert q**j to cos(m angle) via the binomial theorem.
    cheb = [F(0)]*len(coeff)
    for j,z in enumerate(coeff):
        for k in range(j//2+1):
            m=j-2*k
            cheb[m] += F(1 if m==0 else 2,2**j)*comb(j,k)*z
    for n in range(1,9):
        m = n+1
        err = sum(map(abs, cheb[m+1:]))+tail
        main = abs(cheb[m])
        power = 0
        while main*10**power < 100000:
            power += 1
        assert main > err
        interval("minimax bias n="+str(n), main-err, main+err, power)
    # A degree-4 rational function has singular 5 by 5 shifted Hankel matrix.
    H = [[coeff[i+j+1] for i in range(5)] for j in range(5)]
    k = 5*tail*inverse_norm(H)
    assert k < 1
    interval("5x5 perturbation test", k, k, 18)
    for d in (1, 2):
        m = d*d
        samples = []
        for j in range(2*m+2):
            q = F(2*j,2*m+1)-1
            v = sum(a*q**i for i,a in enumerate(coeff))
            left = [q**i for i in range(m+1)]
            samples.append(left+[v*a for a in left])
        floor = 1/((m+1)*inverse_norm(samples))-tail
        assert floor > 0
        power = 0
        while floor*10**power < 10000:
            power += 1
        interval("stationary uniform lower certificate d="+str(d), floor, floor, power)
    base = sum(P[j][0]*s**j for j in range(3))
    amp = r**3/(1-r)
    assert 0 < base-amp < base+amp < 1
    assert 1/(1-r**3) < F(1015,1000)
    print("Random-order baseline",base,"amplitude",amp,"expected copies at most",1/(1-r**3))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    T,f = coefficients(108)
    assess(T, "time")
    assess(f, "frequency")


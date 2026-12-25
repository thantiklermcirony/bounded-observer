"""R183. Rational certificates for the coherent shell construction in Coherence.md."""
from fractions import Fraction as F
from math import gcd, isqrt


def convolution(a, b):
    z = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i+j] += x*y
    return z


def power(a, k):
    z = [1]
    for _ in range(k):
        z = convolution(z, a)
    return z


def ceil_log2(x):
    assert x >= 1
    k = (x.numerator//x.denominator).bit_length()-1
    if (1 << k) < x:
        k += 1
    assert x <= (1 << k) and (k == 0 or x > (1 << (k-1)))
    return k


def up(x, places=15):
    scale = 10**places
    k = -((-x*scale)//1)
    return f"{k//scale}.{k%scale:0{places}d}"


def example(d, N):
    n = d+1
    # Integer counts for a product of two square-root probability amplitudes.
    a, b = power([1]*n, N), power([1]*(4*d), N)
    Z = (4*d*n)**N
    K = N*(5*d-1)
    assert sum(a)*sum(b) == Z and len(a)+len(b) == K+2
    rows = [[0]*n for _ in range(K+1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            rows[i+j][i % n] += x*y

    # Every complete shell will be replaced by a uniform residue vector.
    # Its first d nonconstant Fourier moments vanish, even for composite n.
    for j in range(1,n):
        g = gcd(j,n)
        assert [(sum(j*r % n == k for r in range(n))) for k in range(n)] == [
            g if k%g == 0 else 0 for k in range(n)]
    # Excluding the k in [d,4d-1] at every step counts the bad strings.
    single = convolution([1]*n, [1]*(4*d))
    bad = power([c if k < d or k >= 4*d else 0 for k,c in enumerate(single)],N)
    assert sum(bad)*4**N == Z

    # Integer square-root bounds enclose each projection probability.
    # The harmonic mean and common flat mass are rational cross-checks.
    scale = 10**32
    saved = []
    flat = 0
    for k, row in enumerate(rows):
        opposite = rows[K-k]
        assert all(w == opposite[(N*d-r) % n] for r,w in enumerate(row))
        good = sum(row)-bad[k]
        floor = n*min(row)
        assert floor >= good >= 0 and good % n == 0
        flat += floor
        if floor == 0:
            saved.append(F(0))
            continue
        harmonic = F(n*n)/sum(F(1,w) for w in row)
        assert floor <= harmonic <= sum(row)
        base = sum(isqrt(w*scale*scale) for w in row)
        low = F(base**2, n*scale**2)
        high = F((base+n)**2, n*scale**2)
        assert low <= sum(row) and high >= harmonic
        saved.append(max(low,harmonic))
    assert saved == saved[::-1]
    assert sum(F(2*k-K)*x for k,x in enumerate(saved)) == 0
    miss = F(1)-sum(saved)/Z
    assert 0 < miss <= F(Z-flat,Z) <= F(1,4**N)
    # h_2(miss) + miss*log_2(Nd) <= miss*(ceil_log2(Nd/miss)+3/2).
    entropy = miss*(ceil_log2(F(N*d)/miss)+F(3,2))
    assert entropy <= F(1,4**N)*(2*N+ceil_log2(N*d)+F(3,2))
    print(f"d={d:2}, N={N:2}, dims={len(a)}x{len(b)}, energy/pi={F(K,n)}, "
          f"1-T <= {up(miss)}, bits <= {up(entropy)}")
    return entropy


def strip_weights():
    # Finite rays give an exact check of the alternating edge-weight identities.
    for x in [F(0), F(1,9), F(1,3), F(49,100)]:
        for y in [F(1,10), F(1,3), F(1)]:
            cost = F(0)
            for sign in (-1,1):
                w = [1/((x+sign*j)**2+y*y) for j in range(121)]
                b = [F(0)]*len(w)
                for j in reversed(range(1,len(w))):
                    b[j-1] = w[j]-b[j]
                    assert b[j-1] >= 0
                assert sum(b) == sum(w[1::2])
                cost += b[0]
            assert cost <= 1/(x*x+y*y)
    print("Finite alternating weights verified on twelve rational grids.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    t = F(16,63)
    assert 1/(2*t) == F(63,32)
    assert F(31,32)-3*t/2 == F(63,8)*F(395,5292)
    print("Four-setting entropy threshold verified at loss 395/5292.")
    strip_weights()
    for d in (2,3,8):
        for N in (1,2,5,10):
            bits = example(d,N)
            if N == 5 and d == 3:
                assert bits < F(18,10**6)
    print("Energy in units hbar/tau. Entropy and overlap bounds round upwards.")
    print("The reversal is exact. 1-T measures infidelity with the product input.")

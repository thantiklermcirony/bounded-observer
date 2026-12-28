"""R334. Finite arithmetic checks for Scales.md. Standard library only."""
from fractions import Fraction as F
from math import isqrt


def label_checks():
    """Test all stated sufficient conditions on a small grid of multipliers.

    This tests the decoder under its claimed noise tolerance, not the
    existence or quality of an empirical multiplier list.
    """
    b, N = 3, 4
    B, M = 2**b, 16*2**b
    h = isqrt(b - 1) + 1
    present = missed = usable = 0
    for s in range(b):
        units = [1] + [2**(j*b+s) for j in range(1, N+1)]
        for d in range(1, 2**(N*b)):
            j = max(i for i, u in enumerate(units) if u <= d)
            for a in range(8, 17):  # lambda = a/8
                # For any coarser scale an early crossing has the true sign.
                for i in range(max(1, j), N+1):
                    u = units[i]
                    assert 0 < a*d < (M//2 - 1)*8*u
                    if a*d >= 2*u:  # could reach 1/2 with error <=1/4
                        assert d*8 >= B
                if j == 0:
                    assert d < B*B  # exact on scale zero
                else:
                    assert a*d >= 8*units[j]
                present += 1
                if j < 2 or d < 2**h * units[j]:
                    continue
                for i in range(1, j):
                    u = units[i]
                    assert d >= B * 2**h * u
                    missed += 1
                    rem = (a*d) % (8*u*M)
                    if 8*u <= rem <= (M//2-1)*8*u:
                        # Remain in positive half after any error <=1/4.
                        assert rem - 2*u >= 4*u
                        assert rem + 2*u < (M//2)*8*u
                        assert d*8 >= B
                        usable += 1
    assert usable > 0
    print("required scale present", present,
          "missed on good offset", missed, "inside safe window", usable)


def bits(n):
    return (n-1).bit_length()


def certificate(N, eps, registers):
    """q=2, b=N, T=2^(N^2)-1. Use rational upper bounds throughout."""
    b, H = N, N**3
    h = isqrt(b-1) + 1
    assert N >= 64 and registers in (1, 2)
    # K gives 2K eta^2 > log(T b N).  Binomial <= 2^(N-1).
    K = (N*N + 2*N + 1)*N*N
    # 2/M and each truncation term are bounded by 1/N^3.
    assert 2**N >= 16*N and 2**N >= 2*N**3

    def upper(m):
        rho = F(m, N-1)
        beta = F(h, b) + (1-rho)*(F(1, 2) + F(1, H) + F(16, 2**h) + F(1, N))
        noise = F(m+2, 2*(H-1))
        if registers == 2:
            return 2*beta + 2*noise + F(1, H)
        return 1 - F(2, 3)*(1-beta-noise) + F(1, H)

    lo, hi = -1, N-1
    assert upper(hi) <= eps
    while hi-lo > 1:
        mid = (lo+hi)//2
        if upper(mid) <= eps:
            hi = mid
        else:
            lo = mid
    branches = 3 if registers == 1 else 1
    logR = b + bits(128*H)
    dim_bits = bits(branches*b*K) + N-1 + registers*(logR+b + (hi+1)*logR)
    # log2 T >= N^2 - 1. Round exponent upwards to 5 places.
    exp = (100000*dim_bits + N*N-2)//(N*N-1)
    print("N", N, "eps", eps, "registers", registers, "m", hi,
          "exponent at most", f"{exp//100000}.{exp%100000:05d}")


if __name__ == "__main__":
    label_checks()
    for n in (4096, 65536):
        certificate(n, F(1, 10), 2)
        certificate(n, F(1, 4), 2)
        certificate(n, F(2, 5), 1)

"""Inside-Read / Limit. Python 3, no third-party packages."""
from fractions import Fraction as F
from math import cos
from math import erfc, fsum, log, pi, sin, sqrt, tan

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def atan_upper(x):
    # Positive final term of the alternating series.
    return sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(7))


def rational_checks():
    # pi/4 = atan(1/2) + atan(1/3) by tangent addition in (0,pi/2).
    pi_up = 4*(atan_upper(F(1,2)) + atan_upper(F(1,3)))
    assert pi_up < F(22,7)
    # (L-2)/L >= 1/2, t<=3.
    assert F(1,2)/(8*pi_up*3) > F(1,152)
    # log 2 >= 2/3 by integrating the first term of 2*atanh(1/3).
    assert F(152,24**2) <= F(1,3)
    # e < 3 from n! >= 2^(n-1) for n>=1, strict for n>=4.
    assert 2*pi_up < 9
    assert F(76,6*64) < F(1,2)
    assert 2*24**2*2 == 2304
    assert 32+16*3 < 81
    assert F(1,1)+F(3+3,4) <= 3 and F(3,1)+F(4,3) < 5
    assert F(2,1)*pi_up*3/128 < F(1,2)
    # Dyadic blocks below the last real mode, and worst sparse constants.
    for L in range(6,129,2):
        m = 2**L
        z = 2**(L//2)
        K = m*m
        assert K*2**(L-2) == m**3//4
        assert F(1,m)-F(1,m**3) >= F(1,2*m)
        assert F(m,4*K)+F(1,4*m**3) <= F(1,2*m)
        r = F(76,L*m)
        q = F(1,9*z)
        assert 1/((m//2)*q)+2*r/q == 9*(2+F(152,L))/z
    # Per-window grid exponents exceed growth exponents in L and j.
    assert F(16**2,6)>6 and F(8**2,2)>6
    print("Exact arithmetic: variance, tail, grid, cost and sparse-count constants pass.")


def spectrum(n, ell, t):
    # eta = 1. Compare independent mode and complex Fourier counts.
    D = n/ell
    L = max(1, int(log(D, 8) + 1e-12))
    kmax = n//2
    omega = [0.0]+[2*t*n*sin(pi*k/n) for k in range(1,kmax+1)]
    mult = [0]+[1 if 2*k==n else 2 for k in range(1,kmax+1)]
    vac = fsum(mult[k]*omega[k]/2 for k in range(1,kmax+1))
    assert abs(vac/(t*n/tan(pi/(2*n)))-1) < 2e-13
    weights = [0.0]
    for k in range(1,kmax+1):
        filt = sin(pi*k*ell/n)/(ell*sin(pi*k/n))
        assert abs(filt) <= min(1,D/(2*k))+1e-12
        assert 4*t*k-1e-10 <= omega[k] <= 2*pi*t*k+1e-10
        weights.append(mult[k]*filt*filt/(2*omega[k]))
    assert 1+fsum(weights) <= 5*L
    lo = min(kmax, int(D))
    assert 1+fsum(weights[:lo+1]) <= 3*L
    j = 0
    while lo < kmax:
        hi = min(kmax,int(2**(j+1)*D))
        assert fsum(weights[lo+1:hi+1]) <= 4.0**(-j)
        j += 1
        lo = hi
    # Low and moderate N test: average real-space covariance matrix.
    if n <= 256:
        def cov(d):
            return fsum(cos(2*pi*k*d/n)/(4*t*n*sin(pi*k/n))
                        for k in range(1,n))
        old = fsum((ell-abs(i))*cov(i) for i in range(1-ell,ell))/ell**2
        assert abs(old-fsum(weights)) < 1e-12
    print(f"N={n:7d} ell={ell:5d} t={t:.1f}  vacuum/N^2={vac/n**2:.9f}"
          f"   window variance (nonuniform)={fsum(weights):.9f}")
    return weights


def sparse_example(n, ell, t):
    weights = spectrum(n,ell,t)
    L = 6
    m = 2**L
    K = m*m
    assert n >= ell*m**3 and n < ell*(2*m)**3
    var = fsum(weights[K:])
    assert var >= L/152
    z = L/(24*sqrt(var))
    q = 0.5*erfc(z/sqrt(2))
    assert q >= 1/(9*sqrt(m))
    # The spacings represent every pair since n is a multiple of m.
    assert n % m == 0
    groups = [fsum(weights[k::m]) for k in range(K,K+m)]
    corrs = [fsum(w*cos(2*pi*i*j/m) for i,w in enumerate(groups))/var
             for j in range(1,m)]
    assert max(map(abs,corrs)) <= 76/(L*m)
    print(f"  sparse m={m}  high V={var:.9f}  max |rho|={max(map(abs,corrs)):.9f}"
          f"  marginal excursion q={q:.9f}")


def examples():
    print("Floating-point spectral diagnostics, eta=1. These do not prove the limit.")
    for n, ell in [(31,1),(32,1),(65,7),(128,8),(256,16),
                   (1024,1),(1024,64),(16384,1),(16384,1024)]:
        spectrum(n,ell,2.4)
    sparse_example(2**18,1,3.0)
    sparse_example(2**19,2,2.4)
    print("Conservative all-window upper bound, E=J=eta=1 (not empirical failure rates).")
    for L in (16,256,4096,65536):
        # Evaluation with exact powers, including the high-vacuum term.
        bound = F(1,2**L)+2304*(F(2,L**2)+F(1,L))+9*(2+F(152,L))/2**(L//2)
        print(f"  D=2^{3*L:<7d}  bound capped at one: {float(min(bound,1)):.9f}")
    print("All assertions passed.")


if __name__ == "__main__":
    rational_checks()
    examples()

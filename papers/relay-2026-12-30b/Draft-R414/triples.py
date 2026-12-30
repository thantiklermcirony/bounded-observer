"""R414. Identical qutrits at energies 0, 1, M. Python 3.11 and NumPy.

All tests use synthetic states. The crossing table separates integer proofs for
small M from numerical estimates. The Gaussian curve is an extrapolation.
"""
from math import ceil, comb, cos, fsum, isqrt, pi, sin, sqrt
import numpy as np


def close(a, b, tol=3e-12):
    np.testing.assert_allclose(a, b, rtol=0., atol=tol)


def dense(M, n, v):
    # Explicit basis of labelled copies. Never group by occupation or parity.
    psi, energy = np.array([1. + 0j]), np.array([0])
    for _ in range(n):
        psi = np.kron(psi, v)
        energy = (energy[:, None] + [0, 1, M]).ravel()
    rho = np.outer(psi, psi.conj()) * (energy[:, None] == energy)
    return np.abs(np.linalg.eigvalsh(rho-rho.conj())).sum()/2


def multinomial(n, p):
    return {(n-b-c, b, c): comb(n, c)*comb(n-c, b)
            * p[0]**(n-b-c)*p[1]**b*p[2]**c
            for c in range(n+1) for b in range(n-c+1)}


def parity(M, n, p):
    bins = np.zeros((2, n*M+1))
    for (_, b, c), w in multinomial(n, p).items():
        bins[c % 2, b+M*c] += w
    close(bins.sum(), 1.)
    return 2*np.sqrt(bins[0]*bins[1]).sum()


def optimal(M):
    return ((M-1)/(2*M), .5, 1/(2*M))


def peak(M):
    return 2.**(1-M)*((M-1)/M)**((M-1)/2)


def matrices():
    cases = 0
    for M in range(2, 7):
        for p in ((1/3,)*3, (.21, .62, .17), optimal(M)):
            v = np.sqrt(p)*[1., 1., 1j]
            for n in range(1, 6):
                close(dense(M, n, v), parity(M, n, p))
                cases += 1
            # Phases can be indistinguishable even after a resonance.
            # At n=M only the phase along (M-1,-M,1) contributes.
            if M <= 5:
                theta = np.array([.17, -.51, .29])
                phase = theta @ np.array([M-1, -M, 1])
                close(dense(M, M, np.sqrt(p)*np.exp(1j*theta)),
                      abs(sin(phase))*parity(M, M, p))
                close(dense(M, M, np.sqrt(p)*np.exp(.31j*np.array([0, 1, M]))), 0.)
                cases += 2
    print(f"{cases} explicit energy-pinched density matrices passed, up to 243 rows.")


def activation():
    rng = np.random.default_rng(414)
    for M in range(2, 33):
        close(parity(M, M-1, (1/3,)*3), 0.)
        close(parity(M, M, (1/3,)*3)/(2*sqrt(M)/3**M), 1.)
        close(parity(M, M, optimal(M))/peak(M), 1.)
        # Competing common populations and arbitrary phases, including zero support.
        p, q, r = np.vstack([rng.dirichlet([.5]*3, 1000), np.eye(3)]).T
        amplitude = 2*np.sqrt(M*p**(M-1)*q**M*r)
        assert np.max(amplitude/peak(M)) <= 1.+1e-12
    print("First activation, optimized common populations and 31,093 competitors passed.")


def shift(p, ell):
    # Include mass carried off the simplex. Discarding it understates TV.
    q = {tuple(a+b for a, b in zip(x, ell)): w for x, w in p.items()}
    tv = .5*fsum(abs(p.get(x, 0.)-q.get(x, 0.)) for x in p.keys() | q.keys())
    affinity = fsum(sqrt(w*q.get(x, 0.)) for x, w in p.items())
    return tv, affinity


def bounds():
    cases = 0
    for n in [*range(1, 33), 48, 72, 120]:
        p = multinomial(n, (1/3,)*3)
        q = multinomial(n+1, (1/3,)*3)
        tv1, f1 = shift(p, (1, -1, 0))
        close(tv1, 3*fsum(abs(a-b)*w for (a, b, c), w in q.items())/(2*(n+1)))
        step = sqrt(3/(2*(n+1)))
        assert tv1 <= step+1e-12 and 1-f1 <= step**2+1e-12
        for M in range(2, 13):
            actual = parity(M, n, (1/3,)*3)
            tv, f = shift(p, (M-1, -M, 1))
            assert tv <= M*tv1+1e-12
            assert 1-tv <= f+1e-12 and f <= actual+1e-12
            # The Hellinger triangle gives a second lower bound.
            assert 1-f <= M*M*(1-f1)+1e-12
            theta = pi/(2*M)
            sharper = sqrt(1-(1-(8/9)*sin(theta)**2)**n)
            assert actual <= sharper+1e-12
            assert sharper <= sqrt(1-cos(theta)**(2*n))+1e-12
            cases += 1
    print(f"{cases} tests passed for translated counts, affinity and phase-shift bounds.")


def integer_crossing(M):
    # Integer counts of labelled strings by energy and parity. Extend by a letter.
    # Each individual square root is enclosed by rounding down and then up
    # on a binary grid. A classification is required even for the preceding n.
    a, b, total = [1], [0], 1
    scale = 1 << 48
    prev = 0.
    for n in range(1, 6*M*M+1):
        even, odd = [0]*(M*n+1), [0]*(M*n+1)
        for k, (u, v) in enumerate(zip(a, b)):
            even[k] += u
            even[k+1] += u
            even[k+M] += v
            odd[k] += v
            odd[k+1] += v
            odd[k+M] += u
        a, b = even, odd
        total *= 3
        assert sum(a)+sum(b) == total
        lo = sum(isqrt((u*v)*scale**2) for u, v in zip(a, b) if u and v)
        hi = lo+len(a)
        den = total*scale
        if n < M:
            assert lo == 0
        if 4*lo > den:
            return n, prev, 2*lo/den
        assert 4*hi < den, "increase the square-root precision"
        prev = 2*lo/den
    raise AssertionError("missing crossing")


def window(M, n):
    # Restrict all three counts to n/3 +/- 6 sqrt(n), rounded outwards.
    # Union bound and Hoeffding give discarded mass <= 6 exp(-72).
    # The trace-distance contrast changes by <= 2 sqrt(discarded mass)
    # after conditioning the pure vector. Floating-point error is separate.
    # Storage O(M sqrt(n) + sqrt(n)), time O(n + M sqrt(n)).
    width = ceil(6*sqrt(n))
    low = max(0, n//3-width)
    high = min(n, (n+2)//3+width)
    # Poisson weights proportional to (n/3)^j / j!, relative to the mode.
    # Their product on a+b+c=n is proportional to the multinomial.
    mode = n//3
    w = np.ones(high-low+1)
    w[mode-low+1:] = np.cumprod((n/3)/np.arange(mode+1, high+1))
    w[:mode-low] = np.cumprod(np.arange(mode, low, -1)/(n/3))[::-1]
    bins = np.zeros((2, (high-low)*(1+M)+1))
    for j, wc in enumerate(w):
        # Fix c=low+j. The remaining offsets sum to k.
        k = n-3*low-j
        start, stop = max(0, k-high+low), min(k, high-low)+1
        if stop > start:
            bins[(low+j) % 2, M*j+start:M*j+stop] += (
                wc*w[start:stop]*w[k-stop+1:k-start+1][::-1])
    return 2*np.sqrt(bins[0]*bins[1]).sum()/bins.sum()


def gaussian(ratio, points=1024):
    # Conditional Gaussian approximation on an energy line. With a uniform
    # trial the inverse variance along (M-1,-M,1) is 6*(M*M-M+1)/n.
    # Integrate over the fractional displacement of that line's centre.
    r = (np.arange(points)+.5)[:, None]/points
    j = np.arange(-16, 16)
    w = np.exp(-3*(r+j)**2/ratio)*sqrt(3/(pi*ratio))
    return 2*np.sqrt(w[:, ::2].sum(1)*w[:, 1::2].sum(1)).mean()


def estimate(points):
    lo, hi = .25, 1.
    for _ in range(45):
        t = (lo+hi)/2
        if gaussian(t, points) > .5:
            hi = t
        else:
            lo = t
    return hi


def tables():
    print("Uniform copies. First n with C_n > 1/2, certified by integer brackets.")
    print("  M      n       C_(n-1)        C_n        n/M^2")
    for M in [*range(2, 13), 16, 20]:
        n, a, b = integer_crossing(M)
        close([window(M, n-1), window(M, n)], [a, b])
        print(f"{M:3d} {n:6d}    {a:.9f}   {b:.9f}   {n/(M*M):.7f}")
    ratio = estimate(1024)
    close(ratio, estimate(256))
    print(f"Gaussian estimate for n/(M^2-M+1) at C=1/2 is {ratio:.10f}.")
    print("Larger M, floating-point crossings using adjacent copy counts.")
    print("  M      n       C_(n-1)        C_n        n/M^2")
    for M in [24, 32, 48, 64, 128, 256]:
        # C_n is nondecreasing by tracing out the last copy after pinching.
        n = ceil((M*M-M+1)*ratio)
        while window(M, n) <= .5:
            n += 1
        while window(M, n-1) > .5:
            n -= 1
        a, b = window(M, n-1), window(M, n)
        assert a < .5-1e-9 and b > .5+1e-9
        print(f"{M:3d} {n:6d}    {a:.9f}   {b:.9f}   {n/(M*M):.7f}")
    print("Uniform copies at n = round(t*(M^2-M+1)). Numerical extrapolation only.")
    print("    t         M=16          M=64          M=128       Gaussian")
    for t in [.125, .25, .5, 1., 2., 4.]:
        values = [window(M, round(t*(M*M-M+1))) for M in [16, 64, 128]]
        print(f"{t:5.3f}   " + "   ".join(f"{x:.9f}" for x in [*values, gaussian(t)]))
    print("Synthetic calculations only.")


if __name__ == "__main__":
    matrices()
    activation()
    bounds()
    tables()

"""R330. One common sampled tick and a permanently coupled two-arm switch."""
from math import pi, sqrt, sin, cos, exp, log
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def evolve(K, t):
    h, V = np.linalg.eigh(K)
    return (V*np.exp(-1j*t*h)) @ V.conj().T


def probability(A, B, k, n):
    d = len(A)
    G = (k/n)*np.eye(d)
    K = np.block([[A, G], [G, B]])
    return np.linalg.norm(evolve(K, n)[d:, :d], 'fro')**2/d


def rate(k, n):
    return k**3/(3*n*n) + k**4*(2*n-1)/(8*n**3)


def extrapolation(k, n):
    R = .5/k
    assert n*R > 1
    r = 1/(n*R)
    M = -log(2-exp(.5))
    return exp(2*M/R)*r**4/(8*(1-r*r)*(1-r*r/4))


def spectral(A):
    # Round only in these synthetic models, whose energy labels are separated.
    e, V = np.linalg.eigh(A)
    rounded = np.round(e, 8)
    return {v: V[:,rounded == v] @ V[:,rounded == v].conj().T for v in set(rounded)}


def shared(A, B):
    P, Q = spectral(A), spectral(B)
    d = len(A)
    C = sum((Q[E] @ P[E] for E in sorted(P.keys() & Q.keys())), np.zeros_like(A))
    gap = 1-np.linalg.norm(C, 'fro')**2/d
    close(gap, 1-np.trace(C)/d)
    close(gap, sum(np.linalg.norm(Q.get(E,0)-P.get(E,0),'fro')**2
                   for E in P.keys() | Q.keys())/(2*d))
    return C, max(0., min(1., gap))


def random_case(rng):
    # Multiplicities are deliberately unequal in selected log branches.
    def block(offset, lifts):
        d = len(lifts)
        Z = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        V = np.linalg.qr(Z)[0]
        return (V*(offset+2*pi*np.asarray(lifts))) @ V.conj().T
    generators = []
    for i in range(3):
        H = np.zeros((9,9), complex)
        H[:5,:5] = block(-0.27, [[0,0,1,1,-1], [1,1,-1,0,0], [0,0,-2,-2,1]][i])
        H[5:,5:] = block(1.22, [[0,2,2,-3], [2,0,0,-1], [2,0,2,-3]][i])
        generators.append(H)
    return generators


def random_tests():
    rng = np.random.default_rng(330)
    checks = 0
    for _ in range(24):
        A,B,D = random_case(rng)
        close(evolve(A,1),evolve(B,1))
        close(evolve(A,1),evolve(D,1))
        assert np.linalg.norm(A@B-B@A) > 1
        C, gap = shared(A,B)
        C2, gap2 = shared(B,D)
        C3, gap3 = shared(A,D)
        trace_norm = sum(np.linalg.svd(C3-C2@C, compute_uv=False))
        assert trace_norm/len(A) <= sqrt(gap*gap2)+1e-10
        assert sqrt(gap3) <= sqrt(gap)+sqrt(gap2)+1e-10
        # In each common phase block the integer frequencies have |m| < 32.
        integral = sum(evolve(B,-j/32) @ evolve(A,j/32) for j in range(32))/32
        close(C,integral)
        s = np.linalg.svd(C, compute_uv=False)
        for k in (0.1, 0.7, pi/2):
            limit = np.mean(np.sin(k*s)**2)
            assert (1-gap)*sin(k)**2-1e-10 <= limit <= sin(k*sqrt(1-gap))**2+1e-10
            for n in (1,2,5,13,48,128):
                p = probability(A,B,k,n)
                half = probability(A,B,k/2,n)
                estimate = (16*half-p)/(3*k*k)
                assert abs(estimate-(1-gap)) <= k**4/90+1e-10
                assert abs(p/k**2-(1-gap)) <= k**2/3+1e-10
                assert abs(p-limit) <= rate(k,n)+1e-10
                assert p <= sin(k)**2+1e-10
                if n > 2*k:
                    two = probability(A,B,k,2*n)
                    assert abs((4*two-p)/3-limit)<=extrapolation(k,n)+1e-10
                checks += 1
    print(f"{checks} finite switch comparisons in 24 noncommuting triples passed.")
    print("Composition, spectral overlap, two-strength and two-duration estimates passed.")


def examples():
    k = pi/2
    A = np.diag([-2*pi/3,0.,2*pi/3])
    B = -2*A
    close(evolve(A,1),evolve(B,1))
    C, gap = shared(A,B)
    close(gap, 2/3)
    close(C, np.diag([0,1,0]))
    print("001 clock and reversed double speed. Coupling area pi/2, limit 1/3.")
    for n in (1,4,16):
        p = probability(A,B,k,n)
        detuned = k*k/(k*k+(pi*n)**2)*sin(sqrt(k*k+(pi*n)**2))**2
        close(p, (1+2*detuned)/3)
        assert detuned <= k**6/(4*(pi*n)**4)
        print(f"n={n:2d}  probability={p:.10f}")
    c = 0.5
    x = np.array([[0.,1.],[1.,0.]])
    z = np.diag([1.,-1.])
    A = pi*(c*z+sqrt(1-c*c)*x)
    B = pi*(c*z-sqrt(1-c*c)*x)
    close(evolve(A,1),evolve(B,1))
    close(np.trace(A), np.trace(B))
    close(np.linalg.eigvalsh(A),np.linalg.eigvalsh(B))
    C, gap = shared(A,B)
    close(C.conj().T @ C, c*c*np.eye(2))
    close(gap, 1-c*c)
    limit = sin(k*c)**2
    leading = -(1-c*c)*(k/pi)**2*(limit+k*c*sin(2*k*c)/2)
    print(f"Isospectral rotation c={c}  limit={limit:.9f}  n^2 error limit={leading:.9f}")
    for n in (1,4,16,64,256):
        g = k/n
        wp = sqrt(pi*pi+g*g+2*pi*c*g)
        wm = sqrt(pi*pi+g*g-2*pi*c*g)
        p = probability(A,B,k,n)
        close(p, (1-cos(n*wp)*cos(n*wm)-(pi*pi-g*g)*sin(n*wp)*sin(n*wm)/(wp*wm))/2)
        ext = (4*probability(A,B,k,2*n)-p)/3
        print(f"n={n:3d}  p={p:.10f}  n^2 error={n*n*(p-limit):.7f}  extrapolated={ext:.10f}")
    assert abs(n*n*(p-limit)-leading)<1e-5
    print("Two strengths at a single tick, true overlap 1/4.")
    for k0 in (1.0, 0.5, 0.25):
        p = probability(A,B,k0,1)
        half = probability(A,B,k0/2,1)
        estimate = (16*half-p)/(3*k0**2)
        print(f"area={k0:.2f}  overlap={estimate:.9f}  guaranteed bias at most {k0**4/90:.9f}")
    k0 = .05
    same = (16*sin(k0/2)**2-sin(k0)**2)/(3*k0**2)
    assert abs((1-same)/k0**4-1/90)<3e-6
    for d in (4,32,128):
        A = np.zeros((d,d))
        B = np.diag([2*pi,-2*pi]+[0.]*(d-2))
        C, gap = shared(A,B)
        close(np.trace(B-A), 0)
        close(gap, 2/d)
        close(np.mean(np.sin(k*np.linalg.svd(C,compute_uv=False))**2), 1-2/d)
    print("Rare opposite lifts in 4, 32 and 128 dimensions matched the predicted 2/d deficit.")


def detuning():
    # Distinct ticks. Compute overlaps of exact eigenbases, without phase binning.
    rng = np.random.default_rng(33002)
    for _ in range(12):
        def hermitian():
            x = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            return (x+x.conj().T)/2
        A, B = hermitian(), hermitian()
        a,V = np.linalg.eigh(A)
        b,W = np.linalg.eigh(B)
        freq = b[:,None]-a
        weights = abs(W.conj().T@V)**2 / len(A)
        close(weights.sum(),1)
        for n in (1,8,32):
            expected = np.sum(weights*np.sinc(n*freq/(2*pi))**2)
            assert expected <= min(1,4/(n*abs(freq).min())**2)+1e-10
            for k in (.25, 1.):
                measured = (16*probability(A,B,k/2,n)-probability(A,B,k,n))/(3*k*k)
                assert abs(measured-expected) <= k**4/90+1e-10
    print("72 two-strength estimates for unequal, noncommuting sampled dynamics passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    random_tests()
    examples()
    detuning()

"""R417 Rate.md. Deterministic finite examples, Python 3.11 and NumPy."""
from math import pi, sin, sqrt

import numpy as np


def adj(a):
    return a.conj().T


def comm(a, b):
    return a @ b-b @ a


def spread(a):
    v = np.linalg.eigvalsh(a)
    return v[-1]-v[0]


def projector(v):
    v = np.asarray(v)
    return np.outer(v, v.conj())/(v.conj() @ v)


def evolved(h, rho, t):
    vals, vec = np.linalg.eigh(h)
    U = (vec*np.exp(-1j*t*vals)) @ adj(vec)
    return U @ rho @ adj(U)


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def event_gap(h0, h1, rho, effect, t):
    difference = evolved(h1, rho, t)-evolved(h0, rho, t)
    return abs(np.trace(effect @ difference).real)


def close(a, b, tol=3.e-12):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0.)


def two_modes():
    wc, d, g = 4., .7, .9
    N = np.diag([1., 0.])
    H0 = wc*(np.eye(2)-N)
    K = g*np.eye(2)[::-1]
    hs = [H0+w*N+K for w in (wc-d, wc, wc+d)]
    eps = g*d
    close([np.linalg.norm(comm(K, h), 2) for h in hs], [eps, 0., eps])
    omega = sqrt(g*g+d*d/4)
    print("Two modes. Coherent symmetric-detuning ratio to epsilon*t^2,")
    print("then diagonal resonant-vs-detuned ratio to g^2*d^2*t^4/12.")
    for t in (1., .1, .01, .001):
        x = event_gap(hs[0], hs[2], projector([1., 1.]), N, t)/(eps*t*t)
        close(x, (sin(omega*t)/(omega*t))**2, 2.e-9)
        y = event_gap(hs[1], hs[2], N, np.eye(2)-N, t)/(g*g*d*d*t**4/12)
        close(event_gap(hs[0], hs[2], N, N, t), 0.)
        print(f"t={t:5.3f}  {x:.7f}  {y:.7f}")
    assert abs(x-1) < 1.e-6 and abs(y-1) < 2.e-5
    # An effect invariant under the common phase can fail to commute with N.
    rho = projector([1., 1.])
    close(event_gap(H0+wc*N, H0+(wc+d)*N, rho, rho, pi/d), 1.)
    close(np.linalg.norm(comm(rho, N), 2), .5)
    print("With zero coupling the relative-phase readout has TV 1 at t=pi/d.")


def degenerate():
    # The two central levels share a charge. Their virtual excursions have
    # opposite detunings. A Y outcome on the central pair reads the phase.
    N = np.diag([0., 0., -1., 1.])
    g = 1.
    K = g*np.roll(np.eye(4), 2, axis=0)
    rho = projector([1., 1., 0., 0.])
    F = projector([1., 1j, 0., 0.])
    close(comm(rho, N), 0.)
    close(comm(F, N), 0.)
    t = .01
    print("Four levels at t=0.01. Ratio to the cubic bound.")
    for d in (1., .1, .01):
        h0, h1 = K-d*N, K+d*N
        G = spread(-comm(h1, comm(K, N)))/2
        close(G, g*sqrt(4*g*g+d*d))
        value = event_gap(h0, h1, rho, F, t)
        ratio = value/(2*d*G*t**3/12)
        print(f"d={d:4.2f}  {ratio:.6f}")
        assert 0 < ratio <= 1
    assert ratio > .9999


def general():
    # Optimize over all N-commuting effects by projecting the output
    # difference onto the blocks of N and taking half the trace norm.
    rng = np.random.default_rng(417)
    cases = 0
    for dim in (2, 3, 5, 8):
        for real in (True, False):
            def random_matrix():
                a = rng.normal(size=(dim, dim))
                if not real:
                    a = a+1j*rng.normal(size=(dim, dim))
                return (a+adj(a))/sqrt(8*dim)

            for _ in range(20):
                labels = np.arange(dim) % (dim//2+1)
                N = np.diag(labels)
                same = labels[:, None] == labels
                H0, K = same*random_matrix(), random_matrix()
                x = random_matrix()
                coherent = x @ adj(x)/np.trace(x @ adj(x))
                base = coherent*same
                a, b = sorted(rng.uniform(-1., 2., size=2))
                hs = [H0+w*N+K for w in (a, b)]
                eps = max(np.linalg.norm(comm(K, h), 2) for h in hs)
                kappa = spread(1j*comm(K, N))/2
                G = max(spread(-comm(h, comm(K, N)))/2 for h in hs)
                W = max(spread(h) for h in hs)
                assert (b-a)*kappa <= 2*eps+1.e-12
                assert G <= W*kappa+1.e-12
                for rho in (base, .95*base+.05*coherent, coherent):
                    c = distance(rho, base)
                    for t in (.017, .12, .75, 2.):
                        outputs = [evolved(h, rho, t)*same for h in hs]
                        if real:
                            # Optimize over real effects only. In a degenerate
                            # charge block an imaginary readout can see t^3.
                            outputs = [z.real for z in outputs]
                        tv = distance(*outputs)
                        stable = min(kappa*t*t/4, G*t**3/12)
                        if real:
                            stable = min(stable, W*G*t**4/12)
                        bound = (b-a)*min(kappa*t*t/2, c*kappa*t*t+stable)
                        assert tv <= bound+1.e-12
                        assert bound <= eps*t*t+1.e-12
                        cases += 1
    print(f"{cases} optimized real/complex, coherent/diagonal and mixed tests passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    two_modes()
    degenerate()
    general()
    print("Synthetic calculations only.")

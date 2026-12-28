"""R317. Full Maxwell and face-clock spectrum with a layered lapse.
Python 3 + NumPy. All angular frequencies and wave numbers are per lattice site.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from math import pi
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def harmonic(a):
    return 1/np.mean(1/a)


def curl(L, k):
    I = np.eye(L)
    S = np.roll(I, -1, axis=0)
    x, y, z = (np.exp(1j*k[i])*op-I for i, op in enumerate((S, I, I)))
    Z = np.zeros_like(I)
    return np.block([[Z, -z, y], [z, Z, -x], [-y, x, Z]])


def roots(blocks):
    vals, vecs = np.linalg.eigh(blocks)
    assert np.min(vals) > 0
    return (vecs*np.sqrt(vals)[:, None, :])@vecs.transpose(0, 2, 1)


class Web:
    def __init__(self, N):
        self.N = np.asarray(N)
        self.L = L = len(N)
        self.alpha, self.beta = min(N), max(N)
        self.next = np.roll(N, -1)
        self.mu = (N+self.next)/2
        self.E = np.concatenate((self.mu, N, N))
        # Face order (normal, layer). Four vertices in cyclic coordinate order.
        vertices = []
        for axis in range(3):
            a, b = (axis+1)%3, (axis+2)%3
            shifts = [0, int(a == 0), int(b == 0), int(a == 0)+int(b == 0)]
            vertices.extend(np.stack([np.roll(N, -j) for j in shifts], axis=1))
        vertices = np.asarray(vertices)
        H = np.array([[1, 1, 1, 1], [1, -1, 1, -1],
                      [1, 1, -1, -1], [1, -1, -1, 1]])/2
        A = H.T@(vertices[:, :, None]*H)
        M = A[:, 1:, 1:]
        self.sqrtA = roots(A)
        self.sqrtM = roots(M)
        self.Bfast = A[:, 0, 0]
        self.Bstatic = 1/np.linalg.inv(A)[:, 0, 0]
        np.testing.assert_allclose(self.Bstatic, 1/np.mean(1/vertices, axis=1),
                                   atol=1.e-13, rtol=0)
        self.gamma = np.max(self.Bfast/self.Bstatic-1)

    def full(self, k, omega):
        """All 12L columns, with no elimination of clocks or photon gradients."""
        L = self.L
        Q = np.zeros((3*L, 4, 12*L), dtype=complex)
        Q[:, 0, :3*L] = curl(L, k)*np.sqrt(self.E)
        for m, T in enumerate(self.sqrtM):
            Q[m, 1:, 3*L+3*m:3*L+3*m+3] = omega*T
        Q = (self.sqrtA@Q).reshape(12*L, 12*L)
        values = np.linalg.svd(Q, compute_uv=False)
        rank = 11*L if np.linalg.norm(k) > 0 else 11*L-2
        assert values[rank-1] > 1.e-10 and values[rank] < 1.e-11
        return values[:rank][::-1]

    def photons(self, k, static):
        B = self.Bstatic if static else self.Bfast
        Q = np.sqrt(B)[:, None]*curl(self.L, k)*np.sqrt(self.E)
        return np.linalg.svd(Q, compute_uv=False)[:2*self.L][::-1]

    def predicted(self, direction, static):
        a = np.mean(self.N)
        H = harmonic(self.N)
        F = H if static else harmonic(self.mu)
        u = np.asarray(direction, dtype=float)
        t = u[0]**2/np.dot(u, u)
        return np.sort([H*F*t + a*v*(1-t) for v in (H, F)])

    def crossover(self, ratio, normal):
        """Limiting photon slopes at Omega = ratio * |k| above the gap condition."""
        assert ratio*self.alpha > self.beta
        H, a = harmonic(self.N), np.mean(self.N)
        delta2 = ((self.N-self.next)/2)**2
        lo, hi = 0., self.beta**2
        for _ in range(80):
            y = (lo+hi)/2
            b = self.mu*(1-delta2/(self.mu**2-y/ratio**2))
            if (H if normal else a)*harmonic(b) > y:
                lo = y
            else:
                hi = y
        return np.array([lo, lo if normal else a*H])


def audit():
    n = 0
    for L in (1, 2, 3, 5, 8, 11):
        j = np.arange(L)
        N = .55+((9*j+5*j*j+2) % 23)/22
        web = Web(N)
        for omega in (.02, .15, 1., 7.):
            gap = web.alpha*min(omega, 2*np.sin(pi/L) if L > 1 else omega)
            f0 = web.full(np.zeros(3), omega)
            assert f0[0]+1.e-11 >= gap
            for direction in np.vstack([np.eye(3), [1, -2, 3]]):
                k = 2*pi/(L*8192)*direction
                full = web.full(k, omega)
                assert full[2] >= gap-web.beta*np.linalg.norm(k)-1.e-11
                # Seven uncoupled clocks per layer across the three face normals.
                rest = full.copy()
                for value in np.repeat(omega*N, 7):
                    m = np.argmin(abs(rest-value))
                    assert abs(rest[m]-value) < 2.e-11
                    rest = np.delete(rest, m)
                static = web.photons(k, True)[:2]
                assert np.max(static) < omega*web.alpha
                factor = 1+web.gamma*static**2/((omega*web.alpha)**2-static**2)
                assert np.all(full[:2]+1.e-11 >= static/np.sqrt(factor))
                assert np.all(full[:2] <= static+1.e-11)
                speeds = full[:2]**2/np.dot(k, k)
                assert max(abs(speeds-web.predicted(direction, True))) < .002
                n += 1
    print(f"{n} full spectra across 6 periods, 4 clock scales and 4 directions passed.")
    print("Checked ranks, decoupled multiplicities, gap and elimination bounds.")


def compare():
    web = Web(np.array([1.5, 1., .5, 1.]))
    axis = np.eye(3)[:2]
    print("Four layers. Each entry is a squared frequency divided by squared wave number.")
    print("Fixed Omega = 0.25. First two positive frequencies.")
    print("  copies       normal pair                 parallel pair")
    for copies in (16, 64, 256, 1024, 4096):
        k = 2*pi/(web.L*copies)
        sq = np.array([(web.full(k*a, .25)[:2]/k)**2 for a in axis])
        print(f"{copies:8}", *(f"{x:12.8f}" for x in sq.ravel()))
    target = np.array([web.predicted(a, True) for a in axis])
    print("   limit", *(f"{x:12.8f}" for x in target.ravel()))
    assert np.max(abs(target-sq)) < 2.e-6
    print("Omega = 4 |k|. First two positive frequencies.")
    joint = np.array([(web.full(k*a, 4*k)[:2]/k)**2 for a in axis])
    expected = np.array([web.crossover(4., flag) for flag in (True, False)])
    print("    4096", *(f"{x:12.8f}" for x in joint.ravel()))
    print("   limit", *(f"{x:12.8f}" for x in expected.ravel()))
    assert np.max(abs(joint-expected)) < 2.e-6
    print("Omega = |k|^2. The 9L slow branches are skipped to track photon frequencies.")
    results = []
    for a in axis:
        omega = k*k
        f = web.full(k*a, omega)
        slow, fast = np.split(f, [9*web.L])
        frozen = web.photons(k*a, False)
        assert min(slow) >= web.alpha*omega-1.e-12
        assert max(slow) <= web.beta*omega+1.e-12
        assert np.all(fast**2 >= frozen**2-2.e-13)
        assert np.all(fast**2 <= frozen**2+(web.beta*omega)**2+2.e-13)
        results.append((fast[:2]/k)**2)
    expected = np.array([web.predicted(a, False) for a in axis])
    print("    4096", *(f"{x:12.8f}" for x in np.ravel(results)))
    print("   limit", *(f"{x:12.8f}" for x in expected.ravel()))
    assert np.max(abs(expected-results)) < 2.e-6


if __name__ == "__main__":
    audit()
    compare()

"""Repeated returns of one clock, direct finite calculations."""
from math import comb, cos, pi, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def near(a, b, tol=4e-12):
    np.testing.assert_allclose(a, b, rtol=tol, atol=tol)


def outer(z):
    return np.outer(z, z.conj())


def td(rho, sigma):
    return abs(np.linalg.eigvalsh(rho - sigma)).sum() / 2


def binomial(n):
    return np.sqrt(np.array([comb(n, k) / 2**n for k in range(n + 1)]))


def exact(n):
    # [signal, reference level]. The reference is one finite ladder.
    L = n + 1
    seed = binomial(n)
    for j in range(n):
        prob = seed**2
        # Characteristic function derivatives at pi, rescaled.
        moment = sum(prob[k] * (-1)**k * (k/n)**j for k in range(L))
        near(moment, 0)
    plus = np.full(2, 1 / sqrt(2))
    state = np.outer(plus, seed)
    energies = np.arange(2)[:, None] + np.arange(L)
    for m in range(n, 0, -1):
        # Flag may be weak or strong. Discard S after each flag.
        pair = np.array([0.63, 0.62])
        expect = np.zeros((2, L))
        expect[:, :m] = np.outer(plus, binomial(m-1))
        for e in (pair, 1 - pair):
            filtered = np.sqrt(e)[:, None] * state
            filtered /= np.linalg.norm(filtered)
            rem = filtered.T @ filtered
            ref = np.zeros(L)
            ref[:m+1] = binomial(m)
            near(rem, outer(ref))
            # Covariant reset to ground and extraction isometry.
            before = np.zeros_like(state)
            before[0] = ref
            out = np.zeros_like(state)
            for k in range(m+1):
                out[0, k] = sqrt(1 - k/m) * ref[k]
                if k:
                    out[1, k-1] = sqrt(k/m) * ref[k]
            near(np.bincount(energies.ravel(), before.ravel()**2),
                 np.bincount(energies.ravel(), out.ravel()**2))
            near(out, expect)
        state = expect
    near(state[:, 0], plus)


def three_levels(n):
    # The projected first flag has no zero at -1. The target has a double zero.
    P = np.array([.25, .5, .25])
    B = np.array([.5, 0., .5])
    near(P @ np.array([1, -1, 1]), 0.)
    near(P @ np.array([0, -1, 2]), 0.)
    near(B @ np.array([1, -1, 1]), 1.)
    # A compressed pair of balanced clocks is extracted within each energy.
    for left in range(2*n, 0, -2):
        seed = binomial(left)
        expected = np.outer(np.sqrt(P), binomial(left-2))
        out = np.zeros_like(expected)
        for m in range(left+1):
            for j in range(3):
                if 0 <= m-j <= left-2:
                    weight = comb(2, j)*comb(left-2, m-j)/comb(left, m)
                    out[j, m-j] = sqrt(weight)*seed[m]
        near(out, expected)
        near(np.convolve(P, binomial(left-2)**2), seed**2)


def correlated(L, angles):
    m = np.arange(1, L)
    r = np.r_[0.0, np.sin(m * pi/L) * sqrt(2/L)]
    rm = np.r_[r[1:], 0.0]
    target = np.vstack([r, rm]) / sqrt(2)
    start = np.vstack([r, r]) / sqrt(2)
    plus = np.ones(2) / sqrt(2)
    c = cos(pi/L)
    F = (1 + c) / 2
    near(plus @ (target @ target.T) @ plus, F)
    near(td(target.T @ target, outer(r)), sqrt(1 - c*c) / 2)
    near(td(outer(target.ravel()), outer(start.ravel())), sqrt(1 - F*F))
    for f in [np.cos(angles), np.sin(angles)]:
        branch = f[:, None] * target
        norm = np.linalg.norm(branch)
        if norm < 1e-14:
            continue
        u = f / np.linalg.norm(f)
        turn = np.array([[1., -1.], [1., 1.]]) / sqrt(2)
        turn = turn @ np.array([[u[0], u[1]], [-u[1], u[0]]])
        near(turn.T @ turn, np.eye(2))
        # Apply a block rotation to |0,m>, |1,m-1>.
        out = np.zeros_like(branch)
        out[0, m], out[1, m-1] = turn @ np.vstack([branch[0, m], branch[1, m-1]]) / norm
        near(out, target)
    return F


def edge_checks(rng):
    tested = 0
    for L in [1, 2, 3, 4, 5, 8, 16, 64]:
        c = cos(pi/L) if L >= 2 else 0
        for i in range(450):
            # One consecutive reference run. Include rare occupations
            # as well as near-saturation of the sine-profile bound.
            r = np.exp(rng.uniform(-10, 0, L+1))
            p = np.r_[0., rng.beta(0.4, 0.4, L-1), 1.]
            if i % 3 == 0 and L >= 2:
                r = np.sin(np.arange(L+1)*pi/L) + 1e-5*r
                p[1:-1] = .5 + 1e-4*(p[1:-1]-.5)
            if i % 5 == 0 and L >= 2:
                p[1:-1] *= .025
            r /= np.linalg.norm(r)
            w = r[:-1]*r[1:]
            z = 2*np.sqrt((1-p[:-1])*p[1:])
            delta = abs(np.diff(p))
            T = w @ delta
            excess = max(w @ z - c, 0)
            assert excess <= 2*sqrt(T) + 1e-12
            if L >= 3:
                assert excess <= 8*sqrt(2)*T + 1e-12
            for e0, e1 in [(1., 0.), (.6, .53), tuple(rng.random(2))]:
                q = (1-p)*e0 + p*e1
                # Half the squared Hellinger vector distance = 1 - affinity.
                loss = w @ (np.diff(np.sqrt(q))**2 + np.diff(np.sqrt(1-q))**2) / 2
                d = abs(e0-e1)
                assert d*T <= sqrt(2*loss) + 1e-12
                assert d*d*excess**4 <= 32*loss + 1e-12
                if L >= 3:
                    assert d*d*excess**2 <= 256*loss + 1e-12
                if d == 1:
                    assert excess**2 <= 8*loss + 1e-12
                tested += 1
    return tested


def covariance_checks(rng):
    count = 0
    for _ in range(400):
        L = int(rng.integers(2, 9))
        H = np.arange(3)
        G = H[:, None] + np.arange(L)
        E = np.cos(.68 * H)**2
        h, b = np.ptp(E), np.ptp(G)
        goal = rng.normal(size=3) + 1j*rng.normal(size=3)
        goal /= np.linalg.norm(goal)
        p = abs(goal)**2
        C = abs(p @ (H*E) - (p @ H)*(p @ E))
        ref = rng.normal(size=L) + 1j*rng.normal(size=L)
        ref /= np.linalg.norm(ref)
        product = np.outer(goal, ref)
        sizes = rng.dirichlet(np.ones(3))
        actual = np.zeros((3*L, 3*L), complex)
        avg_loss, error = 0., 0.
        strength = 10**rng.uniform(-7, -0.3)
        for weight in sizes:
            noise = rng.normal(size=(3,L)) + 1j*rng.normal(size=(3,L))
            z = product + strength * noise
            z /= np.linalg.norm(z)
            actual += weight * outer(z.ravel())
            error += weight * np.linalg.norm(z-np.outer(goal, goal.conj() @ z))**2
            r = abs(z)**2
            def var(x):
                return (x * G**2).sum() - (x * G).sum()**2
            loss = var(r)
            for e in [E, 1-E]:
                u = r*e[:,None]
                loss -= u.sum()*var(u/u.sum())
            avg_loss += weight * loss
        D = td(actual, outer(product.ravel()))
        for eta in [sqrt(error), 2*D]:
            assert avg_loss + 2e-12 >= 4*max(C-h*b*eta, 0)**2
        count += 1
    return count


def main():
    for n in [1, 2, 3, 4, 8, 16, 32]:
        exact(n)
        three_levels(n)
    print("Exact binomial extractions for 1, 2, 3, 4, 8, 16 and 32 rounds passed.")
    print("Three-level double-zero test and two-unit extractions passed.")
    for L in [2, 3, 4, 8, 16, 64]:
        for angles in [[0., pi/2], [.29, .31], [.4, 2.4]]:
            F = correlated(L, np.array(angles))
        print(f"{L:2d} levels   indefinite fidelity {F:.9f}")
    c = cos(pi/8)
    limit = 8/(2*.99-1-c)**2
    print(f"8 levels   projective port   mean entry fidelity 0.99   at most {int(limit)} rounds")
    rng = np.random.default_rng(117)
    print(edge_checks(rng), "adjacent-energy bound checks passed.")
    print(covariance_checks(rng), "ensemble covariance checks passed.")


if __name__ == "__main__":
    main()

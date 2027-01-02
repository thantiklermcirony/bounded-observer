"""Finite two-particle ring in R556. Run python pair.py, optionally --details.

Independent two-gap implementation of the unmarked smooth-time model in the
join-scout note "Does pull hold it?". Requires only NumPy and SciPy.
"""
import argparse
from collections import Counter
from math import acosh, exp, expm1, hypot, sin, sinh, sqrt

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply


CAPS = (90, 110)
START, TIMES = 35, (20, 40, 60)
HOP, MAKE = 1., .5
PULLS = (("linear", 3.), ("log", 7.), ("falling", 14.))


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def potential(kind, d):
    if kind == "linear":
        return d.astype(float)
    if kind == "log":
        return np.log1p(d)
    if kind == "falling":
        return -1. / (1 + d)
    raise ValueError(kind)


def destinations(x, y, cap):
    """Count physical moves before identifying interchanged gap pairs."""
    hops, makes = Counter(), Counter()
    for gap, other in ((x, y), (y, x)):
        if gap > 1:
            # Either endpoint of this gap can step inward.
            hops[tuple(sorted((gap - 1, other + 1)))] += 2
        if gap == 1 and x + y < cap:
            makes[tuple(sorted((2, other)))] += 1
        if gap == 2:
            makes[tuple(sorted((1, other)))] += 1
    return hops, makes


def symmetric_counts(gaps, counts):
    """Use the geometric mean of the two directed counts, including loops."""
    index = {state: i for i, state in enumerate(gaps)}
    rows, cols, values = [], [], []
    for source, out in counts.items():
        for target, ways in out.items():
            back = counts[target][source]
            require(back > 0, "irreversible link")
            rows.append(index[source])
            cols.append(index[target])
            values.append(sqrt(ways * back))
    return coo_matrix((values, (rows, cols)), shape=(len(gaps),) * 2).tocsr()


class Ring:
    def __init__(self, cap):
        self.cap = cap
        self.gaps = [(d, v - d) for v in range(2, cap + 1)
                     for d in range(1, v // 2 + 1)]
        self.d, other = np.array(self.gaps).T
        self.v = self.d + other
        hops, makes = {}, {}
        for s in self.gaps:
            hops[s], makes[s] = destinations(*s, cap)
        self.hops = symmetric_counts(self.gaps, hops)
        self.makes = symmetric_counts(self.gaps, makes)
        require(len(self.gaps) == cap * cap // 4, "dimension")
        require((self.hops - self.hops.T).nnz == 0 and
                (self.makes - self.makes.T).nnz == 0, "asymmetry")

    def hamiltonian(self, kind, g, hop=HOP, make=MAKE, price=0.):
        diagonal = g * potential(kind, self.d) + price * self.v
        return (hop * self.hops + make * self.makes + diags(diagonal)).tocsr()

    def start(self, length):
        psi = np.zeros(len(self.gaps), dtype=complex)
        psi[self.gaps.index((1, length - 1))] = 1
        return psi

    def check_links(self):
        idx = self.gaps.index
        # A physical hop can return to the same unordered gap pair.
        require(self.hops[idx((1, 2)), idx((1, 2))] == 2, "lost self-loop")
        require(self.hops[idx((2, 2)), idx((1, 3))] == sqrt(8), "equal gaps")
        require(self.makes[idx((1, 1)), idx((1, 2))] == sqrt(2), "smallest size")
        # Above size 4, links changing size are disjoint pairs of weight 1.
        u, w = self.makes.nonzero()
        mask = np.maximum(self.v[u], self.v[w]) >= 5
        links = [(self.gaps[i], self.gaps[j], self.makes[i, j])
                 for i, j in zip(u[mask], w[mask]) if self.v[i] < self.v[j]]
        expected = [((1, v - 1), (2, v - 1), 1.) for v in range(4, self.cap)]
        require(sorted(links) == expected, "size-changing links")


def evolve(matrix, initial, times=TIMES):
    step = times[0]
    require(all(t == (i + 1) * step for i, t in enumerate(times)), "time grid")
    return expm_multiply(-1j * matrix, initial, start=0, stop=times[-1],
                         num=len(times) + 1, endpoint=True)[1:]


def cap_bound(cap, time):
    """Exact-arithmetic state error bound. Assumes cap - START > MAKE * time."""
    distance = cap - START
    alpha = acosh(distance / (MAKE * time))
    return exp(-alpha * distance) * expm1(MAKE * time * sinh(alpha)) / sinh(alpha)


def ground(k, diagonal, make=MAKE):
    a = 2 * HOP
    r = abs(a + make * np.exp(-1j * k))
    links = np.full(len(diagonal) - 1, -a)
    links[0] = -r
    e, u = eigh_tridiagonal(diagonal, links, select="i", select_range=(0, 0))
    return e[0], 2 * a * make * sin(k) * u[0, 0] * u[1, 0] / r


def slopes(details):
    worst, cutoff, minimum = 0., 0., float("inf")
    for kind, g in PULLS:
        diagonal = g * potential(kind, np.arange(1, 181))
        for k in np.linspace(.2, 2.9, 17):
            e, velocity = ground(k, diagonal)
            e2, velocity2 = ground(k, diagonal[:90])
            delta = 1e-4
            fd = (ground(k + delta, diagonal)[0] -
                  ground(k - delta, diagonal)[0]) / (2 * delta)
            worst = max(worst, abs(velocity - fd))
            cutoff = max(cutoff, abs(e - e2), abs(velocity - velocity2))
            minimum = min(minimum, velocity)
            require(velocity > 0 and abs(velocity - fd) < 1e-7, "slope")
            require(abs(e - e2) < 1e-9 and abs(velocity - velocity2) < 1e-9,
                    "fibre cutoff")
            if kind == "falling":
                require(e < -4 * HOP, "falling level reached free continuum")
    k, make, a = .45, 1.25, 2 * HOP
    r = abs(a + make * np.exp(-1j * k))
    z = a / sqrt(r*r - a*a)
    error = abs(ground(k, np.zeros(180), make)[0] + a * (z + 1/z))
    require(0 < z < 1 and error < 1e-10, "zero-pull energy")
    print(f"51 slopes positive, minimum sampled slope {minimum:.6f}")
    print("Central differences within 1e-7. Fibre cuts 90/180 agree within 1e-9.")
    print("Zero-pull bound level agrees with closed form within 1e-10.")
    if details:
        print(f"max slope error {worst:.3g}, cut change {cutoff:.3g}, "
              f"zero-pull energy error {error:.3g}")


def controls():
    small = Ring(12)
    h = small.hamiltonian("falling", 14.)
    psi = small.start(6)
    e, q = np.linalg.eigh(h.toarray())
    dense = q @ (np.exp(-1j * e * 3.) * (q.T @ psi))
    sparse = evolve(h, psi, (3,))[0]
    require(np.linalg.norm(dense - sparse) < 1e-10, "dense comparison")
    print("Cap 12, t=3: dense and sparse state vectors agree within 1e-10.")

    ring = Ring(CAPS[0])
    h = ring.hamiltonian("falling", 14., hop=0.)
    # At zero hopping the start belongs to a two-state system.
    omega = hypot(MAKE, (14./2 - 14./3) / 2)
    for t, psi in zip(TIMES, evolve(h, ring.start(START))):
        exact = (MAKE * sin(omega * t) / omega) ** 2
        p = np.abs(psi) ** 2
        require(abs(p[ring.v == START + 1].sum() - exact) < 1e-10, "two levels")
        require(p[~np.isin(ring.v, [START, START + 1])].sum() < 1e-20, "leak")
    print("Zero hop: only V=35,36 occupied, two-level probability error < 1e-10.")


def transport(details):
    rings = [Ring(cap) for cap in CAPS]
    for ring in rings:
        ring.check_links()
        print(f"Cap {ring.cap}, {len(ring.gaps)} states, "
              f"cap error bound through t=60 about {cap_bound(ring.cap, 60):.4g}")
    print("Joint probability for V >= 35 + t/10 and d <= 4")
    print("pull       g    t    cap 90      cap 110")
    errors = np.zeros(5)
    for kind, g in PULLS:
        results, joint = [], []
        for ring in rings:
            h = ring.hamiltonian(kind, g)
            initial = ring.start(START)
            energy = np.vdot(initial, h @ initial).real
            states = evolve(h, initial)
            require(np.isfinite(states).all(), "nonfinite state")
            results.append(states)
            shares = []
            for t, psi in zip(TIMES, states):
                p = np.abs(psi) ** 2
                shares.append(p[(10 * (ring.v - START) >= t) & (ring.d <= 4)].sum())
                errors[0] = max(errors[0], abs(p.sum() - 1))
                errors[1] = max(errors[1], abs(np.vdot(psi, h @ psi) - energy))
                errors[2] = max(errors[2], p[ring.v >= ring.cap - 2].sum())
            joint.append(shares)
        for i, t in enumerate(TIMES):
            small, large = results[0][i], results[1][i]
            padded = np.pad(small, (0, len(large) - len(small)))
            errors[3] = max(errors[3], np.linalg.norm(padded - large))
            errors[4] = max(errors[4], abs(joint[0][i] - joint[1][i]))
            print(f"{kind:8s} {g:4.1f} {t:4d}    {joint[0][i]:.8f}  {joint[1][i]:.8f}")
    labels = ("normalization error", "energy error", "top-three probability",
              "state distance between caps", "joint change between caps")
    for label, err, tol in zip(labels, errors, (1e-8, 1e-7, 1e-12, 1e-8, 1e-8)):
        require(err < tol, f"{label} = {err}")
        print(f"Max {label} < {tol:g}" + (f" (observed {err:.3g})" if details else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true", help="show floating-point residuals")
    args = parser.parse_args()
    np.random.seed(556)  # May be used in sparse one-norm estimation.
    slopes(args.details)
    controls()
    transport(args.details)

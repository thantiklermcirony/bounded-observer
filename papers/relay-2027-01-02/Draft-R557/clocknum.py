"""A time-independent clock and reversible contact detector on the R556 ring.

Run python clocknum.py with pair.py alongside it. Uses NumPy and SciPy.
"""
import os

if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[key] = "1"

import argparse
from math import acosh, ceil, cos, exp, log, pi, sin, sinh, sqrt

import numpy as np
from scipy import sparse as sp
from scipy.special import gammaln, jv, xlogy

from pair import Ring, require


G = pi / 40
TIMES = (10, 14, 20, 30, 40)
STARTS = (35, 36)
TOL = 2.e-15


def chain(n):
    """Symmetric sector of n equal flips, and just its central edge."""
    if n < 1 or n % 2 != 1:
        raise ValueError("Use a positive odd number of flips.")
    j = np.arange(n)
    links = G * np.sqrt((j+1) * (n-j))
    central = links * (j == n//2)
    return tuple(sp.diags([v, v], (-1, 1), format="csr")
                 for v in (links, central))


def free_clock(n, t):
    """Exact amplitude formula, including the sign of cos(gt) on the return."""
    j = np.arange(n + 1)
    c, s = cos(G*t), sin(G*t)
    logmag = ((gammaln(n+1) - gammaln(n+1-j) - gammaln(j+1)) / 2
              + xlogy(n-j, abs(c)) + xlogy(j, abs(s)))
    phase = np.array([1, -1j, -1, 1j])[j % 4]
    return np.exp(logmag) * np.sign(c)**(n-j) * np.sign(s)**j * phase


def minus_gauge(h, z, n):
    """Conjugate by Z on the right, removing Z from the middle edge."""
    clock, _ = chain(n)
    zk = sp.diags(z)
    eye = sp.eye((n+1)//2)
    diagonal = sp.block_diag((sp.kron(eye, h, format="csr"),
                              sp.kron(eye, zk @ h @ zk, format="csr")),
                             format="csr")
    return diagonal + sp.kron(clock, sp.eye(len(z)), format="csr")


def degree(x):
    """Bound the absolute omitted Chebyshev series by TOL in exact arithmetic."""
    first = ceil(x) + 1
    while True:
        eta = acosh(first / x)
        if log(2 / (1-exp(-eta))) + x*sinh(eta) - first*eta <= log(TOL):
            return first - 1
        first += 1


def propagate(generator, initial, width, times):
    """Apply exp(-itK) to one real vector, sharing one recurrence over times."""
    coords = np.asarray(times, dtype=float) * width
    orders = [degree(x) if x > 0 else 0 for x in coords]
    terms = np.arange(max(orders) + 1)
    coeff = jv(terms[:, None], coords[None, :])
    coeff[1:] *= 2
    coeff[terms % 4 >= 2] *= -1
    out = [np.zeros((2, len(initial))) for _ in times]
    a, b = np.zeros_like(initial), initial
    for k, row in enumerate(coeff):
        for dst, scale, last in zip(out, row, orders):
            if k <= last:
                dst[k % 2] += scale * b
        if k < len(coeff) - 1:
            c = generator @ b
            c *= (2 if k else 1) / width
            c -= a
            a, b = b, c
    return [real - 1j * imag for real, imag in out]


def sectors(ring, make, n, lengths, times):
    """Return one preparation at a time. Sector states have norm one."""
    h = ring.hamiltonian("linear", 0., hop=1., make=make, price=0.)
    z = np.where(ring.d == 1, -1., 1.)
    minus = minus_gauge(h, z, n)
    width = 4 + 2*abs(make)
    mid = (n+1)//2
    for length in lengths:
        start = ring.start(length).real.copy()
        initial = np.zeros(minus.shape[0])
        initial[:len(start)] = start
        system = propagate(h, start, width, times)
        packet = propagate(minus, initial, width + G*n, times)
        for t, u, v in zip(times, system, packet):
            plus = np.outer(free_clock(n, t), u)
            physical = v.reshape(n+1, -1)
            physical[mid:] *= z
            yield length, t, plus, physical, u


def probabilities(plus, minus):
    """Row 0 left, row 1 ready. Column 0 blank, column 1 flagged."""
    mid = len(plus)//2
    out = np.empty((2, 2))
    for i, vector in enumerate((plus + minus, plus - minus)):
        out[:, i] = (np.abs(vector.reshape(2, -1))**2).sum(axis=1) / 4
    require(abs(out.sum() - 1) < 1e-10, "probability normalization")
    require(abs(np.vdot(plus, plus).real - 1) < 1e-10 and
            abs(np.vdot(minus, minus).real - 1) < 1e-10, "sector normalization")
    return out


def evaluate(cap, make, n, lengths=STARTS, times=TIMES):
    ring = Ring(cap)
    ring.check_links()
    result = {}
    for length, t, a, b, u in sectors(ring, make, n, lengths, times):
        p = probabilities(a, b)
        free = (abs(u[ring.d == 1])**2).sum()
        result[length, t] = (p, free)
    return result


def direct_test():
    """Small dense reference in physical memory coordinates, no gauge."""
    n, make = 3, .5
    ring = Ring(8)
    h = ring.hamiltonian("linear", 0., make=make).toarray()
    p = np.diag((ring.d == 1).astype(float))
    swap = np.array([[0., 1.], [1., 0.]])
    gate = np.eye(2*len(h)) + np.kron(p, swap - np.eye(2))
    clock, bridge = chain(n)
    direct = (np.kron(np.eye(n+1), np.kron(h, np.eye(2)))
              + np.kron((clock-bridge).toarray(), np.eye(2*len(h)))
              + np.kron(bridge.toarray(), gate))
    e, q = np.linalg.eigh(direct)
    times = (1, *TIMES)
    worst = 0.
    for length, t, a, b, _ in sectors(ring, make, n, (5, 6), times):
        start = np.kron(np.eye(n+1)[0], np.kron(ring.start(length), [1., 0.]))
        ref = q @ (np.exp(-1j*t*e) * (q.T @ start))
        actual = np.stack((a + b, a - b), axis=-1).ravel() / 2
        error = np.linalg.norm(ref - actual)
        require(error < 1e-10, "direct memory comparison")
        worst = max(worst, error)
    return worst


def print_pair(n, make, t, pair):
    """Display marginal and joint probabilities, retaining every trial."""
    cells = []
    for p in pair:
        cells.extend([p[1].sum(), p[:, 1].sum(), p[1, 1]])
    print(f"{n:3d} {make:.2f} {t:2d} " + " ".join(f"{x:.8f}" for x in cells))


def window_estimate(eta):
    """Conditional bound for joint or ready change in five time units, N=511."""
    tau, d, t = G * 256, 235, 5
    alpha = acosh(d / (2*tau*t))
    leak = exp(-d*alpha + 2*tau*t*sinh(alpha))
    return tau*t*(eta + leak)**2


def longer_run():
    """Larger clocks. Keep two reading times and release each start in turn."""
    ring = Ring(60)
    ring.check_links()
    eta_max = 0.
    for n, make in ((255, .50), (511, .45), (511, .50), (511, .55)):
        readings = {}
        for length, t, a, b, _ in sectors(ring, make, n, STARTS, (14, 20)):
            p = probabilities(a, b)
            readings[length, t] = p
            if n == 511 and t == 20:
                # Omit j in 0..20 and 491..511. Orthogonality of the two
                # memory sectors gives the average of their squared norms.
                eta = sqrt(sum(np.vdot(s[21:-21], s[21:-21]).real
                               for s in (a, b)) / 2)
                eta_max = max(eta_max, eta)
                require(eta < 5e-6, "clock interior norm")
            del a, b
        for t in (14, 20):
            print_pair(n, make, t, [readings[l, t] for l in STARTS])
    print(f"N=511: largest sampled interior norm at t=20 is {eta_max:.4g}.")
    print("If the norm is <= 1e-5, the change in ready or joint probability")
    print(f"throughout [15,25] from t=20 is at most {window_estimate(1e-5):.2g}.")


def main(extended):
    direct_test()
    print("Dense physical memory vs gauged sectors, 12 states within 1e-10.")
    print("Cap 60, zero potential and price, hop 1, clock g=pi/40.")
    print("  N m     t ready35    flag35     joint35    ready36    flag36     joint36")
    for n in (1, 7, 31, 63, 127):
        readings = evaluate(60, .5, n)
        for t in TIMES:
            print_pair(n, .5, t, [readings[l, t][0] for l in STARTS])
    if extended:
        longer_run()
    free = [readings[l, 10][1] for l in STARTS]
    print("Free contact at t=10 for m=0.50:", *(f"{x:.8f}" for x in free))
    print("All sector norms squared and total probabilities within 1e-10 of one.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true",
                        help="add N=255 and N=511 at t=14 and 20")
    main(parser.parse_args().extended)

"""One marker, one uniform open path and the R557 contact gate.

Run python marker.py with pair.py in the same folder. Requires NumPy and SciPy.
"""
import os

if __name__ == "__main__":
    for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
                 "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[name] = "1"

import argparse
from dataclasses import dataclass
from math import acosh, ceil, exp, lgamma, log, sinh

import numpy as np
from scipy import sparse as sp
from scipy.fft import dst
from scipy.special import jv, roots_legendre

from pair import Ring, require


@dataclass(frozen=True)
class Marker:
    half: int
    hop: float
    sigma: float
    focus: float = 9.965
    extent: int = 24

    def evolve_free(self, vector, t):
        """Open path diagonalized by the orthogonal sine transform."""
        k = np.arange(1, len(vector) + 1) * (np.pi / (len(vector) + 1))
        energies = 2*self.hop*np.cos(k)
        spectrum = dst(vector, type=1, norm="ortho")
        return dst(np.exp(-1j*t*energies) * spectrum, type=1, norm="ortho")

    def weights(self):
        """Design the initial ket by back propagation on the free path."""
        j = np.arange(2*self.half)
        phase = np.array([1., -1j, -1., 1j])[j % 4]
        target = phase * np.exp(-((j-self.half+.5)/(2*self.sigma))**2)
        start = self.evolve_free(target / np.linalg.norm(target), -self.focus)
        envelope = start * phase.conj()
        require(np.max(abs(envelope.imag)) < 1e-10, "envelope phase")
        return np.rint(1000*envelope[:min(self.half, self.extent)].real).astype(int)

    def prepare(self):
        """Only the following short vector, at the left end, is prepared."""
        w = self.weights()
        packet = np.zeros(2*self.half, dtype=complex)
        phase = np.array([1., -1j, -1., 1j])[np.arange(len(w)) % 4]
        packet[:len(w)] = w * phase
        return packet / np.linalg.norm(packet)

    def matrix(self):
        links = np.full(2*self.half-1, self.hop)
        return sp.diags((links, links), (-1, 1), format="csr")


def order(x):
    """Choose the first omitted order from a Chebyshev-Bessel tail bound."""
    if x == 0:
        return 1
    k = ceil(x) + 1
    while True:
        eta = acosh(k / x)
        if log(2 / (1-exp(-eta))) + x*sinh(eta) - k*eta <= log(2e-15):
            return k
        k += 1


def coefficients(k, scaled):
    coeff = jv(k[:, None], scaled[None, :]) * np.array([1., -1j, -1., 1j])[k % 4, None]
    coeff[1:] *= 2
    return coeff


def evolve(matrix, start, width, times, monitor=None):
    """One Chebyshev recurrence for all requested snapshots."""
    scaled = width * np.asarray(times)
    stops = [order(x) for x in scaled]
    k = np.arange(max(stops))
    coeff = coefficients(k, scaled)
    bridge = None if monitor is None else np.empty((len(k), len(start[monitor])), complex)
    out = [np.zeros_like(start) for _ in times]
    a, b = np.zeros_like(start), start
    matrix = matrix.astype(complex)
    for n, row in enumerate(coeff):
        if bridge is not None:
            bridge[n] = b[monitor]
        for destination, scale, stop in zip(out, row, stops):
            if n < stop:
                destination += scale * b
        if n + 1 < len(coeff):
            c = matrix @ b
            c *= (2 if n else 1) / width
            c -= a
            a, b = b, c
    return out, bridge


def activity(marker, width, bridge):
    """Estimate total variation on each five-unit window from gate occupancy."""
    nodes, weights = roots_legendre(128)
    times = (np.array([17.5, 22.5])[:, None] + 2.5*nodes).ravel()
    # Uniform truncation for bridge amplitudes, and a positive quadrature
    # rule exact on degree 255. The ideal quadrature error is negligible.
    require(len(bridge) >= order(25*width), "need t=25 in time grid")
    log_err = log(10 * marker.hop) + 256 * log(5 * width) - lgamma(257)
    require(log_err < log(1e-14), "quadrature resolution")
    central = coefficients(np.arange(len(bridge)), width*times).T @ bridge
    negative = np.sum(np.abs(central)**2, axis=1)
    start = marker.prepare()
    link = slice(marker.half-1, marker.half+1)
    positive = np.array([np.linalg.norm(marker.evolve_free(start, t)[link])**2
                         for t in times])
    return marker.hop * 2.5 * (((negative+positive) / 2).reshape(2, -1) @ weights)


def sectors(marker, make, ring, lengths, times, monitor=False):
    """X eigenstates of the memory, undoing the sign gauge before readout."""
    h = ring.hamiltonian("linear", 0., hop=1., make=make, price=0.)
    width = 4 + 2*abs(make)
    z = np.where(ring.d == 1, -1., 1.)
    zk = sp.diags(z)
    half = marker.half
    eye = sp.eye(half)
    blocks = sp.block_diag((sp.kron(eye, h, format="csr"),
                            sp.kron(eye, zk @ h @ zk, format="csr")), format="csr")
    minus = blocks + sp.kron(marker.matrix(), sp.eye(len(z)), format="csr")
    del blocks
    start = marker.prepare()
    clocks = [marker.evolve_free(start, t) for t in times]
    across = slice((half-1)*len(z), (half+1)*len(z)) if monitor else None
    total = width + 2*marker.hop
    for length in lengths:
        adjacent = ring.start(length)
        systems, _ = evolve(h, adjacent, width, times)
        packets, bridge = evolve(minus, np.kron(start, adjacent), total, times, across)
        guard = activity(marker, total, bridge) if monitor else None
        del bridge
        for t, u, v, clock in zip(times, systems, packets, clocks):
            plus = np.outer(clock, u)
            physical = v.reshape(2*half, -1)
            physical[half:] *= z
            yield length, t, plus, physical, guard
        del packets


def readings(marker, make=.5, cap=60, lengths=(35, 36), times=(15, 20, 25)):
    result, drift = {}, {}
    ring = Ring(cap)
    ring.check_links()
    for length, t, a, b, guard in sectors(marker, make, ring, lengths, times, True):
        p = np.array([(np.abs(v.reshape(2, -1))**2).sum(axis=1) / 4
                      for v in (a+b, a-b)])
        require(abs(p.sum()-1.) < 1e-10, "normalization")
        require(abs(np.vdot(a, a).real-1) < 1e-10 and
                abs(np.vdot(b, b).real-1) < 1e-10, "sector norm")
        result[length, t] = p
        drift[length] = guard
    return result, drift


def direct_test():
    """Small independent dense Hamiltonian in the physical memory basis."""
    marker = Marker(5, 4., 1.5)
    ring = Ring(8)
    h = ring.hamiltonian("linear", 0., make=.5).toarray()
    p = np.diag((ring.d == 1).astype(float))
    swap = np.array([[0., 1.], [1., 0.]])
    gate = np.eye(2*len(h)) + np.kron(p, swap - np.eye(2))
    k = np.kron(np.eye(2*marker.half), np.kron(h, np.eye(2)))
    dim = 2*len(h)
    for j in range(1, 2*marker.half):
        left, right = slice((j-1)*dim, j*dim), slice(j*dim, (j+1)*dim)
        k[right, left] = k[left, right] = marker.hop * (
            gate if j == marker.half else np.eye(dim))
    e, q = np.linalg.eigh(k)
    worst = 0.
    for length, t, a, b, _ in sectors(marker, .5, ring, (5, 6), (1, 10, 15, 20, 25)):
        initial = np.kron(marker.prepare(), np.kron(ring.start(length), [1., 0.]))
        exact = q @ (np.exp(-1j*t*e) * (q.T @ initial))
        actual = np.stack((a+b, a-b), axis=-1).ravel() / 2
        err = np.linalg.norm(exact - actual)
        require(err < 1e-10, "physical-basis comparison")
        worst = max(worst, err)
    return worst


def range_estimate(result, drift, length):
    """Each interior value can be compared with both endpoint values."""
    bounds = []
    for start, variation in zip((15, 20), drift[length]):
        x, y = (result[length, t][1, 1] for t in (start, start + 5))
        require(abs(x-y) <= variation + 1e-10, "current comparison")
        bounds.append(((x+y-variation)/2, (x+y+variation)/2))
    return min(x for x, y in bounds), max(y for x, y in bounds)


def report(marker, make, cap=60):
    result, drift = readings(marker, make, cap)
    print(f"Path {2*marker.half}, J={marker.hop:g}, sigma={marker.sigma:g}, "
          f"focus={marker.focus:g}, m={make:.2f}, cap={cap}")
    print(" t   ready35    flag35     joint35    ready36    flag36     joint36")
    for t in (15, 20, 25):
        row = []
        for length in (35, 36):
            p = result[length, t]
            row.extend((p[:, 1].sum(), p[1].sum(), p[1, 1]))
        print(f"{t:2d}   " + " ".join(f"{x:.8f}" for x in row))
    for length in (35, 36):
        print(f"L={length}, central activity " +
              " ".join(f"{x:.8f}" for x in drift[length]))
    high = range_estimate(result, drift, 35)[1]
    low = range_estimate(result, drift, 36)[0]
    print(f"Window estimates: upper for 35 {high:.8f}, lower for 36 {low:.8f}")
    return high, low


def main(extended):
    direct_test()
    print("Ten dense physical-memory comparisons within 1e-10 in state norm.")
    slow = Marker(51, 3., 1.125)
    chosen = Marker(68, 4., 1.5)
    print("Slow launch:", *slow.weights())
    print("Main launch:", *chosen.weights())
    report(slow, .5)
    for make in (.50, .45, .55):
        high, low = report(chosen, make)
        require(high < .20 and low > .30, "window margin")
    if extended:
        report(chosen, .50, cap=72)
    print("Every sector norm squared and total probability agreed with 1 within 1e-10.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="add a nominal cap 72 run")
    main(parser.parse_args().extended)

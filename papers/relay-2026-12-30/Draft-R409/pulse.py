"""Visible-only hiding on the R408 device. Deterministic synthetic checks.

Python 3.11, NumPy and the sibling R408 device.py. Apply the conjugated
autonomous propagator in factored form, including between interventions.
The full 28,720 by 28,720 Hamiltonian is never allocated.
"""
from math import pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np


N = 180
P = pi
A, B = 172, 173
STEP = P/N
TOL = 2e-10
I = np.eye(2)
GROUND = np.diag([1., 0.])
UNITS = np.eye(4).reshape(4, 2, 2)


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=0., atol=TOL)


def device():
    # The research tree and a pair of extracted release folders.
    root = Path(__file__).resolve().parent.parent
    choices = [root/"Draft-R408", root/"R408", root.parent/"outputs"/"Draft-R408"]
    return run_path(str(next(d/"device.py" for d in choices if (d/"device.py").is_file())))


class Pulses:
    def __init__(self, model):
        H, self.launch = model["hamiltonian"](return_matrices=True)
        self.energy, self.eigen = np.linalg.eigh(H)
        # Compress the uniform product by total energy. A grid vector is
        # indexed by its absolute time in the free clock orbit.
        single = np.ones(N)/N
        self.coeff = np.sqrt(np.convolve(single, single))
        self.freq = (2*pi/P)*np.arange(2*N-1)
        self.grid = np.array([self.clock(j*STEP) for j in range(N)])
        check(self.grid.conj() @ self.grid.T, np.eye(N))
        self.reverse = self.target(B*STEP).conj().T
        check(self.reverse.conj().T @ self.reverse, np.eye(40))
        check(np.ptp(self.energy)+np.ptp(self.freq), 807.)

    def clock(self, t):
        return self.coeff*np.exp(-1j*self.freq*t)

    def overlaps(self, t):
        return np.abs(self.grid.conj() @ self.clock(t))

    def target(self, t):
        return (self.eigen*np.exp(-1j*t*self.energy)) @ self.eigen.conj().T

    def control(self, y, dagger=False):
        # y has axes (clock, target, blank, external). The target consists
        # of (old clock, visible qubit, old flag). External labels are inert.
        p = self.grid[[A, B]]
        a, b = np.einsum("lc,cdbr->ldbr", p.conj(), y)
        swapped = a.reshape(4, 2, 5, 2, -1).swapaxes(1, 3).reshape(a.shape)
        gate = self.reverse.conj().T if dagger else self.reverse
        undone = np.einsum("ij,jbr->ibr", gate, b)
        return y+np.einsum("lc,ldbr->cdbr", p, np.stack([swapped-a, undone-b]))

    def evolve(self, y, dt, modified):
        # V exp(-i dt (Gclock + Htarget)) V^dagger for each interval.
        if modified:
            y = self.control(y, dagger=True)
        y = np.einsum("ij,cjbr->cibr", self.target(dt), y)
        y *= np.exp(-1j*dt*self.freq)[:, None, None, None]
        return self.control(y) if modified else y

    def free_columns(self, t):
        # The extra blank starts in |0>. External index labels input columns.
        return np.einsum("c,di,b->cdbi", self.clock(t), self.target(t) @ self.launch, I[0])


def grid_test(m, model):
    initial = m.free_columns(0.)
    check(m.control(initial, dagger=True), initial)
    check(model["KNOTS"], STEP*np.array([171., 174., 177., 180.]))
    for j in range(N+1):
        t = j*STEP
        # Use the fixed launch above to simplify uninterrupted evolution.
        y = m.control(m.free_columns(t))
        if j in (A, B, 171, 174, 177, 180):
            check(m.evolve(initial, t, True), y)
        k = y.reshape(-1, 2, 10, 2).transpose(0, 2, 1, 3).reshape(-1, 2, 2)
        images = np.einsum("eoi,epj->ijop", k, k.conj()).reshape(4, 2, 2)
        if j == A:
            expected = [np.trace(u)*GROUND for u in UNITS]
        elif j == B:
            expected = UNITS
        else:
            expected = [model["channel"](t, u) for u in UNITS]
        check(images, expected)
    print("R408 width 91, modified width 807, 359 new clock levels and one blank qubit.")
    print("181 grid times, 724 matrix units. All four original knots agree.")
    print("Uninterrupted channels at ticks 172 and 173 give a pure reset and identity.")


def overlap_test(m):
    # Independent one-clock formula. The two-clock overlap is its square.
    times = STEP*np.r_[np.arange(N+1), np.linspace(-13.34, 216.23, 291)]
    single = np.exp(-2j*pi*np.outer(times/P, np.arange(N)))/sqrt(N)
    grid = single[:N]
    amplitudes = single @ grid.conj().T
    combined = np.exp(-1j*np.outer(times, m.freq))*m.coeff @ m.grid.conj().T
    check(combined, amplitudes**2)
    check(np.abs(combined).sum(axis=1), 1.)
    print(f"{len(times)} absolute overlap sums equal one within tolerance.")


def intervene(y, gate):
    # External labels are an untouched reference and a one-bit meter.
    # The gate acts only on the visible qubit and meter.
    z = y.reshape(-1, 4, 2, 5, 2, 2, 2)
    return np.einsum("xyij,cdifbrj->cdxfbry", gate.reshape(2, 2, 2, 2), z).reshape(y.shape)


def visible(y):
    z = y.reshape(-1, 4, 2, 5, 2, 4).transpose(2, 5, 0, 1, 3, 4).reshape(8, -1)
    rho = z @ z.conj().T
    check(np.trace(rho), 1.)
    return rho


def distance(delta):
    return np.abs(np.linalg.eigvalsh(delta)).sum()/2


def protocol(m, ticks):
    # Bell input. Rotate, copy the visible Z outcome, then rotate conditional
    # on that bit. Dephasing the meter at the end gives the measured protocol
    # since the feedback preserves each meter sector.
    H = np.array([[1., 1.], [1., -1.]])/sqrt(2)
    X = I[::-1]
    gates = [np.kron(H, I), np.kron(GROUND, I)+np.kron(I-GROUND, X),
             np.kron(I, GROUND)+np.kron(H, I-GROUND)]
    bell_meter = np.kron(I, I[:1])/sqrt(2)
    original = m.free_columns(0.) @ bell_meter
    modified = original.copy()
    last = bound = 0.
    for j, t in enumerate(STEP*np.array(ticks)):
        assert t > last
        original = m.evolve(original, t-last, False)
        modified = m.evolve(modified, t-last, True)
        last = t
        bound += 4*m.overlaps(t)[[A, B]].sum()
        diff = visible(modified)-visible(original)
        coherent = distance(diff)
        measured = distance(diff*np.kron(np.ones((4, 4)), I))
        assert measured <= coherent+TOL and coherent <= bound+TOL
        if j < len(gates):
            original = intervene(original, gates[j])
            modified = intervene(modified, gates[j])
    return measured, bound


def main():
    model = device()
    m = Pulses(model)
    grid_test(m, model)
    overlap_test(m)
    check(protocol(m, [171, 174, 177, 180]), [0., 0.])
    for row in ([171.057, 174.033, 176.93, 179.71],
                [171.31, 174.47, 177.34, 179.5],
                [171.9, 173.02, 177.1, 179.2]):
        d, bound = protocol(m, row)
        assert d > 1e-10
        print(f"Off-grid measured distance {d:.8f}, overlap bound {bound:.8f}.")
    print("Four Bell-input protocols with three interventions and final readout passed.")
    print("Both coherent and measured records checked at each stage. Synthetic only.")


if __name__ == "__main__":
    main()

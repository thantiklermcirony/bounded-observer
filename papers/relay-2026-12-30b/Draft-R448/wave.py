"""R448. One uniform event, exact script average versus one static gate.

Synthetic calculations in Python 3.11 and NumPy. Rows are laboratory
amplitudes, columns are positions of a single private clock.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from math import pi
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
H = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
I = np.eye(2)
plus = np.array([1., 1.])/np.sqrt(2)
bell = np.array([1., 0., 0., 1.])/np.sqrt(2)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def step(x, w):
    """Smooth increase from zero at -w to one at +w."""
    v = (x+w)/(2*w)
    ans = np.zeros_like(v)
    ans[v >= 1] = 1.
    mask = (0 < v) & (v < 1)
    left = np.exp(-1/v[mask])
    right = np.exp(-1/(1-v[mask]))
    ans[mask] = left/(left+right)
    return ans


class Gate:
    def __init__(self, m, w, n, direction=1):
        assert m % 2 == 1 and m >= 5 and 0 < w < 1 and n >= 1
        self.x = -2+4*np.arange(m)/m
        start = ((0 <= self.x) & (self.x < 1)).astype(float)
        self.start = start/np.linalg.norm(start)
        x = self.x
        # A downward transition at zero and a periodic return at +/-2.
        profile = np.where(abs(x) <= 1, 1-step(x, w),
                           step(np.where(x < 0, x+2, x-2), w))
        self.D = np.exp(1j*pi*profile)
        self.freq = np.fft.fftfreq(m, d=4/m)
        self.shift = np.exp(2j*pi*self.freq*direction/n)

    def advance(self, state):
        # D T_(1/N) D^*. The port is the first qubit.
        one = slice(len(state)//2, None)
        state[one] *= self.D.conj()
        out = np.fft.ifft(np.fft.fft(state, axis=1)*self.shift, axis=1)
        out[one] *= self.D
        return out

    def audit(self):
        # Check signed frequencies up to the odd grid's edges directly.
        h = len(self.x)//2
        for r in (-h, -1, 0, 1, h):
            v = np.exp(.5j*pi*r*(self.x+2))
            eigenvector = np.stack([v, v*self.D])
            check(self.advance(eigenvector.copy()), self.shift[r]*eigenvector)


def uniform_paths(start, controls):
    """Small independent oracle enumerating each possible event tick."""
    n = len(controls)
    phase = np.kron(Z, np.eye(len(start)//2))
    states = np.repeat(start[:, None], n, axis=1)
    for j, U in enumerate(controls):
        states = U @ states
        states[:, j] = phase @ states[:, j]
        yield states @ states.conj().T/n


def compare(m, w, start, controls, direction=1):
    n = len(controls)
    gate = Gate(m, w, n, direction)
    gate.audit()
    state = np.outer(start, gate.start).astype(complex)
    identity = np.eye(len(start))
    phase = np.kron(Z, np.eye(len(start)//2))
    waiting = np.outer(start, start.conj())
    happened = np.zeros_like(waiting)
    peak = action = 0.
    oracle = uniform_paths(start, controls) if n <= 32 else None
    for j, U in enumerate(controls, 1):
        action += np.linalg.norm(U-identity, ord=2)
        waiting = U @ waiting @ U.conj().T
        # One fresh choice among N ticks. Contributions after j have
        # no phase yet. The event on j follows the current control.
        happened = U @ happened @ U.conj().T + phase @ waiting @ phase/n
        target = happened + (n-j)/n*waiting
        if oracle is not None:
            check(target, next(oracle))
        state = gate.advance(U @ state)
        visible = state @ state.conj().T
        assert abs(np.trace(visible)-1) < 2e-10
        dist = abs(np.linalg.eigvalsh(visible-target)).sum()/2
        peak = max(peak, dist)
    return action, peak, dist, target, visible


def slow(n, amount=.8):
    generators = [np.kron(X, I), np.kron(Y, Z), np.kron(X, X), np.kron(Z, X)]
    theta = 2*np.arcsin(amount/(2*n))
    return [np.cos(theta)*np.eye(4)-1j*np.sin(theta)*generators[(4*j)//n]
            for j in range(n)]


def convergence():
    print("Bell start, total action 0.8, maximum over all prefixes and final distance")
    print("    N     M       w     M*w      peak     final")
    errors = []
    for n, m, width in [(288, 225, 8), (288, 525, 16), (288, 1125, 32),
                        (288, 2475, 64), (288, 5625, 128), (1024, 525, 16)]:
        action, peak, last, _, _ = compare(m, 1/width, bell, slow(n))
        check(action, .8)
        print(f"{n:5d} {m:5d} {1/width:7.5f} {m/width:7.2f} {peak:9.6f} {last:9.6f}")
        errors.append(peak)
    assert errors[4] < errors[0]/5 and errors[4] < .02 and errors[5] < .1


def edges():
    # X-basis test following a single Hadamard on |0>. A flip precisely
    # at the chosen control tick acts on |+>, since the control is first.
    print("Hadamard tick, final minus probability (uniform event, finite device)")
    for n, tick in [(1, 1), (19, 1), (19, 6), (19, 19)]:
        controls = [I]*n
        controls[tick-1] = H
        _, _, _, target, actual = compare(5625, 1/128, I[0], controls)
        minus = Z @ plus
        exact = (minus @ target @ minus).real
        got = (minus @ actual @ minus).real
        check(exact, (n+1-tick)/n)
        assert abs(got-exact) < .015
        print(f"  {tick:2d}/{n:2d}  {exact:.6f}  {got:.6f}")
    for start in I:
        check(compare(225, 1/8, start, [I]*21)[1], 0.)
    print("Idle basis states unchanged at every prefix.")


def orientation():
    # A positive phase in Fourier space moves the probability packet left.
    # Reverse translation as a negative control.
    e = []
    for direction in (1, -1):
        gate = Gate(1125, 1/32, 32, direction)
        state = np.outer(plus, gate.start).astype(complex)
        for _ in range(16):
            state = gate.advance(state)
        reduced = state @ state.conj().T
        e.append(abs(np.linalg.eigvalsh(reduced-I/2)).sum()/2)
    assert e[0] < .05 and e[1] > .4
    print("Idle |+> at half time, distance to I/2, forward %.6f, reversed %.6f." % tuple(e))


def rapid():
    flip = np.kron(X, I)
    n = 1024
    action, _, dist, target, actual = compare(525, 1/16, bell, [flip]*n)
    minus = np.kron(Z, I) @ bell
    check(action, 2*n)
    check(minus @ target @ minus, 1.)
    assert dist > .9
    print(f"X at all {n} ticks, action {action:.0f}, final distance {dist:.6f}.")
    print(f"Final Bell minus probability, uniform event 1, device {(minus @ actual @ minus).real:.6f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    convergence()
    edges()
    orientation()
    rapid()

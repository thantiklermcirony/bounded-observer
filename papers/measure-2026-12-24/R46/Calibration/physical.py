"""Full Hamiltonian and retained hidden-state checks. Only NumPy required."""
from itertools import product
from math import pi, sqrt
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)
HAD = np.array([[1., 1.], [1., -1.]])/sqrt(2)
PAIR = np.kron(HAD, HAD)
G = 1/(2*sqrt(3))
T = sqrt(3)/2
RNG = np.random.default_rng(4601)


def near(a, b):
    error = np.max(np.abs(np.asarray(a)-np.asarray(b)))
    assert error < 1e-10, (error, a, b)


class Device:
    def __init__(self, sectors):
        self.z = np.array(sectors, dtype=float)
        d = self.d = 2*len(self.z)
        rotate = np.linalg.qr(RNG.normal(size=(d, d)) + 1j*RNG.normal(size=(d, d)))[0]
        raw = RNG.normal(size=(d, 3)) + 1j*RNG.normal(size=(d, 3))
        raw /= np.linalg.norm(raw)
        # Hidden purification on a three-dimensional reference, with coherences
        # between different sectors and arbitrary orientations within each.
        self.mass = (abs(raw)**2).sum(axis=1).reshape(-1, 2).sum(axis=1)
        self.rho = rotate @ raw @ raw.conj().T @ rotate.conj().T
        p = np.kron(np.diag(np.sqrt(1-self.z)/2), X)
        q = np.kron(np.diag(np.sqrt(self.z)/2), Z)
        S = rotate @ (2*(p+q)) @ rotate.conj().T
        U = rotate @ (2*(p-q)) @ rotate.conj().T
        near(S@S, np.eye(d))
        near(U@U, np.eye(d))
        H0 = (np.kron(np.kron(Z, I), S+U)+np.kron(np.kron(I, Z), S-U))/4
        field = np.kron(np.kron(X, I)-np.kron(I, X), np.eye(d))
        self.modes = [np.linalg.eigh(h) for h in (H0, H0+G*field)]
        self.basis = np.kron(PAIR, np.eye(d))

    def operators(self, duration, driven=False):
        e, v = self.modes[int(driven)]
        y = self.basis.conj().T @ v
        A = (y*np.exp(2j*pi*duration*e)) @ y[:self.d].conj().T
        # Convert tensor order ++,+-,-+,-- to ++,-+,+-,--.
        return A.reshape(4, self.d, self.d)[[0, 2, 1, 3]]

    def word(self, *operators):
        rho = self.rho
        for op in operators:
            rho = op @ rho @ op.conj().T
        return np.trace(rho).real

    def distribution(self, duration):
        return np.array([self.word(k) for k in self.operators(duration)])

    def check(self, speed):
        u = np.sin(pi*speed/2)**2
        mass, z = self.mass, self.z
        h, h2 = self.operators(speed/2), self.operators(speed)
        test = self.operators(speed*T, True)[3]
        target = self.word(test)
        expected = 4*z*(1-z)*u**3
        near(target, mass @ expected)
        inactive, a, b, double = [self.word(k) for k in h]
        near([inactive, a, b, double], [1-u, (1-mass@z)*u, (mass@z)*u, 0])
        # Direct three-record channel, keeping hidden memory after each projection.
        triple = sum(self.word(h[i], h[j], h[k]) for i, j, k in product((1, 2), repeat=3)
                     if not (i == j == k))
        near(4*triple/3, target)
        adaptive = 4*self.word(h[1], h[2])-self.word(h[2], h2[1])
        near(adaptive, target)
        opposite = lambda second: self.word(h[1], second[2])+self.word(h[2], second[1])
        near(2*opposite(h)-opposite(h2)/2, target)
        variance = mass @ (z - mass@z)**2
        near(4*a*b*(a+b)-target, 4*variance*u**3)
        if len(z) == 1:
            c = self.word(h2[1])
            r = 1-c/(4*a) if a > 1e-14 else 0
            near(4*a*r*(r-a), target)
            near(4*a*b*(a+b), target)
        # Compare joint probabilities, avoiding division on impossible records.
        near(self.word(h[1], test), mass @ ((1-z)*u*expected))
        near(self.word(h[2], test), mass @ (z*u*expected))

    def jitter(self, speeds, weights):
        assert len(self.z) == 1
        obs = np.array([[self.distribution(j*s/2) for j in [1, 2, 3]] for s in speeds])
        mean = np.einsum("i,ijk->jk", weights, obs)
        driven = weights @ [self.word(self.operators(s*T, True)[3]) for s in speeds]
        a, b = mean[0, 1:3]
        u1, u2, u3 = mean[:, 1:3].sum(axis=1)
        M = 4*a*b/u1**2 if u1 > 1e-14 else 0.
        near(M*(15*u1-6*u2+u3)/16, driven)
        return mean, driven


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    models = [[x] for x in (0., .02, .34, .5, .91, 1.)]
    models += [[0., .5, 1.], [0., 1.], [.2, .5, .8, .5]]
    models += [RNG.random(3) for _ in range(10)]
    speeds = [0., .2, .5, .75, 1., 1.5, 2., 3., 5.57, 22., 147.5]
    for model in models:
        device = Device(model)
        for s in speeds:
            device.check(s)
    print(f"{len(models)*len(speeds)} physical matrix comparisons and retained records passed.")
    print("Includes dark phases, endpoints, mixed sectors and coherent hidden preparations.")
    for _ in range(40):
        device = Device([RNG.random()])
        device.jitter(9*RNG.random(8), RNG.dirichlet(np.ones(8)))
    print("40 independently redrawn eight-speed distributions passed.")
    device = Device([.5])
    mean, low = device.jitter([.5], np.array([1.]))
    other, high = device.jitter([1., 2.], np.array([.5, .5]))
    near(mean[0], other[0])
    near([low, high], [.125, .5])
    print(f"One identical field-free distribution gives driven means {low:.6f} and {high:.6f}.")
    mean, low = device.jitter([2., 2/3], np.array([1/3, 2/3]))
    other, high = device.jitter([1/3, 1.], np.array([2/3, 1/3]))
    near(mean[:2], other[:2])
    near(high-low, 1/16)
    print(f"Two identical field-free distributions give driven means {low:.6f} and {high:.6f}.")


if __name__ == "__main__":
    main()

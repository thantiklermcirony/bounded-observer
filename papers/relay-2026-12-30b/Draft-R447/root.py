"""R447. Synthetic fixed-root checks. Python 3.11 and NumPy.

The private state has one coordinate per binary word with at most k marks.
The least significant bit is the next head. No 2**B table is needed.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import combinations
from math import ceil, comb, cos, expm1, pi, sin, sqrt
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)
F = np.kron(Z, I)
bell = np.array([1., 0., 0., 1.])/sqrt(2)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def below(x, y):
    assert x <= y + 2e-10, (x, y)


def distance(a, b):
    return abs(np.linalg.eigvalsh(a-b)).sum()/2


class Register:
    def __init__(self, B, k, L, s):
        words = [sum(1 << j for j in pos) for w in range(k+1)
                 for pos in combinations(range(B), w)]
        sizes = np.array([word.bit_count() for word in words])
        self.M = len(words)
        assert self.M == sum(comb(B, j) for j in range(k+1))
        index = {x: i for i, x in enumerate(words)}
        self.rot = np.array([index[(x >> 1) | ((x & 1) << (B-1))] for x in words])
        self.head = np.array([x & 1 for x in words], dtype=bool)
        weights = s**sizes*(1-s)**(B-sizes)
        self.keep = float(sum(comb(B, j)*s**j*(1-s)**(B-j) for j in range(k+1)))
        self.tail = max(0., 1-self.keep)
        check(weights.sum(), self.keep)
        self.start = np.sqrt(weights/self.keep)
        self.marginal = float(weights[self.head].sum()/self.keep)
        below(self.marginal, s)
        # Every orbit is a cyclic shift, with an additional sign on marked
        # heads in the port-one sector. Diagonalize each signed shift by FFT.
        seen = set()
        cycles = {}
        for start in range(self.M):
            if start in seen:
                continue
            x, ids = start, []
            while x not in seen:
                seen.add(x)
                ids.append(x)
                x = self.rot[x]
            assert x == start
            cycles.setdefault(len(ids), []).append(ids)
        self.blocks = []
        for h, orbits in cycles.items():
            ids = np.array(orbits)
            for bit in (0, 1):
                signs = 1-2*bit*self.head[ids]
                phi = pi*(np.prod(signs, axis=1, keepdims=True) < 0)
                j = np.arange(h)
                gauge = np.ones_like(signs, dtype=complex)
                gauge[:, 1:] = np.cumprod(signs[:, :-1], axis=1)
                gauge *= np.exp(-1j*phi*j/h)
                angles = (2*pi*j+phi)/h
                angles[angles > pi+1e-13] -= 2*pi  # -1 has argument +pi
                self.blocks.append((bit, ids, gauge, np.exp(1j*angles/L)))

    def step(self, state):
        out = np.empty_like(state)
        out[:, self.rot] = state
        out[2:, self.rot[self.head]] *= -1
        return out

    def root(self, state):
        out = np.empty_like(state)
        for bit, ids, gauge, factors in self.blocks:
            rows = slice(2*bit, 2*bit+2)
            eig = np.fft.ifft(state[rows, ids]*gauge.conj(), axis=-1)
            out[rows, ids] = gauge*np.fft.fft(eig*factors, axis=-1)
        return out

    def audit(self, L):
        # Compare L actual repetitions to the bit formula on a general vector.
        rng = np.random.default_rng(447)
        vec = rng.normal(size=(4, self.M))+1j*rng.normal(size=(4, self.M))
        vec /= np.linalg.norm(vec)
        power = vec.copy()
        for _ in range(L):
            power = self.root(power)
        check(power, self.step(vec))
        if self.M <= 32:
            # Explicit full gate check, independently of the orbit list.
            eye = np.eye(4*self.M, dtype=complex)
            G, W = [np.stack([gate(v.reshape(4, self.M)).ravel()
                              for v in eye], axis=1) for gate in (self.root, self.step)]
            check(G.conj().T @ G, eye)
            check(np.linalg.matrix_power(G, L), W)
            angles = L*np.angle(np.linalg.eigvals(G))
            below(abs(angles).max(), pi)
            if L > 1:
                assert angles.min() > -pi+1e-8


def controls(n, mode, amount):
    if mode == "fast":
        return [np.kron(X, I)]*n
    if mode == "idle":
        return [np.eye(4)]*n
    generators = [np.kron(X, X), np.kron(Y, Z), np.kron(X, I), np.kron(Z, X)]
    # Equal nonzero increments with total operator-norm variation amount.
    angle = 2*np.arcsin(amount/(2*n))
    return [cos(angle)*np.eye(4)-1j*sin(angle)*generators[(4*j)//n]
            for j in range(n)]


def noisy(rho, V, p):
    z = V @ rho @ V.conj().T
    return (1-p)*z+p*F@z@F


def test(n, B, k, lam, amount=.2, mode="slow", law="linear"):
    L = ceil(n/B)
    p = lam/n if law == "linear" else -.5*expm1(-2*lam/n)
    s = (1-(1-2*p)**L)/2
    reg = Register(B, k, L, s)
    reg.audit(L)
    fresh = np.outer(bell, bell)
    rounded = fresh.copy()
    macro = np.outer(bell, reg.start).astype(complex)
    actual = macro.copy()
    A = squares = 0.
    peaks = np.zeros(4)
    for j, V in enumerate(controls(n, mode, amount), 1):
        delta = np.linalg.norm(V-np.eye(4), ord=2)
        A += delta
        squares += delta**2
        fresh = noisy(fresh, V, p)
        rounded = noisy(rounded, V, s if j % L == 0 else 0.)
        macro = V @ macro
        if j % L == 0:
            macro = reg.step(macro)
        actual = reg.root(V @ actual)
        kept = macro @ macro.conj().T
        reduced = actual @ actual.conj().T
        check(np.trace(reduced), 1.)
        check(np.trace(kept), 1.)
        check(np.linalg.norm(macro[:, reg.head])**2, reg.marginal)
        # Stronger vector-level checks at the actual prefix variation.
        factor = 2*sqrt(reg.marginal)
        below(np.linalg.norm(reg.step(macro)-macro), factor*(1+A))
        envelope = 3*A + A*A - squares + (1+A)*(j % L != 0)
        below(np.linalg.norm(actual-macro), factor*envelope)
        errors = [distance(fresh, rounded), distance(rounded, kept),
                  distance(kept, reduced), distance(fresh, reduced)]
        D = 1+2*A
        P = 2+D
        below(errors[2], (5*D*P*(P+2)/6+D**2*(P+1)**2)*reg.marginal)
        peaks = np.maximum(peaks, errors)
        if mode == "idle" and j % L == 0:
            check(fresh, rounded)
            check(actual, macro)
            if k == B:
                check(reduced, fresh)
    if mode == "slow":
        check(A, amount)
    rounding = (2*A+1)*L*p
    root_bound = 2*sqrt(s)*(1+4*A+A*A)
    budget = rounding+reg.tail+root_bound
    for e, bound in zip(peaks, (rounding, reg.tail, root_bound, budget)):
        below(e, bound)
    print(f"{mode:4s} {law[0]} {n:4} {B:3} {L:3} {k:2} {reg.M:5} {A:6.1f}",
          " ".join(f"{e:.6f}" for e in peaks),
          f"{budget:.6f}" if budget <= 1 else ">1")
    if mode == "fast" and n % 2 == 0:
        minus = F @ bell
        probs = [(minus @ rho @ minus).real for rho in (fresh, reduced)]
        check(probs[0], (1-(1-2*p)**n)/2)
        print("Fast control, final Bell minus probability, fresh %.8f, root %.8f." % tuple(probs))
    return peaks


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("l: p=lambda/N, e: p=(1-exp(-2 lambda/N))/2. lambda=0.4 throughout.")
    print("Max trace distances over all prefixes. Final column is the sum bound.")
    print("mode p    N   B   L  k     M      A round    truncate root     total    bound")
    test(41, 5, 5, .4, mode="idle")
    test(53, 5, 2, .4, mode="idle", law="exp")
    for n in (71, 193, 767):
        test(n, 24, 2, .4)
    test(383, 96, 2, .4, law="exp")
    test(384, 192, 1, .4, law="exp")
    test(192, 24, 0, .4)
    slow = test(192, 24, 2, .4)
    fast = test(192, 24, 2, .4, mode="fast")
    assert slow[3] < .005 and fast[3] > .27
    print("Idle full-script block ends agree with fresh noise.")
    print("All prefixes passed the vector and linear-in-marginal comparisons.")
    print("Fast control is outside the fixed variation budget. The bound is vacuous.")

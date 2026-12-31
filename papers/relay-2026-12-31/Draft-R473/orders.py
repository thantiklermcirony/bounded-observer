"""R473. Finite checks of coherent order discrimination. Python 3.11 + NumPy.

Inputs are synthetic. Trace distance is half the trace norm of the difference.
Calls are chronological, so an X followed by Z implements ZX.
"""
from collections import defaultdict
from math import cos, isqrt, pi, sin

import numpy as np


STEPS = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
TOL = 5e-11


def close(x, y):
    assert np.max(np.abs(x-y)) < TOL


def diameter(q):
    return q*q//4


def optimum(n, q):
    return sin(pi*min(0.5, diameter(q)/n))


def threshold(n):
    return isqrt(4*((n+1)//2)-1)+1


def check_frequencies():
    """Exact integer DP of all possible words, including idles and inverses."""
    states = {(0, 0): {0}}
    tests, aliases = 0, []
    for q in range(17):
        span = max(max(s)-min(s) for s in states.values())
        assert span == diameter(q)
        for n in range(2, 146):
            if 2*diameter(q) >= n:
                continue
            # A diagonal shift reads the pre-call horizontal coordinate.
            assert 2*(q-1) < n
            folded = defaultdict(list)
            for (a, b), s in states.items():
                folded[a % n, b % n].append(s)
            if len(folded) < len(states):
                aliases.append((q, n))
            for cell in folded.values():
                if len(cell) > 1:
                    assert all(s == {0} for s in cell)
                assert max(map(max, cell))-min(map(min, cell)) <= diameter(q)
            tests += 1
        nxt = defaultdict(set)
        for (a, b), phases in states.items():
            for x, y in STEPS:
                nxt[a+x, b+y].update(h+a*y for h in phases)
        states = nxt
    assert aliases == [(1, 2), (2, 3), (2, 4), (3, 5), (3, 6)]
    print("exact unwrapped frequency diameters through q=16")
    print("subthreshold folded frequency checks", tests)
    print("all subthreshold alias cases (q,N)", aliases)


def word(q, k):
    """Build a word with exactly k pairs of X before Z."""
    a = q//2
    b = q-a
    assert 0 <= k <= a*b
    m, r = divmod(k, a) if a else (0, 0)
    middle = "X"*r+"Z" if r else ""
    return "Z"*(b-m-int(r != 0))+middle+"X"*(a-r)+"Z"*m


def witness(n, q):
    d = diameter(q)
    if d == 0:
        return [word(q, 0)], np.ones(1)
    if 2*d < n:
        return [word(q, 0), word(q, d)], np.array([0.5, 0.5])
    if n % 2 == 0:
        return [word(q, 0), word(q, n//2)], np.array([0.5, 0.5])
    c = cos(pi/n)
    return [word(q, k) for k in (0, n//2, n//2+1)], np.array([c, .5, .5])/(1+c)


def trace_distance(a, b):
    close(a, a.conj().T)
    close(b, b.conj().T)
    close(np.trace(a), 1)
    close(np.trace(b), 1)
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def check_orders():
    words = 0
    for q in range(65):
        for k in range(diameter(q)+1):
            w = word(q, k)
            assert len(w) == q and w.count("X") == q//2
            assert sum(w[:i].count("X") for i, c in enumerate(w) if c == "Z") == k
            words += 1
    cases = 0
    for n in range(2, 129):
        t = threshold(n)
        assert 2*diameter(t-1) < n <= 2*diameter(t)
        z = np.exp(2j*pi*np.arange(n)/n)
        for q in range(t+3):
            paths, weights = witness(n, q)
            # Propagate the n basis inputs through the actual shift and clock.
            # Every path induces the same permutation of the basis.
            amp = np.ones((len(paths), n), dtype=complex)
            for j, path in enumerate(paths):
                location = np.arange(n)
                for c in path:
                    if c == "X":
                        location = (location+1) % n
                    else:
                        amp[j] *= z[location]
                assert np.array_equal(location, (np.arange(n)+q//2) % n)
            v = np.sqrt(weights)
            amp *= v[:, None]
            actual = amp@amp.conj().T/n
            # For commuting labels every permutation acts identically.
            passive = np.outer(v, v)
            close(trace_distance(actual, passive), optimum(n, q))
            cases += 1
    print("all inversion counts constructed through q=64:", words, "words")
    print("optimal witnesses N=2..128 through two past threshold:", cases)
    print("N, first perfect q", [(n, threshold(n)) for n in (2, 3, 4, 5, 8, 9, 16, 32, 64, 128)])


def circuit(rng, q):
    # Multiple reader modes can select the same call. Recombine between calls.
    d = 7
    stages = []
    for _ in range(q):
        u = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]
        routes = rng.permutation([0, 1, 2, 3, 4, 1, 3])
        stages.append((u, routes))
    return stages


def run(stages, n, phi, model, angle=0.):
    """Three independent realizations, with both twist phases shared."""
    d = len(stages[0][0])
    psi = np.zeros((d, n, n), dtype=complex)
    idx = np.arange(n)
    omega = np.exp(2j*pi*idx/n)
    x, z = np.exp(1j*np.asarray(phi)/n)
    if model == "trace":
        # The last index purifies the maximally mixed hidden input.
        psi[0] = np.eye(n)/np.sqrt(n)
        eye = np.eye(n, dtype=complex)
        ops = [eye, x*np.roll(eye, 1, axis=0), np.conj(x)*np.roll(eye, -1, axis=0),
               np.diag(z*omega), np.diag(np.conj(z*omega))]
    elif model == "passive":
        # Two independent static phases, drawn just once per experiment.
        psi[0] = 1/n
        a = x*omega[:, None]
        b = z*omega[None, :]
        factors = [1, a, np.conj(a), b, np.conj(b)]
    else:
        assert model == "lift"
        psi[0, 0, 0] = 1
        centered = (idx+n//2) % n-n//2
        diagonal = z*np.exp(1j*angle*centered[:, None])
    for mix, routes in stages:
        psi = (mix@psi.reshape(d, -1)).reshape(d, n, n)
        for j, r in enumerate(routes):
            if model == "trace":
                psi[j] = ops[r]@psi[j]
            elif model == "passive":
                psi[j] *= factors[r]
            else:
                dx, dy = STEPS[r]
                if dx:
                    psi[j] = x**dx*np.roll(psi[j], dx, axis=0)
                if dy:
                    psi[j] = diagonal**dy*np.roll(psi[j], dy, axis=1)
    flat = psi.reshape(d, -1)
    return flat@flat.conj().T


def check_circuits():
    rng = np.random.default_rng(473)
    cases = fourier = 0
    for n in (2, 3, 4, 5, 6, 7, 9, 13, 19):
        for q in range(1, threshold(n)+1):
            for phi in ((0., 0.), (0., pi), (.39, -.81)):
                stages = circuit(rng, q)
                active = run(stages, n, phi, "trace")
                passive = run(stages, n, phi, "passive")
                close(run(stages, n, phi, "lift", 2*pi/n), active)
                close(run(stages, n, phi, "lift", 0.), passive)
                assert trace_distance(active, passive) <= optimum(n, q)+TOL
                if 2*diameter(q) < n:
                    # Oversample every reader entry over the interpolating angle.
                    m = 4*q*q+3
                    samples = np.array([run(stages, n, phi, "lift", 2*pi*k/m)
                                        for k in range(m)])
                    coeff = np.fft.fft(samples, axis=0)/m
                    close(coeff[diameter(q)+1:m-diameter(q)], 0)
                    fourier += 1
                cases += 1
    print("seeded coherent circuits and both endpoint models:", cases)
    print("matrix-valued Fourier support checks below threshold:", fourier)
    print("twists (0,0), (0,pi), (0.39,-0.81) passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check_frequencies()
    check_orders()
    check_circuits()

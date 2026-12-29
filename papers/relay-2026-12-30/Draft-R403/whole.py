"""Whole.md. Finite grids, rational spectra, and actual forward read paths.

Run with Python, NumPy and loops.py in this directory. All examples synthetic.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import cos, gcd, isqrt, pi, prod, sin, sqrt

import numpy as np
from loops import near, route


T = pi/2
labels = list(product((1, -1), repeat=2))


def next_prime(lower):
    n = lower+1
    while any(n % k == 0 for k in range(2, isqrt(n)+1)):
        n += 1
    return n


def law(s):
    assert s == sorted(set(s)) and s == [-k for k in s[::-1]]
    assert all((b-a) % 4 == 2 for a, b in zip(s, s[1:]))
    raw = {k: Fraction(1, prod(abs(k-j) for j in s if j != k)) for k in s}
    w = {k: v/sum(raw.values()) for k, v in raw.items()}
    # Remove the overall lowest phase. The remaining factors alternate signs.
    for n in range(len(s)):
        moment = sum((-1)**j*w[k]*k**n for j, k in enumerate(s))
        assert (moment == 0) == (n < len(s)-1)
    return w


def polynomial_test(w, p):
    # Exact rational coefficients of F(v^6)^2 and 1-F(iv^6)^2.
    m = max(w)
    a = defaultdict(Fraction)
    b = defaultdict(Fraction)
    b[0] = Fraction(1)
    for j, k in product(w, repeat=2):
        a[6*(j+k)] += w[j]*w[k]
        phase = 1 if (j+k) % 4 == 0 else -1
        b[6*(j+k)] -= phase*w[j]*w[k]
    phi = sum(gcd(j, 12*p) == 1 for j in range(12*p))
    assert phi == 4*(p-1)
    for r in range(1, 12*m+1):
        coeff = defaultdict(Fraction)
        for k, v in b.items():
            coeff[k] += 2*v
            coeff[k-r] += v
            coeff[k+r] += v
        for k, v in a.items():
            coeff[k] -= 4*v
        assert coeff[12*m+r] == -(-1)**m*w[m]**2
        assert max(coeff)-min(coeff) == 2*(12*m+r) < phi
    return 12*m


def frames(w, p):
    d = len(w)-1
    h = 2*T/p

    def axis(t):
        c = [sqrt(float(w[0]))] if 0 in w else []
        for k in w:
            if k > 0:
                v = sqrt(float(2*w[k]))
                c.extend((v*cos(k*t), v*sin(k*t)))
        return np.array(c)

    x, y = axis(0.), axis(T)
    normals = []
    for j in range(d+1):
        v = axis(T+j*h)
        z = v-x*(v@x)
        z /= np.linalg.norm(z)
        assert abs(y@z) > 1e-11
        normals.append(z)
    near(normals[0], y)
    # Independently check the available axes and extend the first two normals.
    basis = normals[:2]
    for z in normals[2:]:
        if np.linalg.matrix_rank([*basis, z], tol=1e-11) > len(basis):
            basis.append(z)
    assert len(basis) == d
    r0, r1 = [np.eye(d+1)-2*np.outer(z, z) for z in normals[:2]]
    theta = 2*np.arccos(y@normals[1])
    assert 0 < theta <= 2*pi*max(w)/p
    rot = r1@r0
    near(rot@x, x)
    for j in range(21):
        near(y@np.linalg.matrix_power(rot, j)@y, cos(j*theta))
    return theta


def phase_test(w, p):
    # Wide checks on the finite phase update and the rank lower bound.
    d = len(w)-1
    sigma = (-1)**d
    step = T/p
    idx = np.arange(4*p)
    c = lambda t: sum(float(a)*np.cos(k*t) for k, a in w.items())
    ret = c(idx*step)
    pair = ret**2-c(idx*step-T)*c(idx*step+T)
    chars = np.array([[1, a, b, a*b] for a, b in labels])
    eig = np.column_stack((np.ones(4*p), ret, ret, pair))
    g = (chars[None, :, :]*eig[:, None, :])@chars.T/4
    assert g.min() >= -1e-10
    near(g.sum(axis=2), 1.)
    sign = np.array([labels.index((sigma*a, sigma*b)) for a, b in labels])
    stored = np.arange(4)
    phase = 0
    for n in range(4*p+1):
        near(g[phase, stored], g[n % (4*p)])
        phase += 1
        if phase == 2*p:
            phase = 0
            stored = sign[stored]
    k = next(j for j in w if j > 0 and (d % 2 or j % 4 == 2))
    coeff = np.mean(np.exp(-1j*k*idx*step)[:, None, None]*g, axis=0)
    rank = np.linalg.matrix_rank(coeff, tol=1e-10)
    assert rank == (2 if d % 2 else 3)
    assert rank*(4*p//gcd(4*p, k)) == (8 if d % 2 else 6)*p


def terminal_paths(d, alt, w, p, theta):
    # No frame update is used for the following direct density-matrix test.
    h, signs, left, right, _ = route(d, 2, alternate=alt, mix=True)
    a, b = signs[left[0]], signs[right[0]]
    eye = np.eye(len(h))
    energy, vectors = np.linalg.eigh(h)
    tick = np.exp(-1j*energy*T/p)

    def wait(n):
        return (vectors*tick**n)@vectors.conj().T

    def projector(sign, val):
        return (eye+val*sign)/2

    branches = {}
    for idx in (0, 1):
        before, after = wait(p+2*idx), wait(3*p-2*idx)
        for outcome in (-1, 1):
            branches[idx, outcome] = [
                projector(a, outcome)@after@projector(a, middle)@before
                for middle in (-1, 1)]

    def branch(state, idx, outcome):
        return sum(k@state@k.conj().T for k in branches[idx, outcome])

    c1 = sum(float(v)*cos(k*(T+2*T/p)) for k, v in w.items())
    advance = (1-c1**2)/4
    assert .23 < advance <= .25
    checks = 0
    for r, s in labels:
        state = projector(a, r)@projector(b, s)
        state /= np.trace(state)
        survival = 1.
        for n in range(10):
            fail_f = branch(state, 0, r)
            pass_f = branch(state, 0, -r)
            fail_g = branch(pass_f, 1, -r)
            passed = branch(pass_f, 1, r)
            stop = fail_f+fail_g
            near(np.trace(fail_f), .5)
            near(np.trace(stop), 1-advance)
            near(np.trace(passed), advance)
            near(s*np.trace(b@stop), advance*cos(n*theta))
            near(survival, advance**n)
            survival *= np.trace(passed).real
            state = passed/np.trace(passed)
            checks += 1
    return checks


if __name__ == "__main__":
    models = [(d, False, list(range(-d, d+1, 2))) for d in range(2, 8)]
    models += [(3, True, [-7, -1, 1, 7]), (4, True, [-8, -2, 0, 2, 8])]
    polys = trials = 0
    for d, alt, support in models:
        w = law(support)
        p = next_prime(12*max(w)+1)
        polys += polynomial_test(w, p)
        theta = frames(w, p)
        phase_test(w, p)
        if d <= 5:
            trials += terminal_paths(d, alt, w, p, theta)
        print(f"d={d}, indices={support}, prime={p}, complete upper count={8*p}.")
    print(f"{polys} rational polynomial degree checks passed.")
    print("Phase updates, Fourier ranks, spanning normals and rotation powers passed.")
    print(f"{trials} terminal path checks via forward matrices, both stopping branches included.")

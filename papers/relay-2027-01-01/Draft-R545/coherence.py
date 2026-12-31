"""Order probabilities, source overlaps and the first-failure argument."""
from fractions import Fraction as F
from itertools import permutations
from math import expm1, isqrt, log, sqrt

import numpy as np


TOL = 2e-10


def adj(a):
    return a.conj().T


def sq(a):
    return np.vdot(a, a).real


def expectation(rho, effect):
    return np.trace(rho @ effect).real


def random_unitary(rng, d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * np.sign(np.diag(r).real)


def observations(u, probe, root, end):
    d = len(u)
    rho, eye = root @ root, np.eye(d)
    step = eye
    p, s, proxy, ret, alt = np.zeros((5, end + 1))
    for j in range(end + 1):
        left, right = probe @ step, step @ probe
        p[j] = sq((left - right) @ root) / 4
        state = step @ rho @ adj(step)
        s[j] = sq(state - rho) / 2
        # Explicit swap expectation using Tr(XY) = sum_ij X_ij Y_ji.
        sw = np.einsum('ij,ji->', rho, rho - state)
        assert abs(sw - s[j]) < TOL
        proxy[j] = sq(adj(step) @ probe @ root @ step - probe @ root) / 4
        cross = adj(right) @ left  # B_j = S* U^-j S U^j
        assert abs(1 - 2*p[j] - expectation(rho, cross)) < TOL
        assert abs(1 - 2*proxy[j] -
                   np.trace(cross @ adj(step) @ root @ step @ root).real) < TOL
        assert abs(p[j] - proxy[j]) <= sqrt(d*s[j]/2) + TOL
        ret[j] = (1 - expectation(rho, step)) / 2
        alt[j] = sq((step - eye) @ probe @ root) / 4
        assert abs(sqrt(alt[j]) - sqrt(p[j])) <= sqrt(max(0, ret[j])) + TOL
        step = step @ u
    return p, s, proxy, ret, alt


def uniform(data, dim):
    p, s, proxy, ret, alt = data
    for M in range(1, 13):
        m, avg, t = [a[1:M+1].mean() for a in (p, s, ret)]
        for K in (M+1, 2*M, 3*M):
            c = 6*K*K / ((M+1)*(2*M+1))
            for a in (s, proxy, ret, alt):
                assert max(a[1:K+1]) <= c*a[1:M+1].mean() + TOL
            assert max(p[1:K+1]) <= c*m + (c+sqrt(c))*sqrt(dim*avg/2) + TOL
            assert sqrt(max(p[1:K+1])) <= sqrt(c*m) + 2*sqrt(c*t) + TOL


def first_failure(u, probe, root, p, s, n, h, d):
    dim = len(u)
    k = n*h + d
    err = sum(p[h:n*h+1:h])
    late = p[d] + sum(p[d:k:h])
    bonus = sqrt(2*dim*s[d]) / (1+sqrt(n))
    rho = root @ root
    eye = np.eye(dim)
    v = np.vstack((eye, probe)) / sqrt(2)
    proj = v @ adj(v)
    miss = np.eye(2*dim) - proj
    step = np.kron(np.eye(2), np.linalg.matrix_power(u, h))
    offset = np.linalg.matrix_power(u, d)
    moved = offset @ rho @ adj(offset)
    b = adj(v) @ step @ v
    f, total, power = eye, np.zeros_like(b), eye
    x, y = v @ root, v @ root
    shifted = np.kron(np.eye(2), offset) @ x
    compressed = v @ offset @ root
    loss, inner = 0., 0.
    for a in range(1, n+1):
        old, f = f, adj(power) @ (eye - adj(b) @ b) @ power
        assert np.trace(f).real <= np.trace(old).real + TOL
        total += f
        power = b @ power
        x, free = step @ x, step @ y
        removed = miss @ free
        assert abs(sq(removed) - expectation(rho, f)) < TOL
        y = proj @ free
        loss += sq(removed)
        inner += np.vdot(miss @ x, removed).real
        assert abs(1 - np.vdot(x, y).real - inner) < TOL
        assert sq(shifted - compressed) <= 2*p[d] + sum(p[d+h:d+a*h:h]) + TOL
        shifted, candidate = step @ shifted, step @ compressed
        assert abs(sq(miss @ candidate) - expectation(moved, f)) < TOL
        compressed = proj @ candidate
    survival = adj(power) @ power
    assert np.linalg.norm(total + survival - eye) < TOL
    assert n*np.trace(f).real + np.trace(survival).real <= dim + TOL
    alpha, last = expectation(rho, total), expectation(moved, f)
    assert abs(loss - alpha) < TOL
    assert alpha <= 4*err + TOL
    assert last <= alpha + bonus + TOL
    assert abs(sq(miss @ shifted) - p[k]) < TOL
    assert sqrt(p[k]) <= sqrt(max(0, last)) + sqrt(late) + TOL
    assert p[k] <= (sqrt(late) + sqrt(4*err + bonus))**2 + TOL
    return alpha, last, bonus


def matrices():
    rng = np.random.default_rng(54517)
    count = 0
    for dim in (2, 3, 6, 9):
        for rank in (1, dim-1, dim):
            for scale in (1., .003):
                a = random_unitary(rng, dim)
                b = random_unitary(rng, dim)
                u = a @ np.diag(np.exp(1j*scale*rng.uniform(-3, 3, dim))) @ adj(a)
                weights = rng.uniform(.1, 1., dim)
                weights[rank:] = 0
                root = b @ np.diag(np.sqrt(weights/weights.sum())) @ adj(b)
                probe = random_unitary(rng, dim)
                data = observations(u, probe, root, 36)
                uniform(data, dim)
                for n, h, d in ((1, 4, 2), (2, 1, 1), (5, 2, 3), (6, 4, 1), (10, 1, 1)):
                    first_failure(u, probe, root, *data[:2], n, h, d)
                    count += 1
    print('24 devices, 864 horizon bounds, %d first-failure decompositions' % count)


def coefficient(n):
    return max((F(i, (i+1)*(i+n)), i) for i in (isqrt(n), isqrt(n)+1))


def cycles():
    count = 0
    for size in range(2, 8):
        for n in range(1, size):
            constant, _ = coefficient(n)
            assert constant == max(F(i, (i+1)*(i+n)) for i in range(1, 32))
            for t in range(1, (size-1)//n+1):
                rank = size-n*t
                weights = list(range(1, rank+1)) + [0]*(size-rank)
                for order in permutations(range(size)):
                    gain = sum(weights[j] for j in order[-t:])
                    cost = sum((weights[i]-weights[j])**2 for i, j in enumerate(order))
                    assert gain**2*constant.denominator <= cost*size*constant.numerator
                    count += 1
    print('%d exact permutation checks on dimensions 2 through 7' % count)


def equality():
    for n, h in ((1, 1), (2, 1), (3, 1), (4, 3), (7, 2), (9, 2),
                 (11, 1), (15, 1), (25, 1), (81, 1), (400, 4)):
        constant, ell = coefficient(n)
        M, positions = h*n, h*(n+ell)
        dim = 2*positions
        c = F(2, ell*(ell+1))
        weights = [i*c/h for i in range(1, ell+1) for _ in range(h)] + [F(0)]*M
        assert sum(weights) == 1
        moved = weights[-h:] + weights[:-h]
        # The maximally mixed binary register halves the purity.
        deficit = sum((x-y)**2 for x, y in zip(weights, moved))/4
        # A position sees exactly one Z iff it crosses the boundary.
        def fail(j):
            return sum(weights[positions-j:])
        assert all(fail(j) == 0 for j in range(M+1))
        assert fail(M+h) == ell*c
        assert (ell*c)**2 == 2*dim*deficit*constant
        assert constant <= 1/(sqrt(n)+1)**2 + TOL
        if dim <= 60:
            u = np.roll(np.eye(dim), 2, axis=0)
            u[1, -1] = -1.
            probe = np.kron(np.eye(positions), [[0., 1.], [1., 0.]])
            root = np.diag(np.sqrt(np.repeat(np.array(weights, float), 2)/2))
            p, s = observations(u, probe, root, M+h)[:2]
            alpha, last, bound = first_failure(u, probe, root, p, s, n, h, h)
            assert abs(p[-1] - float(ell*c)) < TOL
            assert abs(s[h] - float(deficit)) < TOL
            assert alpha < TOL and abs(last - p[-1]) < TOL
            assert (abs(last - bound) < TOL) == (n == ell**2)
        print('Equality M=%d, h=%d, D=%d, A_n=%s, s_h=%s, p=%s' %
              (M, h, dim, constant, deficit, ell*c))


def dilution():
    a = F(1, 100)
    for r in (100, 10**6, 10**12):
        purity = a*a + r*((1-a)/r)**2
        overlap = a*a
        deficit = purity - overlap
        assert deficit == (1-a)**2/r
        print('Idle size %d, s=%.8g, s/purity=%.8g, next p=%.2f' %
              (r, deficit, deficit/purity, 1-a))


def sample():
    m = -expm1(-log(40)/100000)
    s = sqrt(8*log(40)/10**7)
    g = sqrt(60*s)/6
    p = (sqrt(50*m) + sqrt(100*m + g))**2
    assert .07958 < p < .0796
    print('Prospective M=25, D=30, rounded bounds m %.10f, s_1 %.10f, g %.10f, p_26 %.10f'
          % (m, s, g, p))


if __name__ == '__main__':
    matrices()
    cycles()
    equality()
    dilution()
    sample()

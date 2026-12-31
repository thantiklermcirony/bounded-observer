"""R543. Declared accuracy in pooled and disclosed energy sectors."""
from itertools import product
from math import sqrt, pi
from fractions import Fraction as Q

import numpy as np

g = (-3, 1, 2)
d = [g[i:] + g[:i] for i in range(3)]
a = (3 - sqrt(3)) / 6
b = (5 - sqrt(5)) / 10
L = (1 + 2 / (1 + a)) / 3
H = 1 - b / 3
omega = np.exp(2j * pi / 3)


def close(x, y):
    assert np.max(abs(np.asarray(x) - np.asarray(y))) < 2.e-11, (x, y)


def add(x, y):
    return tuple(i + j for i, j in zip(x, y))


def groups(n):
    levels = {sum(v) for v in product(g, repeat=n)}
    V = {v for v in product(levels, repeat=3) if sum(v) == 0}
    C = {(0, 0, 0)}
    for _ in range(n):
        C = {add(v, w) for v in C for w in d}
    E = {}
    for v, i in product(sorted(V), range(3)):
        E.setdefault(add(v, d[i]), {})[i] = v
    assert C <= V
    assert not any(set(row.values()) & C and set(row.values()) - C for row in E.values())
    cyc = {t: h for t, h in E.items() if set(h.values()) <= C}
    count = tuple(sum(len(row) == j for row in cyc.values()) for j in [1, 2, 3])
    outside = max((len(h) for t, h in E.items() if t not in cyc), default=0)
    assert count == [(3, 0, 0), (3, 3, 0), (3, 6, 1)][n]
    assert outside == n
    degree = max((sum(len(h) == 2 and v in h.values() for h in E.values())
                  for v in V-C), default=0)
    assert degree == [0, 0, 2][n]
    print('n =', n, 'charges', len(V), 'cyclic sector counts', count,
          'largest outside sector', outside, 'max outside pair degree', degree)
    return C, cyc


def best_success(D):
    if D <= 1 / 3:
        return D
    if D <= L:
        return 1 / 3 + (D - 1 / 3) / sqrt(3)
    if D <= H:
        r = 3 * (1 - D)
        return D / 3 + 2 * (1 - r + 2 * sqrt(r * (1 - r))) / 9
    return D / 3 + (1 + sqrt(5)) / 9


def design(D):
    if D <= 1 / 3:
        return 0.
    if D <= L:
        return a * (3 * D - 1)
    if D <= H:
        return 3 * (1 - D)
    return b


def classes(D, r):
    # Return accepted triple, pair edge, pair corner, singleton masses.
    T = min(D, (1 - r) / 3)
    P = min(D - T, 2 / 3)
    C = min(2 * r / 3, max(P / 2, P - 2 * (1 - r) / 3))
    return np.array([T, P - C, C, D - T - P])


def class_score(x):
    T, E, C, S = x
    return T + ((sqrt(max(E, 0)) + sqrt(max(C, 0)))**2 + S) / 3


def certificates():
    close(best_success(1), (4 + sqrt(5)) / 9)
    for D in [i / 100 for i in range(101)] + [1 / 3, L, H]:
        r = design(D)
        x = classes(D, r)
        close(class_score(x), best_success(D))
        assert min(x) >= -1.e-13
        for s in range(201):
            assert class_score(classes(D, s / 200)) <= best_success(D) + 1.e-12
    # Every row of this finite grid is an allowed accepted-mass vector.
    count = 0
    for j in range(11):
        for y in product(range(11 - j), range(21 - 2*j), range(2*j + 1), range(j + 1)):
            x = np.array(y) / 30.
            assert class_score(x) <= best_success(sum(x)) + 1.e-12
            count += 1
    print(count, 'accepted-mass grid checks passed. Transitions %.9f %.9f' % (L, H))
    for D in [1/3, .50, .88, .90, 1.]:
        print('Declare %.6f  correct %.9f  accuracy %.9f  corner mass %.9f' %
              (D, best_success(D), best_success(D)/D, design(D)))


def build(C, cyc, x, r):
    # Each bank charge sends exactly one branch into each of three sectors.
    corners = {add(u, u) for u in d}
    assert corners <= C
    p = {v: (r if v in corners else 1-r) / 3 for v in C}
    close(sum(p.values()), 1.)
    rows = {}
    for t, h in cyc.items():
        row = {}
        for i, v in h.items():
            if len(h) == 3:
                mass = x[0]
            elif len(h) == 1:
                assert v in corners
                mass = x[3]
            else:
                mass = x[2 if v in corners else 1] / 2
            assert -1.e-12 <= mass <= p[v] + 1.e-12
            row[i] = (v, p[v], max(mass, 0))
        rows[t] = row
    return rows


def protocol(rows, q, vis):
    # Simulate two Fourier reports, a diagonal filter and final three-outcome
    # measurement. Keep all raw totals and reports for the posterior check.
    F = omega**np.outer(range(3), range(3))/sqrt(3)
    check = []
    accepted = np.zeros((3, 3))
    rejected = 0.
    for t, row in rows.items():
        ix = list(row)
        k = len(ix)
        U = np.exp(2j*pi*np.outer(range(k), range(k))/k)/sqrt(k)
        close(U.conj().T @ U, np.eye(k))
        E = F[ix, :]
        close(E @ E.conj().T, np.eye(k))
        B = np.array([sqrt(row[i][1])*omega**(q*row[i][0][0]) for i in ix])
        R = np.array([sqrt(min(1., row[i][2] / row[i][1])) if row[i][1] else 0. for i in ix])
        # Columns correspond to d = r_target - q.
        inp = (B[:, None]*F[np.ix_(ix, [(q+j)%3 for j in range(3)])])
        for u, v in product(range(k), repeat=2):
            phase = (U[:, u]*U[:, v]).conj()[:, None]
            post = inp*phase
            reduced = post*R[:, None]*(phase.conj()*k)
            close(abs(reduced)**2, abs(post)**2*R[:, None]**2)
            loss = np.sum(abs(post)**2*(1 - R[:, None]**2), axis=0)
            rejected += float(loss.sum()/3)
            out = abs(E.conj().T @ reduced)**2
            noisy = vis*out + (1-vis)*np.sum(out, axis=1, keepdims=True)/3
            close(noisy.sum(axis=0)+loss, np.sum(abs(post)**2, axis=0))
            accepted += noisy/3
            for j in range(3):
                if noisy[j].sum() > 1.e-12:
                    check.append(noisy[j,j]/noisy[j].sum())
    close(accepted.sum() + rejected, 1.)
    close(accepted.sum(axis=0), accepted.sum()/3)
    close(accepted.diagonal(), accepted.trace()/3)
    return accepted.sum(), accepted.trace(), min(check)


def posterior(C, cyc):
    D95 = (1-1/sqrt(3))/(3*(.95-1/sqrt(3)))
    for D in [1/3, D95, .65, .88, .90, .95, 1.]:
        r = design(D)
        rows = build(C, cyc, classes(D, r), r)
        for q, v in product(range(3), [0., .85, 1.]):
            y, S, lo = protocol(rows, q, v)
            close(y, D)
            close(S, v*best_success(D)+(1-v)*D/3)
        if D == D95:
            print('95 percent pooled accuracy, D %.9f, weakest disclosed accuracy %.9f' %
                  (y, lo))
    for tau in [1/3, .4, .6, 2/3, .667, .95, 1.]:
        if tau <= 1/3:
            r, D = b, 1.
        elif tau <= 2/3:
            r = (1 - sqrt(1 - (3*tau-1)**2))/2
            D = 1 - r/3
        else:
            r, D = 0., 1/3
        for q in range(3):
            y, S, lo = protocol(build(C, cyc, classes(D, r), r), q, 1.)
            close(y, D)
            assert lo >= tau-1.e-11
        print('Disclosed threshold %.6f  D %.9f  weakest %.9f' % (tau, y, lo))
    for tau, pooled, archive, full in [(Q(19, 20), Q(1,58), Q(1,172), Q(1,1540))]:
        for m, f in [(3, pooled), (9, archive), (81, full)]:
            assert (1-f)/(1-f+m*f) == tau
        print('95 percent contamination limits, pooled', pooled, 'digit and sector', archive,
              'including both Fourier messages in this circuit', full)


if __name__ == '__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    for n in range(3):C, cyc = groups(n)
    certificates()
    posterior(C, cyc)

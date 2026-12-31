"""Three comparison probabilities and an explicit finite realization.

Python 3.11 and NumPy with assertions enabled. All examples are synthetic.
"""
from math import atan2, cos, pi, sin, sqrt
import numpy as np

TOL = 5e-8


def angle(p):
    if not 0 <= p <= 1:
        raise ValueError("A probability must be in [0,1]")
    return 2*atan2(sqrt(p), sqrt(1-p))


def probability(t):
    return sin(t/2)**2


def failure(x, y):
    return np.linalg.norm(x-y)**2/4


def arc(a, b):
    return abs(a-b), pi-abs(pi-a-b)


def distance(t, bounds):
    l, r = bounds
    return max(l-t, t-r, 0.0)


def limits(m, j, rates):
    if not 1 <= j <= m:
        raise ValueError("Require 1 <= j <= M")
    a, b, c = map(angle, rates)
    span = arc(a, b)
    if m == j and distance(c, span) > 1e-12:
        raise ValueError("Incompatible three-vector history at M=j")
    return distance(c, span), pi-distance(pi-c, span)


def envelope(q):
    return q*(3-4*q)**2 if q <= .25 else 1.


def average(m, j, q):
    if not 1 <= j <= m or not 0 <= q <= (0.75 if j == m else 1.):
        raise ValueError("Infeasible schedule or average")
    return 1-envelope(1-q), envelope(q)


def third(u, v, cu, cv):
    # A unit vector with specified inner products against u and v.
    cols = np.column_stack((u, v))
    left, s, right = np.linalg.svd(cols, full_matrices=True)
    rank = int(np.count_nonzero(s > 1e-9))
    fit = left[:, :rank] @ ((right[:rank] @ [cu, cv])/s[:rank])
    slack = 1-fit@fit
    assert slack >= -1e-9
    if abs(slack) < 1e-12:
        fit = fit/np.linalg.norm(fit)
    else:
        fit = fit + sqrt(slack)*left[:, rank]
    assert np.linalg.norm(cols.T@fit-[cu, cv]) < TOL
    return fit


def matching(source, target):
    # Extend an isometry to an orthogonal map, including dependent inputs.
    v, w = np.column_stack(source), np.column_stack(target)
    left, _, right = np.linalg.svd(w@v.T)
    result = left@right
    assert np.linalg.norm(result@v-w) < TOL
    return result


def clock(m, j, h, a, x):
    # From block zero, visit a at j and x at M+j.
    shift = np.kron(np.roll(np.eye(m), 1, axis=0), np.eye(3))
    if m == j:
        wraps = matching([h, a], [a, x])
    else:
        enter = matching([h], [a])
        wraps = matching([a], [enter.T@x])
        shift[3*j:3*j+3] = enter@shift[3*j:3*j+3]
    shift[:3] = wraps@shift[:3]
    return shift


def device(m, j, rates, target_angle):
    # Glue triangles along the x,b diagonal, choosing an interior diagonal
    # where available. The interval endpoints are allowed as well.
    alpha, beta, gamma = map(angle, rates)
    l1, u1 = arc(alpha, beta)
    l2, u2 = arc(gamma, target_angle)
    lo, hi = max(l1, l2), min(u1, u2)
    if lo > hi + 1e-12 or not 0 <= target_angle <= pi:
        raise ValueError("Requested future angle outside the feasible interval")
    z = (lo+hi)/2
    b = np.array([1., 0., 0.])
    x = np.array([cos(z), sin(z), 0.])
    a = third(x, b, cos(alpha), cos(beta))
    y = third(x, b, cos(target_angle), cos(gamma))
    if m == j:
        h = third(a, b, cos(alpha), cos(gamma))
    else:
        h = b.copy()
    A, B = clock(m, j, h, a, x), clock(m, j, h, b, y)
    empty, eye = np.zeros_like(A), np.eye(3*m)
    step = np.block([[B, empty], [empty, A]])
    probe = np.block([[empty, eye], [eye, empty]])
    start = np.r_[np.zeros(3*m), h, np.zeros(3*m-3)]
    return step, probe, start


def simulate(m, j, rates, target_angle):
    step, probe, start = device(m, j, rates, target_angle)
    eye = np.eye(6*m)
    assert np.linalg.norm(step.T@step-eye) < TOL
    assert np.linalg.norm(probe.T@probe-eye) < TOL
    assert np.linalg.norm(probe@probe-eye) < TOL
    lhs, rhs = start, probe@start
    a, b = [], []
    for _ in range(m+j+1):
        a.append(probe@lhs)
        b.append(rhs)
        lhs, rhs = step@lhs, step@rhs
    observed = [failure(a[m], a[0]), failure(a[j], b[j]), failure(b[m], b[0])]
    target = failure(a[-1], b[-1])
    error = max(abs(target-probability(target_angle)), np.max(abs(np.array(observed)-rates)))
    assert error < TOL
    return target


def demo():
    rng = np.random.default_rng(54601)
    schedules = [(m, j) for m in range(1, 7) for j in range(1, m+1)]
    schedules += [(7, 7), (8, 1), (9, 8), (10, 6), (11, 5), (13, 8)]
    examples = [0., .01, .1, .25, .4, .5, .75, .8, .9, 1.]
    equal = separate = rejected = 0
    for m, j in schedules:
        for q in examples:
            if m == j and q > .75:
                for test in (lambda: limits(m, j, [q]*3), lambda: average(m, j, q)):
                    try:
                        test()
                    except ValueError:
                        continue
                    raise AssertionError("accepted infeasible mean")
                rejected += 1
                continue
            lo, hi = limits(m, j, [q]*3)
            exact = average(m, j, q)
            assert np.max(np.abs(np.array([probability(lo),probability(hi)])-exact)) < 1e-12
            for t in (lo, (lo+hi)/2, hi):
                simulate(m, j, [q]*3, t)
                equal += 1
        triples = [[0., 1., 1.], [1., 1., 0.], [.1, .15, .2], [.2, .1, .35]]
        if m != j:
            triples += [[.3, 0., 0.], [0., 0., 1.], [1., .01, .7]]
        else:
            try:
                limits(m, j, [.3, 0., 0.])
            except ValueError:
                rejected += 1
            else:
                raise AssertionError("accepted impossible three-vector history")
        for _ in range(5):
            if m == j:
                v = rng.normal(size=(3,3))
                h, a, b = v/np.linalg.norm(v, axis=1, keepdims=True)
                triples.append([failure(h, a), failure(a, b), failure(b, h)])
            else:
                triples.append(rng.random(3))
        for rates in triples:
            lo, hi = limits(m, j, rates)
            lower, upper = average(m, j, sum(rates)/3)
            for t in (lo, (lo+hi)/2, hi):
                p = simulate(m, j, rates, t)
                assert lower-TOL <= p <= upper+TOL
                separate += 1
    print("Schedules",len(schedules),"including",sum(j == m for m,j in schedules),"with M=j")
    print("Direct finite-device simulations, equal rates",equal,"unequal rates",separate)
    print("Incompatible histories rejected",rejected)
    for m, j, rates in [(5,3,[.3,0.,0.]),(5,3,[.1]*3),(3,3,[.25]*3),
                        (7,7,[.75]*3),(13,8,[.9]*3)]:
        a, b = limits(m, j, rates)
        c, d = average(m, j, sum(rates)/3)
        print("M=%d j=%d rates %s  separate [%.6f, %.6f]  pooled [%.6f, %.6f]" %
              (m, j, rates, probability(a), probability(b), c, d))


if __name__ == "__main__":
    demo()

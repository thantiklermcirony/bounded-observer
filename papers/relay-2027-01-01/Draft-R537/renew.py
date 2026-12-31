"""R537. Rational checks and real-vector execution of the closed two-pulse circuit."""
from fractions import Fraction as Q
from itertools import product
import numpy as np

T = Q(2, 3)**3
cases = list(product(range(2), repeat=2))


def law(p):
    return {h: p**sum(h)*(1-p)**(2-sum(h)) for h in cases}


def solve(s, P, g):
    c = Q(1) if s > 0 else Q(-1, 2)
    delta = s/c
    weights = {z: sum(P[h] for h in P if g(h) == z) for z in map(g, P)}
    a = {z: sum(P[h]*T**sum(h) for h in P if g(h) == z)/weights[z] for z in weights}
    need, mass = delta, Q(1)
    for z in sorted(a, key=a.get):
        lam = need/mass
        if lam <= a[z]:
            break
        mass -= weights[z]
        need -= weights[z]*a[z]
    else:
        raise ValueError('infeasible')
    u = {z: min(a[z], lam) for z in a}
    assert sum(weights[z]*u[z] for z in a) == delta and lam >= delta
    score = Q(0)
    for z, v in u.items():
        score += weights[z]*(1.0 if v <= delta else
            ((float((1+2*s)*(1+2*c*v))**0.5 + 2*float((1-s)*(1-c*v))**0.5)/3)**2)
    return c, delta, a, weights, lam, u, float(score)


def X(s):
    return np.sqrt(float(1-s))*np.eye(3) + (
        np.sqrt(float(1+2*s))-np.sqrt(float(1-s)))/3


def tensor(*xs):
    y = xs[0]
    for x in xs[1:]:
        y = (y[:, :, None]*x[:, None, :]).reshape(3, -1)
    return y


# Every gate is an explicit list of full-space Householder reflections.
def apply(rows, gate):
    for v in gate:
        rows = rows - 2*(rows@v)[:, None]*v
    return rows


def close(a, b):
    assert np.max(np.abs(a-b)) < 1e-10


def make_gate(x, y):
    close(x@x.T, y@y.T)
    gate = []
    for a, b in zip(x, y):
        v = apply(a[None, :], gate)[0]-b
        if np.linalg.norm(v) > 1e-9:
            gate.append(v/np.linalg.norm(v))
    close(apply(x, gate), y)
    return gate


def blank(d):
    x = np.zeros((3, d))
    x[:, 0] = 1
    return x


# A pulse has a flag, its copy and three actual qutrits.
D = 4*27
slots = [blank(D), np.zeros((3, D))]
slots[1][:, -27:] = tensor(*[X(Q(2, 3))]*3)
close(slots[1]@slots[1].T, X(T)@X(T).T)


def pulses(P, r):
    mass, gates = dict(P), {}
    r = dict(r)
    for h in [(0,), (1,), ()]:
        children = [h+(b,) for b in [0, 1] if h+(b,) in mass]
        if not children:
            continue
        mass[h] = sum(mass[w] for w in children)
        r[h] = sum(mass[w]*T**w[-1]*r[w] for w in children)/mass[h]
        y = sum(float(mass[w]/mass[h])**0.5*tensor(X(r[w]), slots[w[-1]])
                for w in children)
        gates[h] = make_gate(tensor(X(r[h]), slots[0]), y)
    return r[()], gates


def run(state, gates, reverse=False):
    for h in sorted(gates, key=len, reverse=reverse):
        part = state if not h else state[:, :, h[0]*(D//2):(h[0]+1)*(D//2), :]
        m = np.moveaxis(part, (1, 2+len(h)), (-2, -1))
        v = gates[h]
        m[...] = apply(m.reshape(-1, 3*D), v[::-1] if reverse else v).reshape(m.shape)


def run_test(x, project):
    # Reference is the first index. The two arrays are the test qubit sectors.
    zero, one = x, np.zeros_like(x)
    for step in range(2):
        change = project(zero-one)
        zero, one = zero-change, one+change
        close(one if step == 0 else zero, x)
        close(zero if step == 0 else one, 0)


def trial(s, P, g, label, frozen_peak=None):
    c, delta, a, weights, lam, u, opt = solve(s, P, g)
    r = {h: c*u[g(h)]/a[g(h)] for h in P}
    if frozen_peak is not None:
        r, old = frozen_peak
        u = {sum(h): T**sum(h)*r[h]/c for h in P}
        b = Q(729, 1586)
        assert u == {0: b, 1: s, 2: Q(64, 1586)}
        opt = (3+((float((1+2*b)*(1+2*s))**0.5+2*float((1-b)*(1-s))**0.5)/3)**2)/4
    root, forward = pulses(P, r)
    assert root == s
    peak = tensor(X(s), slots[0], slots[0]).reshape(3, 3, D, D)
    run(peak, forward)
    expected = {h: float(P[h])**0.5*tensor(X(r[h]), slots[h[0]], slots[h[1]])
                .reshape(3, 3, D, D) for h in P}
    close(peak, sum(expected.values()))
    if frozen_peak is not None:
        close(peak, old)
    if label == 'parity' and opt == 1:
        rows = np.stack([tensor(slots[i], slots[j]) for i, j in cases], axis=1)
        run_test(peak.reshape(3, 3, D*D), lambda v:
              np.einsum('ibh,ihd->ibd', np.einsum('ibd,ihd->ibh', v, rows), rows))
    # Orthogonal sectors |z,z> after controlled copying. No sector is discarded.
    audit, joint = np.zeros(3), []
    for z, weight in weights.items():
        subset = {h: P[h]/weight for h in P if g(h) == z}
        block = sum(expected[h] for h in subset)/float(weight)**0.5
        b, backwards = pulses(subset, {h: r[h] for h in subset})
        assert b == c*u[z]
        run(block, backwards, True)
        close(block.reshape(3, -1), tensor(X(b), slots[0], slots[0]))
        restored = tensor(block[:, :, 0, 0], blank(3))
        if u[z] < delta:
            restored = apply(restored, make_gate(restored, tensor(X(s), X(u[z]/delta))))
        joint.append(float(weight)**0.5*restored)
        overlap = np.einsum('ij,ijk->ik', X(s), restored.reshape(3, 3, 3))
        audit += float(weight)*np.sum(overlap**2, axis=1)
    close(audit, opt)
    close(sum(m@m.T for m in joint), X(s)@X(s).T)
    if label == 'parity' and opt == 1:
        # Drop the unused W factor. Both blocks act identically on S.
        pair = np.array([[float(weights[0])**0.5, 0, 0, float(weights[1])**0.5]])
        source = tensor(X(s), blank(3))
        one = np.stack([joint[0], np.zeros_like(source), np.zeros_like(source), joint[1]], -1)
        close(one.reshape(3, -1), np.kron(source, pair))
        two = np.kron(one.reshape(3,3,3,4)[:, :, 0, :].reshape(3, -1), pair).reshape(3,3,4,4)
        run_test(two, lambda v: np.einsum('iab,ij->ijab', np.einsum('ijab,ij->iab', v, X(s)), X(s)))
        unwrite = make_gate(pair, blank(4)[:1])
        for axis in [1, 2]:
            m = np.moveaxis(two.reshape(9, 4, 4), axis, -1)
            m[...] = apply(m.reshape(-1, 4), unwrite).reshape(m.shape)
        close(two.reshape(3, -1), tensor(X(s), blank(4), blank(4)))
        launch = make_gate(blank(9)[:1], X(s).reshape(1, 9)/np.sqrt(3))
        close(apply(two[:, :, 0, 0].reshape(1, 9)/np.sqrt(3), launch[::-1]), blank(9)[:1])
    tag = str(lam) if frozen_peak is None else 'fixed peak'
    print(f's={str(s):>4s} {label:<9s} lambda={tag:>10s} mean fidelity={opt:.9f}')
    if label == 'parity' and opt == 1:
        assert trial(s, P, sum, 'extra log', (r, peak)) < 1
    return opt


for s, p in [(Q(1, 4), Q(1, 2)), (-Q(1, 4), Q(2, 5))]:
    delta = max(s, -2*s)
    ceiling = (1-delta)/(1-T**2)
    independent = (1-float(delta)**0.5)/float(1-T)
    print(f's={s} one={min(1,(1-delta)/(1-T))} iid pair={independent:.9f} shared pair={ceiling}')
    P = law(p)
    print(f'Independent flags at p={p}')
    assert trial(s, P, lambda h: 0, 'none') == 1
    assert (trial(s, P, lambda h: sum(h)%2, 'parity') == 1) == (s > 0)
    count = trial(s, P, sum, 'count')
    assert count < 1 and abs(count-trial(s, P, lambda h: h, 'full')) < 1e-12
    assert trial(s, {(0,0): 1-ceiling, (1,1): ceiling}, sum, 'shared') < 1
    try:
        solve(s, law(ceiling), sum)
    except ValueError:
        pass
    else:
        raise AssertionError('independent flags at shared ceiling must fail')
print('11 two-pulse runs, each with 3 inputs. Peak vectors, recovery and scores checked to 1e-10.')
print('Positive parity example also checked for two mark pairs, coherent tests, retraction and unlaunch.')

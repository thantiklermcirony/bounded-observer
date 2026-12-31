"""Synthetic tests of reference return. Python 3.10+, NumPy, optional SciPy."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod

import numpy as np

SIGNS = (-1, 1)


def coin(x, m):
    return (1 + x*m) / 2


def law(z, m):
    return prod(coin(x, m) for x in z)


def relative(k, s):
    result = {}
    for z in product(SIGNS, repeat=k):
        a, b = law(z, s), law(z, -s)
        if a + b:
            result[z] = ((a+b)/2, (a-b)/(a+b))
    return result


def frontier(info, t, L, eps):
    """Allocate the flip probability in descending order of |posterior|."""
    S = sum(w * abs(m) for w, m in info.values())
    assert 0 <= L <= S and 0 < t <= 1
    gap = (1-t*t) * L / 2
    f = F = Q(0)
    flips = {}
    for mag in sorted({abs(m) for w, m in info.values()}, reverse=True):
        members = [z for z, (w, m) in info.items() if abs(m) == mag]
        mass = sum(info[z][0] for z in members)
        take = min(mass, eps/t-f, (gap-t*f-F)/(mag+t))
        assert take >= 0
        for z in members:
            flips[z] = take/mass
        f += take
        F += take*mag
    assert t*f <= eps and t*f <= gap-F
    alpha = (L-F)/(S-F) if S != F else Q(0)
    assert 0 <= alpha <= 1
    return max(t*f, gap-F), t*f, flips, alpha


def direct(info, s, t, flips, alpha):
    """Generate (H,Y,W') via the actual B and target sectors."""
    out = defaultdict(Q)
    for h, b in product(SIGNS, repeat=2):
        for z, (w, eta) in info.items():
            x = tuple(b*j for j in z)
            prob = coin(b, t) * law(x, h*s) / 2
            sign = (eta > 0) - (eta < 0)
            for y in SIGNS:
                out[h, y, -b] += prob*flips[z]*coin(y, Q(sign))
                out[h, y, b] += prob*(1-flips[z])*coin(y, sign*alpha)
    return out


def audit(out, t, L, delta, marginal, r=Q(2, 5)):
    assert sum(out.values()) == 1
    assert sum(h*y*p for (h, y, b), p in out.items()) == t*L
    assert abs(sum(b*p for (h, y, b), p in out.items()) - t)/2 == marginal
    residual = {}
    for h, y, b in product(SIGNS, repeat=3):
        p = sum(out[h, y, c] for c in SIGNS)
        residual[h, y, b] = out[h, y, b] - p*coin(b, t)
    assert sum(map(abs, residual.values()))/2 == delta
    if marginal == 0:
        assert all(sum(residual[h, y, b] for h in SIGNS) == 0
                   for y, b in product(SIGNS, repeat=2))
        assert delta == (1-t*t)*L/2
        # The verification pair is either calibrated (H supplied) or
        # another target with the same hidden H (H never supplied).
        calibrated = sum(abs(sum(residual[h, y, b]*coin(a*b, r) for b in SIGNS))
                         for h, y, a in product(SIGNS, repeat=3))/2
        same_task = sum(abs(sum(residual[h, y, b]*coin(a*b, r*h)
                                for b, h in product(SIGNS, repeat=2)))
                        for y, a in product(SIGNS, repeat=2))/2
        assert calibrated == same_task == r*delta


def two_labels(s, t, same):
    """Compare direct parity decisions for two independent fair targets."""
    out = defaultdict(Q)
    for h, g, x, z, b, c in product(SIGNS, repeat=6):
        joint = coin(b, t) * (int(c == b) if same else coin(c, t))
        out[h, g, x*b, z*c, b] += joint * coin(x, h*s) * coin(z, g*s) / 4
    assert sum(out.values()) == 1
    both = sum(p for (h, g, y, v, b), p in out.items() if y == -h and v == -g)
    if same:
        marginal = {(h, g, y, v): sum(out[h, g, y, v, b] for b in SIGNS)
                    for h, g, y, v in product(SIGNS, repeat=4)}
        delta = sum(abs(p - marginal[h, g, y, v]*coin(b, t))
                    for (h, g, y, v, b), p in out.items()) / 2
        bias = sum(abs(p-marginal[-h, -g, y, v])
                   for (h, g, y, v), p in marginal.items()) / 2
        assert delta == (1-t*t)*bias/(2*t)
        assert both == (1-2*s*t+s*s)/4
    else:
        assert both == ((1-s*t)/2)**2
    return both


def lp(info, s, t, L, eps):
    """Independent linear program over every joint report and flip kernel."""
    from scipy.optimize import linprog
    zs = list(info)
    choices = list(product(zs, SIGNS, SIGNS))
    # First coordinates are kernel entries, then eight absolute-value slacks.
    size = len(choices) + 8
    obj = np.zeros(size)
    obj[-8:] = .5
    equal = np.zeros((len(zs)+1, size))
    rhs = np.ones(len(zs)+1)
    rhs[-1] = t*L
    marginal = np.zeros(size)
    atoms = list(product(SIGNS, repeat=3))
    difference = np.zeros((8, size))
    for i, (z, y, c) in enumerate(choices):
        equal[zs.index(z), i] = 1.
        for h, b in product(SIGNS, repeat=2):
            weight = float(coin(b, t) * law(z, s*h*b) / 2)
            equal[-1, i] += weight*h*y
            marginal[i] += weight*(b*c-float(t))
            for v in SIGNS:
                difference[atoms.index((h, y, v)), i] += (
                    weight*((v == b*c)-float(coin(v, t))))
    slack = np.zeros((8, size))
    slack[:, -8:] = np.eye(8)
    inequality = np.vstack([difference-slack, -difference-slack, marginal, -marginal])
    bounds = np.r_[np.zeros(16), 2*float(eps), 2*float(eps)]
    sol = linprog(obj, inequality, bounds, equal, rhs, method="highs")
    assert sol.success, sol.message
    return sol.fun


def retained_pair(k):
    """Build all local parity projectors and trace out targets, retaining pair 0."""
    R = np.array([[0., -1.], [1., 0.]])
    W = np.kron(R, R)
    parity = []
    n = 2**k
    for i in range(1, k+1):
        p = R.copy()
        for j in range(1, k+1):
            p = np.kron(p, R if j == i else np.eye(2))
        parity.append(p)
    E = np.eye(2*n)
    projectors = {}
    for a in product(SIGNS, repeat=k):
        p = E
        for ai, op in zip(a, parity):
            p = p @ ((E+ai*op)/2)
        assert np.array_equal(p @ p, p)
        projectors[a] = p
    assert np.array_equal(sum(projectors.values()), E)
    count = 0
    for b in SIGNS:
        ref = (np.eye(4)+b*W)/4
        for x in product(SIGNS, repeat=k):
            density = ref.copy()
            for xi in x:
                density = np.kron(density, (np.eye(4)+xi*W)/4)
            indices = list(range(0, 2*k+2, 2))+list(range(1, 2*k+2, 2))
            perm = indices + [j+2*k+2 for j in indices]
            density = density.reshape([2]*(4*k+4)).transpose(perm).reshape(density.shape)
            for a, pa in projectors.items():
                for g, pg in projectors.items():
                    p = np.kron(pa, pg)
                    post = (p @ density @ p).reshape([2, n, 2, n]*2)
                    pair = np.einsum('iajbkalb->ijkl', post).reshape(4, 4)
                    ok = all(aj*gj == b*xi for aj, gj, xi in zip(a, g, x))
                    assert np.array_equal(pair, ref * int(ok) / n)
                    count += 1
    return count


def run():
    try:
        import scipy
    except ImportError:
        scipy = None
    print("Dyadic matrix checks of the retained reference, including zero branches:",
          sum(retained_pair(k) for k in range(1, 4)))
    print("Both guesses wrong at s = t = 3/5, reused vs fresh:",
          *(float(two_labels(Q(3, 5), Q(3, 5), same)) for same in (True, False)))
    exact = numerical = 0
    worst = 0.
    for k, s, t in product(range(1, 6), map(Q, ['0', '1/3', '3/5', '1']),
                           map(Q, ['1/5', '3/5', '1'])):
        info = relative(k, s)
        S = sum(w*abs(m) for w, m in info.values())
        for share, eps in product(map(Q, ['0', '2/5', '1']), map(Q, ['0', '1/50', '1'])):
            L = S*share
            delta, marginal, flips, alpha = frontier(info, t, L, eps)
            out = direct(info, s, t, flips, alpha)
            audit(out, t, L, delta, marginal)
            if k == 1 and eps == 1:
                assert delta == (1-t*t)*t*L / (2*(t+s))
            exact += 1
            if scipy is not None and k <= 4:
                result = lp(info, s, t, L, eps)
                worst = max(worst, abs(result - float(delta)))
                numerical += 1
    print("Exact rational attainable points checked:", exact)
    if scipy is not None:
        assert worst < 1e-8
        print(f"Independent SciPy {scipy.__version__} LP checks: {numerical}, max error < 1e-8")
    else:
        print("SciPy absent. Skipped independent LP checks.")
    print("s = t = 3/5, retaining all possible decision bias")
    print(" k    success      exact return    budget 1/50   unrestricted")
    for k in (1, 2, 3, 4, 5, 9):
        t = s = Q(3, 5)
        info = relative(k, s)
        S = sum(w*abs(m) for w, m in info.values())
        distances = [frontier(info, t, S, e)[0] for e in [Q(0), Q(1, 50), Q(1)]]
        print(f"{k:2}  {float((1+t*S)/2):.9f}   " +
              "    ".join(f"{float(d):.9f}" for d in distances))


if __name__ == '__main__':
    run()

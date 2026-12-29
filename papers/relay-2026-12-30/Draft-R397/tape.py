"""R397. Deterministic input labels, simulated quantum outcomes, no reset.
Python 3 and NumPy. The seed is used only for Born-rule draws.
"""
from itertools import product
from math import log, sqrt
import numpy as np


def cycle(l):
    """Binary de Bruijn cycle by a tour through (l-1)-bit vertices."""
    stack, used, out = [0], np.zeros(2**(l-1), dtype=int), []
    while stack:
        v = stack[-1]
        if used[v] < 2:
            stack.append((2*v+used[v]) % len(used))
            used[v] += 1
        else:
            out.append(stack.pop() % 2)
    a = np.array(out[1:][::-1])
    masks = sum(np.roll(a, -i)*(1 << i) for i in range(l))
    assert np.array_equal(np.sort(masks), np.arange(2**l))
    return a


def entropy(p):
    return -sum(x*log(x) for x in p if x > 0.)


def h(x):
    return entropy([x, 1-x])


def trap(s):
    # Every command gives a cyclic shift between two reads of diag(+,+,-).
    # Both have the same effect for agreement, but the incoming state cycles.
    agree = np.arange(len(s)) % 3 == 0
    return np.array([np.mean(agree[s == j]) for j in (0, 1)])


def check_information(c, l):
    # A qubit is rotated about Y by a command-specific angle, then Z is
    # measured projectively. The resulting sign is the next incoming state.
    s = np.tile(c, 3)
    n = len(s)
    cosines = np.cos(2*np.array([.23, .88]))
    rng = np.random.default_rng(397)
    signs = np.ones(n+1)
    for i, a in enumerate(s):
        prob = (1+signs[i]*cosines[a])/2
        signs[i+1] = 1 if rng.random() < prob else -1
    initial, final = signs[:-1], signs[1:]
    print("Persistent qubit. Selected word, observed plus, common-state prediction, bound")
    words = ["0", "1", "01", "101"]
    B = log(4*len(words)*l*l/.01)
    for w in words:
        r = len(w)
        select = np.logical_and.reduce([np.roll(s, -j) == int(a)
                                        for j, a in enumerate(w)])
        p = np.mean(select)
        assert p == 2.**(-r)
        chosen = select.copy()
        if r > 1:
            chosen[-(r-1):] = False
        y = np.sum(np.roll(final, 1-r)[chosen] == 1)/(n*p)
        coeff = np.prod([cosines[int(a)] for a in w])
        predicted = (1+initial.mean()*coeff)/2
        bound = (sqrt(r*log(2)/(2*p*(l-r+1))) + sqrt(l*B/(2*n*p))
                 + sqrt(l*B/(2*n)) + l*(1+1/p)/n)
        assert abs(y-predicted) < bound
        print("%3s   %.6f   %.6f   %.6f" % (w, y, predicted, bound))
    print("Window length, sum of predicted-state informations, upper bound (nats)")
    for r in (1, 2, 3):
        predicted = initial.copy()
        masks = sum(np.roll(s, -j)*(1 << j) for j in range(r))
        info = 0.
        for ell in range(l-r+1):
            prob = (1+predicted)/2
            labels = np.roll(masks, -ell)
            cond = np.bincount(labels, weights=prob)/(n/2**r)
            info += h(prob.mean())-np.mean([h(z) for z in cond])
            predicted *= cosines[np.roll(s, -ell)]
        assert -1e-11 < info < r*log(2)+1e-10
        print("%d     %.7f     %.7f" % (r, info, r*log(2)))


def blocks(c):
    # The two linked examples of R396 Fringes section 5. Commands 0 and 1
    # are an uninterrupted quarter fringe and a three-read midpoint test.
    I, X, Z = np.eye(2), np.eye(2)[::-1], np.diag([1., -1.])
    eye = np.eye(4)
    q1, q2 = np.kron(Z, I), np.kron(I, Z)
    good = (np.kron(X, I)+np.kron(Z, X))/sqrt(2)
    bad = (X+Z)/sqrt(2)
    def joint(a, b):
        return np.block([[a, np.zeros_like(a)], [np.zeros_like(a), b]])
    def step(angle):
        u = np.cos(angle)*I - 1j*np.sin(angle)*bad
        return joint(np.cos(angle)*eye - 1j*np.sin(angle)*good, np.kron(u,u))
    k = {i:joint((eye+i*q1)/2, (eye+i*q1)/2) for i in (-1, 1)}
    l = {i:joint((eye+i*q2)/2, (eye+i*q2)/2) for i in (-1, 1)}
    u, v = step(np.pi/4), step(np.pi/2)
    def test(mid):
        ops, scores = [], []
        for a, b in product((-1, 1), repeat=2):
            for j in ((-1, 1) if mid else (1,)):
                ops.append(k[b] @ (v @ l[j] @ v if mid else u) @ k[a])
                scores.append(a*b)
        effects = [op.conj().T @ op for op in ops]
        assert np.linalg.norm(sum(effects)-np.eye(8)) < 1e-11
        expected = joint(0*eye, eye) if mid else .5*np.eye(8)
        assert np.linalg.norm(sum(t*e for t, e in zip(scores,effects))-expected) < 1e-11
        return np.array(ops), np.array(scores)
    tests = [test(False), test(True)]
    print("Two-block pure superposition, initial weights 1/2 each")
    print("Ensemble correlations 0.5 and 0.5. Twelve independent simulated histories")
    print("tape, uninterrupted correlation, midpoint correlation, final good weight")
    rng = np.random.default_rng(3972)
    seen = set()
    for run in range(12):
        state = np.zeros(8, complex)
        state[0] = state[4] = 1/sqrt(2)
        totals = np.zeros(2)
        for a in c:
            ops, scores = tests[a]
            paths = ops @ state
            mass = np.sum(abs(paths)**2, axis=1)
            j = np.searchsorted(np.cumsum(mass), rng.random()*mass.sum(), side="right")
            state = paths[j]/sqrt(mass[j])
            totals[a] += scores[j]
        first, middle = totals/np.bincount(c)
        weight = np.linalg.norm(state[:4])**2
        assert abs(first-.5) < .1 and abs(middle-(1-weight)) < .1
        seen.add(round(weight))
        print("%d     %.7f     %.7f     %.7f" % (run+1, first, middle, weight))
    assert seen == {0, 1}


if __name__ == "__main__":
    order = 12
    tape = cycle(order)
    print("Binary cycle order 12. All 4096 length-12 words occur once")
    periodic = trap(np.tile([0,1,1], len(tape)))
    spread = trap(np.tile(tape, 3))
    assert np.allclose(periodic, [1,0]) and np.allclose(spread, [1/3,1/3])
    print("Cyclic qutrit, conditional agreement rates at 12288 commands")
    print("period 011  %.7f %.7f" % tuple(periodic))
    print("order 12    %.7f %.7f" % tuple(spread))
    check_information(tape, order)
    blocks(tape)

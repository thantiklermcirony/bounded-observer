"""Nine momentum modes, two closed exchange models. Fraction checks and twin evolution."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import numpy as np

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def plus(x, y, r=1):
    return tuple(a+r*b for a, b in zip(x, y))

def shell(p):
    z = 9+dot(p, p)
    e = F(isqrt(z.numerator), isqrt(z.denominator))
    assert e*e == z
    return e

def move(state, b, u):
    e, p = state
    c = F(5, 4)
    assert c*c-dot(b, b) == 1
    t = dot(b, p)
    E, P = c*e+u*t, plus(p, b, u*e+t/(1+c))
    assert E > 0 and E*E-dot(P, P) == 9
    return E, P

def read(p, alt, word):
    x, y, z = p
    local = (x, (-3*x+5*y)/4, z) if alt else p
    vectors = [(1, 0, 0), (F(3, 5), F(4, 5), 0) if alt else (0, 1, 0), (0, 0, 1)]
    state = shell(local), local
    for k in word:
        b = tuple(F(3, 4)*v for v in vectors[abs(k)-1])
        u = 1 if k > 0 else -1
        nxt = move(state, b, u)
        assert move(nxt, b, -u) == state
        state = nxt
    return state[0]

def det(a, b, c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))

positive = [(3, 1, 9), (3, 9, 1), (0, 0, 4), (F(1, 6), 1, 0)]
modes = [(F(0),)*3] + [tuple(s*F(a) for a in p) for p in positive for s in [1, -1]]
joint = list(product(range(9), repeat=2))
swap = [joint.index((j, i)) if (i < 7) == (j < 7) else k for k, (i, j) in enumerate(joint)]
assert all(swap[i] == k for k, i in enumerate(swap))
assert sum(i != k for k, i in enumerate(swap)) == 44
P = [plus(modes[i], modes[j]) for i, j in joint]
assert all(P[k] == P[i] for k, i in enumerate(swap))
words = [()] + [(u*i,) for u in (1, -1) for i in (1, 2, 3)] + [(1, 2), (2, 3), (3, 1)]

def change(a):
    return [a[i]-a[k] for k, i in enumerate(swap)]

def moment(H, A, k, i, s):
    # Trace powers on marker states (upper k, lower i), unit link and common shift.
    a, b = 1000+H[k]+s*A[k], 1000+H[i]-s*A[i]
    assert min(a, b) > 1
    t, d = a+b, a*b-1
    y = [2, t]
    for _ in range(3):
        y.append(t*y[-1]-d*y[-2])
    return y[1:]

def marker(H, A):
    differences = []
    for s in (-1, 0, 1):
        diff = [F(0)]*4
        for k, i in enumerate(swap):
            actual, ref = moment(H, A, k, i, s), moment(H, A, k, k, s)
            diff = plus(diff, plus(actual, ref, -1))
        assert not any(diff[:3])
        differences.append(diff[3]/162)
    assert differences[1] == 0
    assert (differences[0]+differences[-1])/2 == dot(change(A), change(A))/81

def twin(H, A):
    # All junction modes i and all twin modes k. Simulate exactly the blocks
    # reachable from identical launches j,j, for both programmed rates.
    assert max(A)-min(A) < 100
    d = np.array(change(A), dtype=float)
    h = np.array(H, dtype=float)
    K = np.zeros((81, 4, 4))
    K[:, 1, 0] = K[:, 0, 1] = K[:, 1, 2] = K[:, 2, 1] = 1
    K[:, 1, 3] = K[:, 3, 1] = d
    for rate in [1., np.sqrt(2.)]:
        full = (2*h[:, None, None]+200)*np.eye(4)+rate*K
        w, v = np.linalg.eigh(full)
        assert w.min() > 0
        psi = np.einsum("ijk,ik->ij", v, np.exp(-.37j*w)*v[:, 0, :])
        energy = np.einsum("ij,ijk,ik->i", psi.conj(), full, psi)
        assert np.max(abs(energy-2*h-200)) < 1e-9
        assert np.max(abs(psi[:, 3]-d*psi[:, 2])) < 1e-9
        assert np.min(abs(psi[:, 2])) > 1e-8

witness = [joint.index((1, 3)), joint.index((0, 5))]
for alt in (False, True):
    changes = {}
    rejected = []
    for word in words:
        x = [read(p, False, word) for p in modes]
        y = [read(p, alt, word) for p in modes]
        X, Y = [x[i] for i, j in joint], [y[j] for i, j in joint]
        A = plus(X, Y)
        if not word:
            H = A
            assert not any(change(H))
            assert y[7]-x[7] == (F(1, 24) if alt else 0)
        dx, dy = change(X), change(Y)
        changes[word] = dx
        if any(change(A)):
            rejected.append(word)
            assert [dx[k] for k in witness] == [6, F(25, 8)]
            assert [-dy[k] for k in witness] == [6, F(19, 5)]
        marker(H, A)
        twin(H, A)
    assert rejected == ([(1, 2)] if alt else [])
    rows = [joint.index((0, k)) for k in (1, 3, 5)]
    minors = [det(*[[changes[w][k] for k in rows] for w in [(), (i,), (j,)]])
              for i, j in words[-3:]]
    assert minors == [27, 36, 27]

def gaps(r):
    return [6*(1-r), F(25, 8)-F(19, 5)*r]

assert gaps(F(365, 392)) == [F(81, 196), -F(81, 196)]
r_opt = (36+F(25, 8)*F(19, 5))/(36+F(19, 5)**2)
q = dot(gaps(r_opt), gaps(r_opt))
assert q == F(6561, 20176)
assert (1+q)**-11 < F(1, 20) < (1+q)**-10
print('Two 81-mode interactions. Each has 44 transfers and 37 fixed inputs.')
print('All laboratory energy and momentum changes vanish in total. Triple minors 27, 36, 27.')
print('20 signed fourth-moment checks and 3240 twin launch evolutions passed.')
print('Common geometry passed 10 settings. Only the ordered pair 1->2 failed in the alternate model.')
print('Independent gain ratios 25/48 and 19/30. Minimum worst normalized error 81/196.')
print('Minimum squared error sum 6561/20176. Zero-flag bound at 11 accepted per row: %.8f' % (1+q)**-11)

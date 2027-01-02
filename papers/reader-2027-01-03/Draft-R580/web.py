"""Two speeds, one autonomous finite walk. Python 3.11+ with NumPy."""
from collections import defaultdict
from itertools import product
from math import lcm
import numpy as np

W, M = 5, 31
error = [0, 1, 2, 4]


def encode(bit, syndrome):
    return 7*bit ^ error[syndrome]


def decode(word):
    bit = int(word.bit_count() >= 2)
    return bit, error.index(word ^ 7*bit)


# A basis key records position, species, Z rail, two free counters, physical
# word, A bit, B bit, B syndrome and A alarm. Other markers are fixed basis controls.
def collide(k, labels):
    x, y, v, z, u, t, w, a, b, r, alarm = k
    flag = labels.get(x)
    if flag == 'A':
        m, s = decode(w)
        a, w, v = m, encode(a, s), 3-v
        alarm ^= int(u != (2*t) % M)
    elif flag == 'B':
        m, s = decode(w)
        b, w, r, v = m, encode(b, r), s, 3-v
    elif flag is not None and v == 1:
        w ^= error[flag]
    return x, y, v, z, u, t, w, a, b, r, alarm


def axial(k, length, direction, equal):
    x, y, v, z, u, t, *rest = k
    return ((x+direction*(1 if equal else v)*(1-2*z)) % length, y, v, z,
            (u+direction*(v == 1)) % M, (t+direction*(v == 2)) % M, *rest)


def tick(vector, length, labels, inverse=False, equal=False):
    # Sparse exact amplitudes. Return twice the evolved vector, allowing the
    # two Hadamards to use integer coefficients even off the uniform beam.
    d = -1 if inverse else 1
    out = defaultdict(int)
    for k, val in vector.items():
        x, y, v, z, *rest = collide(k, labels) if inverse else axial(k, length, d, equal)
        for j in range(2):
            for h in range(2):
                l = (x, (y+d*(1 if equal else v)*(1-2*j)) % W, v, h, *rest)
                nxt = axial(l, length, -1, equal) if inverse else collide(l, labels)
                out[nxt] += (-1 if j*(z+h) % 2 else 1)*val
    return {k: v for k, v in out.items() if v}


def scale(vector, n):
    return {k: n*v for k, v in vector.items()}


def shift(vector, length, dx, dy):
    return {((x+dx) % length, (y+dy) % W, *rest): v
            for (x, y, *rest), v in vector.items()}


assert all(decode(encode(m, s)) == (m, s) for m, s in product(range(2), range(4)))
tested = 0
for label in ['A', 'B', None, 0, 1, 2, 3]:
    for v, z, w, a, b, r, alarm in product((1, 2), range(2), range(8), range(2), range(2), range(4), range(2)):
        k = 0, 0, v, z, 0, z, w, a, b, r, alarm
        assert collide(collide(k, {0: label}), {0: label}) == k
        tested += 1
print(tested, "local collision inputs including all corrupt words, involution checked")

length = 24
labels = {0: 'A', 12: 'B', 6: 2, 18: 2}
general = {(x, y, v, z, x, y, 3, 0, 1, 2, 0): (7*x+3*y-9*v+5*z)
           for x, y, v, z in product(range(length), range(W), (1, 2), range(2))
           if 7*x+3*y-9*v+5*z}
after = tick(general, length, labels)
assert sum(x*x for x in after.values()) == 4*sum(x*x for x in general.values())
assert tick(after, length, labels, True) == scale(general, 4)
for dx, dy in product(range(length), range(W)):
    moved = {(x+dx) % length: tag for x, tag in labels.items()}
    assert tick(shift(general, length, dx, dy), length, moved) == shift(after, length, dx, dy)
print("Exact inverse off the beam and all 120 joint translations checked")


def beam(x, v, z, u, t, word, a, b, r):
    return {(x, y, v, z, u, t, word, a, b, r, 0): 1 for y in range(W)}


before = beam(11, 1, 0, 0, 0, 0, 0, 0, 0)
free_after_contact = tick({collide(k, labels): v for k, v in before.items()}, length, {})
contact_after_free = tick(before, length, labels)
assert set(free_after_contact).isdisjoint(contact_after_free)
print("Contact and free propagation send an incident pulse to orthogonal outputs when reversed")


def run(D, fault, z, token, a, b, laps):
    length = 2*D
    labels = {0: 'A', D: 'B', D//2: fault, 3*D//2: fault}
    start = beam(0, 1, z, 0, 0, encode(token, 0), a, b, 0)
    state = start
    for lap in range(laps):
        for j in range(1, D+D//2+1):
            raw = tick(state, length, labels)
            assert all(v % 2 == 0 for v in raw.values())
            state = {k: v//2 for k, v in raw.items()}
            # Independent kinematic prediction at every tick.
            x = ((1-2*z)*(min(j, D)+2*max(0, j-D))) % length
            assert len(state) == W
            assert all(k[0] == x and v == 1 for k, v in state.items())
            if j == D:
                e, r = [(0, fault), (fault, fault), (fault, 0), (0, 0)][lap % 4]
                assert state == beam(D, 2, z, ((lap+1)*D) % M, (lap*D//2) % M,
                                     encode(b, e), a, token, r)
        token, a, b = a, b, token
        assert state == beam(0, 1, z, ((lap+1)*D) % M, ((lap+1)*D//2) % M,
                             encode(token, e), a, b, r)
    if laps % lcm(3, 4, M) == 0:
        assert state == start


n = 0
for D, f, z, t, a, b in product((4, 6, 8, 10, 12), range(4), *(range(2),)*4):
    run(D, f, z, t, a, b, 12)
    n += 1
print(n, "basis histories, 12 complete laps each, both spin paths and all fixed faults")
for z in range(2):
    run(8, 3, z, 1, 1, 0, 372)
print("Both paths closed exactly after 372 laps including counters and syndrome")

# The embedded timing model at A reads the pulse counters directly. Change
# only the propagation speed, leaving the same detectors and markers.
for z in range(2):
    state = beam(0, 1, z, 0, 0, 0, 0, 0, 0)
    for i in range(length):
        state = tick(state, length, labels, equal=True)
    assert all(k[0] == 0 and k[-1] == 1 and k[4:6] == (12, 12) for k in state)
print("Internal timing alarm separates the equal-speed control on the first return")

# Negative control. Different defects can corrupt a logical bit on lap 3.
fail = []
for seq in product(range(4), repeat=3):
    w, r = 0, 0
    for i, f in enumerate(seq, 1):
        k = collide((0, 0, 1, 0, 0, 0, w ^ error[f], 0, 0, r, 0), {0: 'B'})
        w, b, r = k[6], k[8], k[9]
        if b:
            fail.append((seq, i))
            break
assert len(fail) == 24 and all(i == 3 for _, i in fail)
print("Changing faults:", len(fail), "of 64 three-lap histories first fail on lap 3")

# Free propagation with continuous link phases. The station exchanges the
# two velocities preserving spin. Check a large candidate memory contribution.
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
I = np.eye(2)
V = np.diag([1., 2.])
swap = np.kron(X, I)
def free(v, x, y):
    return ((np.cos(v*y)*I+1j*np.sin(v*y)*X) @
            (np.cos(v*x)*I+1j*np.sin(v*x)*Z))
for v in (1, 2):
    for x, y in ((1., 0.), (0., 1.), (.7, -.4)):
        B = v*(x*Z+y*X)
        assert np.allclose(B@B, v*v*(x*x+y*y)*I)
        h = 1.e-6
        assert np.linalg.norm((free(v,h*x,h*y)-free(v,-h*x,-h*y))/(2j*h)-B) < 1.e-9
for p in (.01, .2, 1., 2.5):
    S = np.diag(np.exp(1j*p*np.array([1,-1,2,-2])))
    assert abs(np.linalg.norm(S@swap-swap@S, 2)-2*abs(np.sin(p/2))) < 1.e-12
for T in (X, Z):
    B = np.kron(V, T)
    C = np.kron(swap, X)
    D = 100*(X+Z)
    G = np.kron(B,I)+np.kron(np.eye(4),D)
    change = C.T@G@C-G
    assert np.allclose(np.trace(change.reshape(4,2,4,2),axis1=1,axis2=3)/2,
                       np.kron(Z,T))
print("Free speed squares 1 and 4, both contact obstructions verified")

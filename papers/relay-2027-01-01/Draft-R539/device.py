"""Finite source, joint readout, trigger, and coherent return. All inputs specified."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, sqrt
import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=3e-12)


def proj(x):
    return np.outer(x, x.conj())


def norm2(x):
    return float(np.vdot(x, x).real)


words = list(product(range(3), repeat=3))
energy = np.array(list(map(sum, words)))
offset = np.array([c-a for a, b, c in words])
labels = list(zip(energy, offset))
weights = [F(2**w.count(1), 64) for w in words]
amp = np.sqrt(np.array(weights, dtype=float))
blocks = defaultdict(list)
for i, label in enumerate(labels):
    blocks[label].append(i)
merged = np.array([blocks[label][0] for label in labels])
pairs = [b for b in blocks.values() if len(b) == 2]
assert len(blocks) == 23 and len(pairs) == 4
assert all(weights[i]*weights[j] == F(1, 32)**2 for i, j in pairs)
assert all(all(x != y for x, y in zip(words[i], words[j])) for i, j in pairs)
assert sum(2*weights[i]*weights[j]/(weights[i]+weights[j]) for i, j in pairs) == F(9, 80)
E = np.eye(27)
pair0 = {words.index((1, 0, 1)), words.index((0, 2, 0))}
single = [b for b in pairs if set(b) == pair0]
assert len(single) == 1


def prepare(common):
    # Visible words x, sealed words d, total bare energy E(x)+6-E(d).
    out = np.zeros((27, 27))
    out[np.arange(27), merged if common else np.arange(27)] = amp
    check(norm2(out), 1)
    check(out*(energy[:, None]-energy[None, :]), 0)
    return out


def clock_average(common):
    # Explicit uniform phases, used only to verify the equivalent state.
    t = 2*np.pi*np.arange(7)/7
    phase = energy[:, None]*t
    if common:
        extra = (2*energy+offset)[:, None]*t
        phase = (phase[:, :, None]+extra[:, None, :]).reshape(27, -1)
    else:
        phase = np.array(words) @ np.array(list(product(t, repeat=3))).T
    states = amp[:, None]*np.exp(1j*phase)
    return states@states.conj().T/states.shape[1]


def readout(chosen):
    plus = np.zeros((27, 27))
    minus = np.zeros_like(plus)
    for i, j in chosen:
        plus += proj(E[i]+E[j])/2
        minus += proj(E[i]-E[j])/2
    rest = E-plus-minus
    H = np.array([[1., 1.], [1., -1.]])/sqrt(2)
    X = np.eye(2)[::-1]
    U = np.kron(plus, X)+np.kron(minus, np.eye(2))+np.kron(rest, H)
    check(U.T@U, np.eye(54))
    q = np.repeat(energy, 2)
    check(U*q, q[:, None]*U)
    return U


rho = []
judge = readout(pairs)
old = readout(single)
for common in (0, 1):
    y = prepare(common)
    r = y@y.T
    rho.append(r)
    check(r, clock_average(common))
    masses = np.linalg.eigvalsh(r)
    masses = masses[masses > 1e-10]
    assert len(masses) == [27, 23][common]
    for U, expected in [(old, F(1, 2)+F(common, 32)), (judge, F(1, 2)+F(common, 8))]:
        check(norm2(U[1::2, ::2] @ y), float(expected))
    print("Mode", common, "rank", len(masses), "entropy %.10f bits" % -sum(t*log2(t) for t in masses),
          "single yes", F(1, 2)+F(common, 32), "full yes", F(1, 2)+F(common, 8))
diff = rho[1]-rho[0]
for i in range(3):
    check(np.trace(diff.reshape([3]*6), axis1=i, axis2=i+3), 0)
check(np.linalg.eigvalsh(diff), [-1/32]*4+[0]*19+[1/32]*4)
support = np.linalg.eigh(rho[1])[1][:, :4]
check(np.trace(support.T@rho[0]@support), 9/80)
print("All pair states agree. Optimal probability gap 1/8. Maximum rejection with zero false alarm 9/80.")

# A reflection prepares the matched (x,d) shell from (0,0).
# The controlled transpositions then change only d.
shell = np.equal.outer(energy, energy)
assert shell.sum() == 141
blank = np.zeros((27, 27, 2, 3, 2))
blank[0, 0, 0, 0, 0] = 1
w = np.zeros((27, 27))
w[0, 0] = 1
w -= prepare(False)
w /= sqrt(norm2(w))


def launch(state, common, inverse=False):
    x = state.copy()
    if common and inverse:
        for i, j in enumerate(merged):
            if i != j:
                x[i, [i, j]] = x[i, [j, i]]
    x -= 2*w[:, :, None, None, None]*np.einsum("ij,ijklm->klm", w, x)
    if common and not inverse:
        for i, j in enumerate(merged):
            if i != j:
                x[i, [i, j]] = x[i, [j, i]]
    return x


def measure(x):
    return np.einsum("aibj,bdjkl->adikl", judge.reshape(27, 2, 27, 2), x)


def copy(x, inverse=False):
    y = x.copy()
    # The second operation fires solely on the yes mark.
    if inverse:
        y[:, :, :, 2, :] = y[:, :, :, 2, ::-1].copy()
    for m in (0, 1):
        y[:, :, m, [0, 1+m]] = y[:, :, m, [1+m, 0]]
    if not inverse:
        y[:, :, :, 2, :] = y[:, :, :, 2, ::-1].copy()
    return y


def external(common):
    # A fresh bit retained outside the gates stores the yes/no branch.
    marked = copy(measure(launch(blank, common)))
    restored = []
    for value in (1, 2):
        selected = np.zeros_like(marked)
        selected[:, :, :, value, :] = marked[:, :, :, value, :]
        restored.append(launch(measure(copy(selected, True)), common, True))
    check(restored[0]+restored[1], blank)
    probability = sum(abs(np.vdot(blank, x))**2 for x in restored)
    expected = F(1, 2) if common == 0 else F(17, 32)
    check(probability, float(expected))
    print("Mode", common, "return with external verdict copy", expected)


def cycle(common, dwell):
    steps = [lambda x: launch(x, common), measure, copy]
    steps += [lambda x: x]*(dwell-1)
    steps += [lambda x: copy(x, True), measure, lambda x: launch(x, common, True)]
    n = dwell+5
    assert len(steps) == n
    states = [blank]
    for i, g in enumerate(steps):
        value = g(states[-1])
        check(norm2(value), 1)
        check(norm2(value[~shell]), 0)
        if i == 0:
            check(value[:, :, 0, 0, 0], prepare(common))
        states.append(value)
    check(states.pop(), blank)
    for i, g in enumerate(steps):
        check(g(states[i]), states[(i+1) % n])
    mark = np.array([[norm2(x[:, :, :, t, :]) for t in range(3)] for x in states])
    active = np.array([norm2(x[:, :, :, :, 1]) for x in states])
    check(active, mark[:, 2])
    p = .5+common/8
    check(mark, [[1., 0., 0.]]*3+[[0., 1-p, p]]*dwell+[[1., 0., 0.]]*2)
    check(mark.mean(axis=0), np.array([5, dwell*(1-p), dwell*p])/n)
    # Exact return of each stage around the ring, including the inverse gates.
    for pos in range(n):
        x = states[pos]
        for j in range(n):
            x = steps[(pos+j) % n](x)
        check(x, states[pos])
    # In the orthogonal moving orbit, the vector of constant amplitudes
    # is a stationary pure state. Orthogonal positions disappear on tracing.
    shift = np.roll(np.eye(n), 1, axis=0)
    history = np.ones(n)/sqrt(n)
    check(shift@history, history)
    check(history@np.diag(active)@history, p*dwell/n)
    # Check exact zero autocorrelations forced by the two status runs.
    for t in range(1, n):
        assert any(mark[i, 0]>.99 and mark[(i+t) % n, 0]<.01 for i in range(n))
    # Continuous hopping has two directions and a degenerate spectrum.
    h = shift + shift.T
    vals, vecs = np.linalg.eigh(h)
    check(h@history, 2*history)
    average = np.zeros(n)
    for j in range(n):
        mask = np.abs(vals-vals[j]) < 1.e-10
        if np.any(mask[:j]):
            continue
        average += (vecs[:, mask]@vecs[0, mask])**2
    r = 1 + int(n % 2 == 0)
    check(average, (n-r+n*((2*np.arange(n)) % n == 0))/n**2)
    check(average.sum(), 1.)
    check(average@active, p*(average@(1-mark[:, 0])))
    freq = vals[:, None]-vals[None, :]
    freq[abs(freq)<1.e-10] = 0
    gap = 4*np.sin(np.pi/n)**2
    assert min(abs(freq[freq!=0])) >= gap-1.e-12
    effect = vecs.T@np.diag(1-mark[:, 0])@vecs
    for tolerance in (.1, .01):
        W = 2*(n-1)/(gap*tolerance)
        for start in (0., 1.3, 2*W):
            integral = np.exp(1j*freq*(start+W/2))*np.sinc(freq*W/(2*np.pi))
            finite = np.sum(effect*integral*proj(vecs[0])).real
            assert abs(finite - average@(1-mark[:, 0])) <= tolerance
    for time in (.11, 1.91, 5.3, 13.8):
        weights_t = abs(vecs@(vecs[0, :]*np.exp(-1j*time*vals)))**2
        check(weights_t.sum(), 1.)
        check(weights_t@active, p*(weights_t@(1-mark[:, 0])))
    return sum(active)/n, average@active


for mode in (0, 1):
    external(mode)
for dwell in (1, 2, 5, 15, 31):
    (a, c), (b, d) = [cycle(common, dwell) for common in (0, 1)]
    check(b-a, dwell/(8*(dwell+5)))
    n = dwell+5
    count = sum((2*i) % n == 0 for i in range(3, 3+dwell))
    gap = F(dwell*(n-1-int(n % 2 == 0))+n*count, 8*n*n)
    check(d-c, float(gap))
    print("Dwell", dwell, "period", n, "stationary actuator gap", F(dwell, 8*n),
          "continuous time mean gap", gap)
print("Energy-six shell 141 directions before tapes and controller. Returns exact to numerical tolerance.")

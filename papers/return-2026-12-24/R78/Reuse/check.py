"""R78. Fresh and reused apparatus, signed parity identification and controls."""
import itertools as it
from fractions import Fraction as F
from math import comb, cos, pi, sin, sqrt

import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

I = np.eye(2)
X = np.diag([1., -1.])
Z = np.array([[0., 1.], [1., 0.]])
Y = -1j*Z@X
P = (I, X, Z, Y)
SIGNS = (1, -1)
LEVELS = np.array([1, 2, 3, 0, 1, 2])
H = np.diag(LEVELS)
MID = np.diag([0., 1., 0.])


def check(a, b):
    np.testing.assert_allclose(a, b, atol=5e-12, rtol=5e-12)


def adj(a):
    return a.conj().T


def phase(phi):
    return np.diag(np.exp(.5j*phi*np.array([1., -1.])))


def density(vec):
    return vec[:, None]@vec.conj()[None, :]


def beta(phi=0):
    return np.array([.5, 1/sqrt(2), .5])*np.exp(1j*phi*np.arange(3))


def actual(angle):
    # Physical swaps |+,0,0> <-> |-,1,1> and |-,2,0> <-> |+,1,1>.
    K = np.zeros((12, 12), complex)
    for i, j in [(0, 9), (10, 3)]:
        K[i, j] = K[j, i] = 1
    free = np.kron(H, I)
    ham = free+(np.eye(12)+K)/4
    energies, modes = np.linalg.eigh(ham)
    assert min(energies) > 0
    U = (modes*np.exp(-2j*pi*energies))@adj(modes)
    check(U, -1j*(np.eye(12)-K@K-1j*K))
    check(U@free, free@U)
    c = 1j*np.exp(1j*angle)
    B = np.array([[0, c], [c.conjugate(), 0]])
    T = U.reshape(6, 2, 6, 2)
    ops = {}
    for s in SIGNS:
        bra = np.array([1, s*c])/sqrt(2)
        check(bra@B, s*bra)
        A = np.einsum("b,ibj->ij", bra, T[:, :, :, 0])
        check(A@H, H@A)
        ops[s] = [A]
    return ops


def fresh(ops, phi=0):
    return {s: list(np.einsum("irjk,k->rij", ops[s][0].reshape(2, 3, 2, 3), beta(phi)))
            for s in SIGNS}


def branch(ops, s, rho):
    return sum(M@rho@adj(M) for M in ops[s])


def map4(ops, signed):
    def output(A):
        return sum((s if signed else 1)*branch(ops, s, A) for s in SIGNS)
    arr = np.array([[np.trace(e@output(u))/2 for u in P] for e in P])
    check(arr.imag, 0)
    return arr.real


def channel_test(ops, angle):
    E, D = map4(ops, False), map4(ops, True)
    a, b = cos(angle)/sqrt(2), sin(angle)/sqrt(2)
    check(E, np.diag([1, .5, .75, .25]))
    check(D, [[0, 0, a, 0], [0, 0, 0, b], [a, 0, 0, 0], [0, -b, 0, 0]])
    return E, D


def logical(ops):
    # Copy each 2x2 Kraus operator into both total-energy doublets.
    code = {}
    for s in SIGNS:
        code[s] = []
        for j, M in enumerate(ops[s]):
            A = np.zeros((6, 6), complex)
            for k in (1, 2):
                ids = np.where(LEVELS == k)[0]
                A[np.ix_(ids, ids)] = M
            if j == 0:
                A[2, 2] = A[3, 3] = 1/sqrt(2)
            check(H@A, A@H)
            code[s].append(A)
    check(sum(adj(M)@M for mats in code.values() for M in mats), np.eye(6))
    return code


def terminal_only(ops):
    return {s: [L@K/sqrt(2) for K in Ks for L in (I, X)] for s, Ks in ops.items()}


def partial(rho):
    return np.einsum("ikjk->ij", rho.reshape(2, 3, 2, 3))


def run(devices, x, turns=(), battery=None, reset=None, diagonal=False):
    """All histories for energy input x, stopping with the signal energy."""
    wire = (I+x*X)/2
    state = wire if battery is None else np.kron(wire, battery)
    data = {(): state}
    for j, ops in enumerate(devices):
        if j:
            if reset is not None:
                data = {h: np.kron(partial(q), reset) for h, q in data.items()}
            gate = phase(turns[j-1] if len(turns) else 0)
            if battery is not None:
                gate = np.kron(gate, np.eye(3))
            data = {h: gate@q@adj(gate) for h, q in data.items()}
        data = {h+(s,): branch(ops, s, q) for h, q in data.items() for s in SIGNS}
        if diagonal:
            for q in data.values():
                check(partial(q)[0, 1], 0)
    out = {}
    for h, q in data.items():
        q = q if battery is None else partial(q)
        for t, val in zip(SIGNS, np.diag(q)):
            assert val.real > -5e-13 and abs(val.imag) < 5e-13
            out[h, t] = val.real
    check(sum(out.values()), 1)
    return out


def stat(data, word):
    p, pt = 0., 0.
    for (h, t), weight in data.items():
        factor = np.prod([s for s, d in zip(h, word) if d == "D"])
        p += weight*factor
        pt += weight*factor*t
    return np.array([p, pt])


def block(dists, word):
    return np.column_stack([stat(dists[x], word) for x in SIGNS])@np.array([[1, 1], [1, -1]])/2


def predicted(word, a=.5, b=.5):
    marked = [i for i, letter in enumerate(word) if letter == "D"]
    if len(marked) % 2:
        return np.zeros((2, 2))
    d = len(marked)//2
    g = sum(j-i-1 for i, j in zip(marked[::2], marked[1::2]))
    return np.diag([a**(2*d)*.75**g, (-b*b)**d*.25**g*.5**(len(word)-2*d-g)])


def pair_table(physical, meter, hidden):
    control = terminal_only(meter)
    for s in SIGNS:
        for T in (I, X):
            for H0 in P:
                check(np.trace(T@branch(meter, s, H0)), np.trace(T@branch(control, s, H0)))
    print("Two uses with high energy input. Entries are mean parity, parity times energy, energy.")
    rows = [
        ("fresh aligned", meter, {}, (.25, -.25, .25)),
        ("unchanged swap", physical, dict(battery=density(beta())), (0, 0, .5)),
        ("renewed swap", physical, dict(battery=density(beta()), reset=density(beta())), (.25, -.25, .25)),
        ("dephased", control, {}, (0, 0, .25)),
        ("hidden logical", hidden, dict(battery=MID, diagonal=True), (.25, -.25, .25)),
        ("logical cut", hidden, dict(battery=MID, reset=MID), (0, 0, .25))]
    for name, device, kw, expected in rows:
        for x in SIGNS:
            d = run([device]*2, x, **kw)
            check([*stat(d, "DD"), stat(d, "EE")[1]], np.array(expected)*[1, x, x])
        print(f"{name:<17} {expected[0]:+.2f} {expected[1]:+.2f} {expected[2]:+.2f}")


def probes(physical, meter, hidden):
    ops = [meter]*6
    count = 0
    for n in range(1, 7):
        outs = {x: run(ops[:n], x) for x in SIGNS}
        for letters in it.product("DE", repeat=n):
            word = "".join(letters)
            check(block(outs, word), predicted(word))
            count += 1
        for turns in ([], [.37, pi/2, -.64, .25, 1.28][:n-1]):
            for x in SIGNS:
                ordinary = run(ops[:n], x, turns)
                code = run([hidden]*n, x, turns, battery=MID, diagonal=True)
                check(list(code.values()), list(ordinary.values()))
                spent = run([physical]*n, x, turns, battery=density(beta()))
                check(stat(spent, "E"*n), [1, x/2])
                if n >= 2:
                    check(stat(spent, "D"*n), 0)
    print(f"Verified {count} parity blocks from full sign histories through six uses.")
    print("Hidden logical model matched every tested history, including unannounced phase turns.")
    for phi in (0., .28, pi/2, -1.56):
        pair = {x: run([meter, meter], x, [phi]) for x in SIGNS}
        check(block(pair, "DD"), np.array([[cos(phi), sin(phi)], [sin(phi), -cos(phi)]])/4)
        # Common phase and independent phase randomization.
        varied = [fresh(physical, k*pi/2) for k in range(4)]
        for x in SIGNS:
            same = [run([a, a], x, [phi]) for a in varied]
            for trial in same:
                check(list(trial.values()), list(pair[x].values()))
            separate = [stat(run([a, b], x, [phi]), "DD") for a in varied for b in varied]
            check(np.mean(separate, axis=0), 0)
    print("Phase scan, common random phase and independent phase erasure checks passed.")


def choi(M):
    return sum(M[i, j]*np.kron(P[j].T, P[i]) for i in range(4) for j in range(4))/2


def positivity(E, D):
    # Similarity leaves all accessible words unchanged. In general CP fails.
    for g in (np.diag([1., 1.]), np.diag([1., -1.]), np.diag([1.2, .8]),
              np.array([[1., .3], [0., 1.]])):
        T = np.eye(4)
        T[2:, 2:] = g
        e, d = [T@M@np.linalg.inv(T) for M in (E, D)]
        check((d@d)[:2, :2], predicted("DD"))
        check((d@e@d)[:2, :2], predicted("DED"))
        check((d@d@d)[:2, :2], 0)
        J, K = choi(e), choi(d)
        assert np.linalg.norm(adj(J)-J) < 1e-12
        low = min(np.linalg.eigvalsh(J+s*K).min() for s in SIGNS)
        if g[0, 1]:
            assert np.linalg.eigvalsh(J).min() < -1e-5
        else:
            # Bell state for the null direction of J and the adjacent X state.
            Xvec, Yvec = [A.T.flatten()/sqrt(2) for A in (X, Y)]
            check(J@Yvec, 0)
            a, b, A, B = d[0, 2], d[1, 3], d[2, 0], -d[3, 1]
            check(np.vdot(Xvec, K@Yvec), (1j*(a-A)+(b-B))/2)
        if np.allclose(g@g.T, I):
            assert low > -1e-12
        else:
            assert low < -1e-5
    print("Non-orthogonal and unequal-gain similarity countermodels failed positivity as predicted.")


def resource(physical, meter):
    # Coherent triple split into orthogonal total-energy sectors.
    b = beta()
    vec = np.kron(np.kron(b, b), b)
    total = np.array([sum(j) for j in it.product(range(3), repeat=3)])
    sectors = np.array([vec*(total == k) for k in range(7)])
    weights = np.array([comb(6, n)/64 for n in range(7)])
    check((sectors@adj(sectors)), np.diag(weights))
    twirl = sum(density(row) for row in sectors)
    check(np.diag(total)@twirl, twirl@np.diag(total))
    check(np.trace(twirl), 1)
    # Test the actual mixed state, including correlations between fresh slots.
    A = {s: physical[s][0].reshape(2, 3, 2, 3) for s in SIGNS}
    for x in SIGNS:
        target = run([meter]*3, x)
        for h in it.product(SIGNS, repeat=3):
            state = np.zeros((2, 2), complex)
            for row in sectors:
                v = np.zeros((2, 3, 3, 3), complex)
                v[(1-x)//2] = row.reshape(3, 3, 3)
                for s in h:
                    v = np.einsum("jkrs,rstu->jtuk", A[s], v)
                B = v.reshape(2, -1)
                state += B@adj(B)
            check(np.diag(state), [target[h, t] for t in SIGNS])
    print("Joint fixed-energy sectors of three fresh slots reproduce all three-use probabilities.")
    print("Sector weights over 64:", [comb(6, n) for n in range(7)])


def attenuation(ops, before, after):
    def random_phase(t):
        return (sqrt((1+t)/2)*I, sqrt((1-t)/2)*X)
    return {s: [L@M@R for L in random_phase(after) for M in ks for R in random_phase(before)]
            for s, ks in ops.items()}


def noisy_gauge(meter):
    gauges = [(.64, 1.), (.8, .8), (1., .64)]
    turns = [.5, -.3, pi/2]
    ref = {}
    for p, q in gauges:
        noisy = attenuation(meter, p, q)
        E, D = map4(noisy, False), map4(noisy, True)
        check(E, np.diag([1, .5, .75*p*q, .25*p*q]))
        check(D, [[0, 0, .5*p, 0], [0, 0, 0, .5*p], [.5*q, 0, 0, 0], [0, -.5*q, 0, 0]])
        for x in SIGNS:
            d = run([noisy]*4, x, turns)
            if x not in ref:
                ref[x] = list(d.values())
            check(list(d.values()), ref[x])
    print("Noisy gain pairs (0.32,0.50), (0.40,0.40), (0.50,0.32) agreed on interleaved phase runs.")


def fourth():
    # Four-use identity on general real block maps, without CP.
    rng = np.random.default_rng(7812)
    for _ in range(100):
        D = rng.standard_normal((4, 4))/4
        B, C = D[:2, 2:], D[2:, :2]
        A, U, V, W = [np.linalg.matrix_power(D, k)[:2, :2] for k in range(1, 5)]
        R = U-A@A
        L = V-A@A@A-A@R-R@A
        check(R, B@C)
        check(W, U@U+A@R@A+A@L+L@A+L@np.linalg.inv(R)@L)
    e = F(1, 100)
    r = F(1, 4)+e+e**2
    f = e+e**3+2*e*r
    delta = e*(F(1, 2)+e)+e**2*r+2*e*f+f**2/(F(1, 4)-e-e**2)
    assert delta < F(64, 10000)
    print(f"Four-use identity passed on 100 block maps. At error 0.01, bound {float(delta):.9f}.")


if __name__ == "__main__":
    for angle in (0., .17, pi/4, -.45, pi/2):
        channel_test(fresh(actual(angle)), angle)
    physical = actual(pi/4)
    meter = fresh(physical)
    hidden = logical(meter)
    E, D = channel_test(meter, pi/4)
    pair_table(physical, meter, hidden)
    probes(physical, meter, hidden)
    positivity(E, D)
    resource(physical, meter)
    noisy_gauge(meter)
    fourth()

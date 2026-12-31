"""Deterministic synthetic checks for Motion.md. Python 3 with NumPy."""
import numpy as np
from functools import reduce
from itertools import product


def tensor(*args):
    return reduce(np.kron, args)


def adj(x):
    return x.conj().T


def bracket(x, y):
    return x @ y - y @ x


def unitary(h, t):
    energies, v = np.linalg.eigh(h)
    return (v * np.exp(1j*t*energies)) @ adj(v)


def evolve(u, a):
    return u @ a @ adj(u)


I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
R = (X + 1j*Y)/2
axes = [I, X, Y, Z]
eye = np.eye(3)
chi = np.diag([1., 1., -1.])
fall = np.outer(eye[0], eye[1])
flip = np.outer(eye[0], eye[2])
rng = np.random.default_rng(501)


def faithful(d):
    v = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    w = v @ adj(v) + d*np.eye(d)
    return w/np.trace(w)


def generator(h, jumps):
    def f(a):
        result = 1j*bracket(h, a)
        for j in jumps:
            q = adj(j) @ j
            result += adj(j) @ a @ j - (a @ q + q @ a)/2
        return result
    return f


def increment(L, a, t):
    # Taylor expansion for a short lag. Form the difference directly.
    term = a
    delta = np.zeros_like(a, dtype=complex)
    for k in range(1, 25):
        term = L(term)*t/k
        delta += term
    assert np.linalg.norm(term) < 1e-25
    return delta


def gram(state, v, w):
    # Real part equals the expectation of the symmetrized product.
    return sum(np.trace(state @ a @ b).real for a, b in zip(v, w))


def record(site, state, L, t):
    raw = [tensor(m, I, chi) if site == 0 else tensor(I, m, chi)
           for m in [X, Y, Z]]
    even = [-1j*raw[(a+1) % 3] @ raw[(a+2) % 3] for a in range(3)]
    assert np.allclose(even[0] @ even[1], 1j*even[2])
    assert np.allclose(-1j*raw[0] @ raw[1] @ raw[2], tensor(I, I, chi))
    words = {p: tensor(axes[p[0]], axes[p[1]], eye)
             for p in product(range(4), repeat=2) if p[site]}
    columns = [[1j*bracket(P, a) for a in raw] for P in words.values()]
    g = np.array([[gram(state, u, v) for u in columns] for v in columns])
    assert np.linalg.eigvalsh(g).min() > 0
    if np.allclose(state, np.eye(12)/12):
        np.testing.assert_allclose(g, 8*np.eye(12))
    delta = [increment(L, a, t) for a in raw]
    d2 = -2*gram(state, raw, delta)
    if abs(d2) < 1e-22:
        assert all(np.linalg.norm(a) < 1e-18 for a in delta)
        return None
    assert d2 > 0
    b = np.array([gram(state, u, delta) for u in columns])/np.sqrt(d2)
    coefficients = np.linalg.solve(g, b)
    return b @ coefficients, dict(zip(words, coefficients)), np.sqrt(d2)/t


def check_records():
    # The generator can relax the unobserved multiplicity space. The states
    # need not be stationary and need not agree at different sites.
    h = (0.6*tensor(Z, I, eye) + 0.21*tensor(I, X, eye)
         - 0.42*tensor(X, Y, eye) + 0.78*tensor(Z, Z, eye)
         + tensor(I, I, np.diag([0.1, 0.4, -0.5])))
    hidden_jump = tensor(I, I, fall)
    L = generator(h, [hidden_jump])
    states = [faithful(12), faithful(12)]
    times = [2e-6, 7e-7]
    readings = [record(i, states[i], L, times[i]) for i in range(2)]
    p, q = [x[0] for x in readings]
    assert abs(p - 1) < 1e-7 and abs(q - 1) < 1e-7
    for prob, table, c in readings:
        assert abs(table[1, 2]*c + 0.42) < 3e-6
        assert abs(table[3, 3]*c - 0.78) < 3e-6
    ratios = [readings[0][1][pair]/readings[1][1][pair]
              for pair in [(1, 2), (3, 3)]]
    assert abs(ratios[0] - ratios[1]) < 1e-5
    print(f"Preserved probes, two resets: p = {p:.9f}, {q:.9f}")
    print(f"Relative scale from XY and ZZ: {ratios[0]:.6f}, {ratios[1]:.6f}")
    trace = np.eye(12)/12
    quiet = generator(tensor(Z, I, eye), [hidden_jump])
    assert record(1, trace, quiet, times[0]) is None
    assert abs(record(0, trace, quiet, times[0])[0]-1) < 1e-8
    print("Disconnected silent site identified")
    # Purely hidden motion leaves all even Pauli words fixed, but flips
    # the chirality of the raw signs.
    bad = generator(h + tensor(I, I, flip + adj(flip)), [hidden_jump])
    leakage = record(0, trace, bad, times[0])[0]
    assert 0 < leakage < 0.9
    print(f"Chirality-changing Hamiltonian: p = {leakage:.6f}")
    diss = generator(h, [tensor(I, I, flip)])
    early, late = [record(0, states[0], diss, t)[0] for t in (1e-5, 1e-4)]
    assert 0 < early < 1e-3 and abs(late/early - 10) < 0.05
    print(f"Exposed jump, p(1e-5), p(1e-4): {early:.8f}, {late:.8f}")


def check_tick():
    base = np.pi*(tensor(Z, I)+tensor(I, Z))/3
    hop = 2*np.pi*(tensor(R, adj(R))+tensor(adj(R), R))
    h = base + hop
    u = unitary(h, 1)
    assert np.allclose(u, unitary(base, 1))
    orbit = [tensor((np.sqrt(2)*X+Z)/np.sqrt(3), I)]
    for _ in range(3):
        orbit.append(evolve(u, orbit[-1]))
    assert np.allclose(orbit[0], orbit[3])
    assert np.allclose([[np.trace(a @ b)/4 for a in orbit[:3]]
                        for b in orbit[:3]], np.eye(3))
    prob = abs(unitary(h, 0.25)[1, 2])**2
    assert abs(prob-1) < 1e-12
    print(f"Same local tick, full transfer at 1/4: {prob:.9f}")
    # Nonresonant axial edge at the first allowed strength.
    h2 = 0.2*tensor(Z, I)+0.9*tensor(I, Z)+np.pi/2*tensor(Z, Z)
    u2 = unitary(h2, 1)
    assert np.allclose(u2, 1j*tensor(Z @ unitary(0.2*Z, 1),
                                     Z @ unitary(0.9*Z, 1)))
    print("Distinct angles, axial edge at pi/2 verified")
    zsum = tensor(Z, I, I)+tensor(I, Z, I)+tensor(I, I, Z)
    h0 = np.pi*zsum/3
    h3 = h0.copy()
    h3[0, 0] = h3[-1, -1] = 0
    h3[0, -1] = h3[-1, 0] = np.pi
    assert np.allclose(unitary(h0, 1), unitary(h3, 1))
    assert np.linalg.norm(bracket(zsum, h3)) > 1
    print("Three-body counterexample: same tick, occupation not conserved")


if __name__ == "__main__":
    check_records()
    check_tick()

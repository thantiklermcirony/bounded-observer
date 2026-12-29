"""Independent matrix checks for Relay.md. Python 3.10+ and NumPy.
Run with python relay.py. No downloads, data files or device inputs.
"""
import math as m
import numpy as np

SEED = 365652
rng = np.random.default_rng(SEED)
pi = m.pi
tol = 5e-11
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.])


def kron(*ops):
    out = np.array([[1.]])
    for op in ops:
        out = np.kron(out, op)
    return out


def evolve(h):
    eig, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * eig)) @ v.conj().T


def opnorm(h):
    return np.linalg.norm(h, ord=2)


def unit_vector(n):
    a = rng.standard_normal(n) + 1j * rng.standard_normal(n)
    return a / np.linalg.norm(a)


def herm(n):
    a = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    a += a.conj().T
    return a / opnorm(a)


def density(v):
    return np.outer(v, v.conj())


def tn(h):
    return np.abs(np.linalg.eigvalsh(h)).sum()


def suffix(h, size):
    """Trace out all but the last size-dimensional block."""
    d = h.shape[0] // size
    return np.trace(h.reshape(d, size, d, size), axis1=0, axis2=2)


def prefix(h, size):
    d = h.shape[0] // size
    return np.trace(h.reshape(size, d, size, d), axis1=1, axis2=3)


def s(a):
    return m.sin(min(2*a, pi/2))


def static(q):
    """Constant-generator upper bound for the bias, not the probability."""
    if q <= pi/2:
        return 4*m.cos(q/2)*(1 - m.cos(q/2))
    return m.sin(min(pi/2, m.asin(2*m.sqrt(2)-2) + q-pi/2))


def check(condition):
    if not condition:
        raise AssertionError("matrix check failed")


def initial(n):
    """Half-difference of the two computational input states on n qubits."""
    out = np.zeros((2**n, 2**n), dtype=complex)
    out[0, 0], out[2**(n-1), 2**(n-1)] = .5, -.5
    return out


def read(h):
    out = suffix(h, 2)
    return tn(out), np.trace(X @ out).real


A, B = kron(Z, Y, I), kron(I, X, Y)
D = initial(3)
check(opnorm(A@B + B@A) < tol)
print("Relay matrix checks. Entries called bias are 2P-1.")
print(f"Seed {SEED}. Test tolerance {tol:g}.")
pairs = 0
for a in np.linspace(0, 1.1, 13):
    for b in np.linspace(0, 1.35, 15):
        U = evolve(min(b, pi/4)*B) @ evolve(min(a, pi/4)*A)
        d, obs = read(U @ D @ U.conj().T)
        check(max(abs(d-s(a)*s(b)), abs(obs-d)) < tol)
        U = evolve(b*B) @ evolve(a*A)  # also compare the reversed order
        V = evolve(a*A) @ evolve(b*B)
        check(read(V @ D @ V.conj().T)[0] < tol)
        check(read(U @ D @ U.conj().T)[0] <= s(a)*s(b) + tol)
        pairs += 1
print(f"Ordered, capped and reversed two-link pairs checked: {pairs}")

chains = 0
for n in range(1, 6):
    for _ in range(8):
        q = rng.uniform(0, n*pi/4)
        costs = rng.dirichlet(np.ones(n))*q
        for budget in (costs, np.full(n, q/n)):
            T = initial(n+1)
            for i, a in enumerate(budget):
                link = kron(*([I]*i + [X if i else Z, Y] + [I]*(n-i-1)))
                u = m.cos(min(a, pi/4))*np.eye(len(T)) - 1j*m.sin(min(a, pi/4))*link
                T = u @ T @ u.conj().T
            d, obs = read(T)
            check(abs(d-m.prod(map(s, budget))) < tol and abs(obs-d) < tol)
            check(d <= s(q/n)**n + tol)
            chains += 1
print(f"Chains of one to five links checked: {chains}")

# Use random states entangled across all three parties, then a local
# encoding unitary on R. The two CL marginals are identical by construction.
segments = 0
reciprocal = 0
for trial in range(100):
    r, c, ell = 2+trial%2, 2+(trial//2)%2, 2
    n = r*c*ell
    psi = unit_vector(n)
    V = kron(evolve(herm(r)*rng.uniform(0, pi)), np.eye(c*ell))
    T = (density(psi)-density(V@psi))/2
    check(tn(suffix(T, c*ell)) < tol)
    q = rng.uniform(.001, 2.35)
    a, b = rng.dirichlet([2., 2.])*q
    ea = rng.dirichlet(np.ones(6))*a
    eb = rng.dirichlet(np.ones(6))*b
    G = T.copy()
    U = np.eye(n)
    for i, (ai, bi) in enumerate(zip(ea, eb)):
        rc = kron(herm(r*c), I)
        cl = kron(np.eye(r), herm(c*ell))
        local = (kron(herm(r), np.eye(c*ell)) + kron(np.eye(r), herm(c), I)
                 + kron(np.eye(r*c), herm(ell)))
        step = evolve(ai*rc + bi*cl + .85*local)
        U = step @ U
        G = step @ G @ step.conj().T
        x = tn(suffix(G, c*ell))
        d = tn(suffix(G, ell))
        check(x <= s(ea[:i+1].sum()) + tol)
        check(d <= s(ea[:i+1].sum())*s(eb[:i+1].sum()) + tol)
        segments += 1
    single = evolve(a*rc + b*cl + 1.4*local)
    check(tn(suffix(single @ T @ single.conj().T, ell)) <= static(q)+tol)

    # Both directions of a commutator witness. Select maximizing states
    # independently by diagonalizing the two Hermitian differences.
    vec = unit_vector(r)
    flip = kron(np.eye(r)-2*density(vec), np.eye(c*ell))
    obs = kron(np.eye(r*c), I-2*density(unit_vector(ell)))
    fwd = U.conj().T @ obs @ U
    rev = U @ flip @ U.conj().T
    w = .5*opnorm(flip @ fwd - fwd @ flip)
    check(abs(w-.5*opnorm(obs @ rev - rev @ obs)) < tol)
    for unit, control, target, width, partial in (
            (U, flip, fwd, c*ell, suffix),
            (U.conj().T, obs, rev, r*c, prefix)):
        vals, vecs = np.linalg.eigh(target-control @ target @ control)
        v = vecs[:, np.argmax(np.abs(vals))]
        diff = (density(v)-density(control@v))/2
        check(tn(partial(diff, width)) < tol)
        check(abs(abs(np.trace(diff @ target))-w) < tol)
        measured = unit @ diff @ unit.conj().T
        d = tn(suffix(measured, ell) if partial is suffix else prefix(measured, r))
        check(w <= d+tol and d <= s(a)*s(b)+tol)
        reciprocal += 1
print(f"Entangled-input overlapping segments checked: {segments}")
print(f"Entangled-input single constant evolutions checked: {segments//6}")
print(f"Forward and reverse commutator witnesses checked: {reciprocal}")

for q in np.linspace(0, pi/m.sqrt(2), 241):
    U = evolve(.5*q*(A+B))
    d, obs = read(U @ D @ U.conj().T)
    check(abs(d-m.sin(q/m.sqrt(2))**2) < tol and abs(obs-d) < tol)
    check(d <= static(q)+tol)
print("Equal-coupling constant example checked at 241 budgets.")
print("q           timed bias     constant example   constant upper")
for q in (pi/8, pi/4, pi/2, pi-m.asin(2*m.sqrt(2)-2), pi/m.sqrt(2)):
    print(f"{q:11.8f}   {s(q/2)**2:11.8f}   {m.sin(q/m.sqrt(2))**2:16.8f}   {static(q):14.8f}")
print("At pi/2, constant example and upper success:",
      f"{(1+m.sin(pi/(2*m.sqrt(2)))**2)/2:.9f}",
      f"{(1+static(pi/2))/2:.9f}")
print("Constant perfect-cost lower and upper:",
      f"{pi-m.asin(2*m.sqrt(2)-2):.9f}", f"{pi/m.sqrt(2):.9f}")

# A classical parity bit hidden in C,L. No writer interaction.
T = kron(I/2, Z, Z)/4
check(tn(suffix(T, 2)) < tol and tn(prefix(T, 4)) < tol)
check(abs(tn(suffix(T, 4))-1) < tol)
cnot = np.eye(4)[[0, 1, 3, 2]]
U = kron(I, cnot)
check(abs(tn(suffix(U @ T @ U.conj().T, 2))-1) < tol)
print("Parity loophole: C and L initial biases both zero, CL bias one.")
print("L bias after downstream-only decoding: 1. All checks passed.")

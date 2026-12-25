"""Two swap signs. Python 3.10+ and NumPy. Synthetic data only."""
from itertools import product
import numpy as np


I, X, Y, Z = np.array([np.eye(2), [[0, 1], [1, 0]],
                       [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
RNG = np.random.default_rng(166)


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-10, rtol=0)


def pauli(*letters):
    a = np.ones((1, 1))
    for k in letters:
        a = np.kron(a, (I, X, Y, Z)[k])
    return a


def site(m, j, k):
    return pauli(*(k if i == j else 0 for i in range(m)))


def full(n):
    return [pauli(*p) for p in product((1, 2, 3), repeat=n)]


def swaps(n):
    # Construct the permutations directly from bit labels.
    d = 2**n
    identity = np.eye(d*d)
    individual = []
    for j in range(n):
        a, b = 1 << j, 1 << (j+n)
        cols = [k ^ (a | b) if bool(k & a) != bool(k & b) else k
                for k in range(d*d)]
        individual.append(identity[cols])
    return identity.reshape(d, d, d*d).transpose(1, 0, 2).reshape(d*d, d*d), individual


def state(dim, rank):
    a = RNG.normal(size=(dim, rank)) + 1j*RNG.normal(size=(dim, rank))
    b = a @ a.conj().T
    return b / np.trace(b)


def signed(S, rho, refresh=False):
    result = np.zeros_like(S, dtype=complex)
    for s in (-1, 1):
        p = (np.eye(len(S))+s*S)/2
        branch = p @ rho @ p
        # A repeatable instrument can change the state within a sector.
        if refresh:
            q = p @ state(len(S), 1) @ p
            branch = q * (np.trace(branch)/np.trace(q))
        close(S @ branch, s*branch)
        result += s*branch
    return result


def evolution(H, t):
    e, v = np.linalg.eigh(H)
    return (v * np.exp(-1j*t*e)) @ v.conj().T


def signal(S, C, U):
    return np.trace(S @ U @ C @ U.conj().T).real


def weights():
    count = 0
    for n in (1, 2, 3):
        d = 2**n
        S, local = swaps(n)
        unit = np.eye(d*d)
        a = b = unit
        for P in local:
            a, b = a @ (2*P-unit), b @ (2*unit-P)
        projection = sum(np.kron(p, p) for p in full(n))/d
        close(a/d, projection)
        close(S @ a, b)
        for rho in (unit/(d*d), state(d*d, 1), state(d*d, d*d)):
            for refresh in (False, True):
                C = signed(S, rho, refresh)
                w = np.trace(projection @ C).real
                close(w, np.trace(S @ C @ b)/d)
                assert 1/d-2e-10 <= w <= (3/2)**n + 2e-10
                count += 1
        U = evolution(state(d, d), 4.3)
        V = evolution(state(d, 1), 1.7)
        close(signal(S, S/(d*d), np.kron(U, V)),
              abs(np.trace(V.conj().T @ U)/d)**2)
        close(signal(S, unit/(d*d), np.kron(U, V)), 1/d)
    print(count, "initial state and instrument cases through three mirror pairs.")
    print("Three trace identities and three controls without the first sign.")


def G(H, A):
    return -1j*(H @ A - A @ H)


def algebra():
    # Work in the one-body Lie algebra, represented by sitewise 2 x 2 matrices.
    count = 0
    for m in range(1, 7):
        F = np.stack([X]*m)
        R = np.stack([j*Z for j in range(1, m+1)])
        close(G(F, G(F, R)), -4*R)
        for j in range(1, m+1):
            q = G(R, F)
            scale = 2*j
            for k in range(1, m+1):
                if k != j:
                    q = G(R, G(R, q))+4*k*k*q
                    scale *= 4*(k*k-j*j)
            y = q/scale
            x, z = -G(R, y)/(2*j), G(F, y)/2
            for recovered, target in ((x, X), (y, Y), (z, Z)):
                goal = np.zeros_like(F)
                goal[j-1] = target
                close(recovered, goal)
                count += 1
    gen = [np.array([[np.vdot(a, G(h, b))/2 for b in (I, X, Y, Z)]
                     for a in (I, X, Y, Z)]) for h in (X, Y, Z)]
    proj = -sum(g @ g for g in gen)/8
    close(proj, np.diag([0, 1, 1, 1]))
    for j, k in product(range(3), repeat=2):
        goal = np.zeros((4, 4))
        goal[k+1, j+1] = 1
        close(gen[j] @ gen[k]/4 + int(j == k)*proj, goal)
    print(count, "local letters, nine matrix units and the local projector.")


def clock():
    # Measured differences for RR and [F,[F,R]]R, slots read right to left.
    S, _ = swaps(1)
    C = S/4
    H = .37*pauli(1, 2) - .29*pauli(3, 0)
    F, R = pauli(1, 0)+pauli(0, 1), pauli(3, 0)+2*pauli(0, 3)
    close(np.trace(S @ G(R, G(R, C))), -2)
    for h in (1/70, 1/120, 1/200):
        delta = .8*h + h*h
        u = {k: evolution(H+a, delta) for k, a in (("0", 0), ("F", F), ("R", R))}

        def diff(word):
            val = 0.
            for mask in product((0, 1), repeat=len(word)):
                U = np.eye(4)
                for a, bit in zip(word, mask):
                    U = U @ u[a if bit else "0"]
                val += (-1)**mask.count(0)*signal(S, C, U)
            return val

        est = -(diff("FFRR")-2*diff("FRFR")+diff("RFFR"))/(4*diff("RR"))
        assert abs(est**.5/delta-1) < .005
    print("Three uncalibrated slot lengths recovered within 0.5 percent.")


def endpoints():
    # Full support to missing sites 0,2. Coefficients read through two edges.
    S, _ = swaps(2)
    unit = np.eye(16)
    H1, H2 = pauli(1, 1, 0, 0), pauli(0, 0, 3, 3)
    other = .42*pauli(2, 0, 3, 1) - .12*pauli(3, 2, 3, 1)
    Q0, Q1 = pauli(1, 3, 3, 3)/4, pauli(0, 2, 3, 3)/4
    Q2, Q3 = pauli(0, 2, 3, 1)/4, pauli(0, 2, 0, 2)/4
    a, b = np.vdot(Q1, G(H1, Q0)), np.vdot(Q3, G(H2, Q2))
    close(abs(a*b), 4)
    close(np.vdot(S, Q3), 1)
    count = 0
    for rho in (unit/16, state(16, 1), state(16, 16)):
        C = signed(S, rho)
        w = sum(np.vdot(np.kron(p, p)/4, C) for p in full(2))
        for h, k in product((-3, 0, 3), (-2, 2)):
            H = h*H1 + k*H2 + other
            val = 0j
            for p in full(2):
                start = Q0 * np.vdot(np.kron(p, p)/4, C)
                middle = Q2 * np.vdot(Q1, G(H, start))
                end = Q3 * np.vdot(Q3, G(H, middle))
                val += np.vdot(S, end)
            close(val/(w*a*b), h*k)
            count += 1
    print(count, "signed products from paths ending at a mirror pair.")


def moving_reference():
    S, _ = swaps(1)
    # An initial state gives nonzero linear response to [G_X, G_Z].
    C = signed(S, state(4, 1))
    left, pulse = np.kron(X, I), np.kron(Z, I)
    target = np.trace(S @ (G(left, G(pulse, C))-G(pulse, G(left, C)))).real
    # The first swap destroys all coherences between its two eigenspaces.
    # A single infinitesimal commutator therefore has zero mean.
    close(target, 0)
    g = G(pulse, C)
    target = np.trace(S @ (G(left, G(pulse, g))-G(pulse, G(left, g)))).real
    assert abs(target) > .001
    for rate in (0., .3, 2.1):
        def difference(t):
            a, b = evolution(X, t), evolution(X+Z, t)
            V = evolution(Y, rate*3*t)
            return sum(s*signal(S, C, np.kron(U, V)) for s, U in
                       [(1, a@b@b), (-1, a@b@a), (-1, b@a@b), (1, b@a@a)])/t**3
        t = .001
        # Cancel the leading first-order truncation error.
        assert abs(2*difference(t/2)-difference(t)-target) < .001
    print("Three independent reference rates. Extrapolated bracket error below 0.001.")


def moves(q, t):
    # q and t are bit sets. D marks unequal letters in their overlap.
    d = q & t
    while d:
        if d.bit_count() % 2:
            yield (q ^ t) | d
        d = (d-1) & q & t


def constraints(terms):
    # Determine every even-sign ambiguity by path parity over the field of two elements.
    even = [t for t in terms if not t.bit_count() % 2]
    bit = {t: 1 << i for i, t in enumerate(even)}
    path, stack, rows = {15: 0}, [15], []
    while stack:
        q = stack.pop()
        if (q & 3) == (q >> 2):
            rows.append(path[q])
        for t in terms:
            parity = path[q] ^ bit.get(t, 0)
            for dest in moves(q, t):
                if dest in path:
                    rows.append(parity ^ path[dest])
                else:
                    path[dest] = parity
                    stack.append(dest)
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length()
            if p not in pivots:
                pivots[p] = row
                break
            row ^= pivots[p]
    # Compare the kernel to independent flips of mirror-augmented components.
    blocks = [5, 10] if all(t in (5, 10) for t in terms) else [15]
    flips = [sum(bit[t] for t in even if t & b) for b in blocks]
    assert len(even)-len(pivots) == sum(bool(x) for x in flips)
    assert all((flip & row).bit_count() % 2 == 0
               for flip in flips for row in pivots.values())


def masks():
    keys = [i for i in range(16) if i.bit_count() > 1]
    for flags in product((0, 1), repeat=len(keys)):
        constraints([t for on, t in zip(flags, keys) if on])
    print(2**len(keys), "four-site interaction families checked by exact path parity.")
    # Two endpoint defects, then an odd-only intermediate group crossing two triples.
    full_mask = (1 << 12)-1
    q = full_mask
    for term, missing in [((0, 1), (0,)), ((3, 4), (0, 3)),
                          ((6, 7, 8), (0, 3, 6, 8)), ((8, 9, 10), (0, 3, 6, 9))]:
        expected = full_mask ^ sum(1 << i for i in missing)
        assert expected in moves(q, sum(1 << i for i in term))
        q = expected
    assert q >> 6 == q & 63
    print("A twelve-site route transports a defect with three others present.")


def sharpness():
    S, _ = swaps(2)
    F = sum(site(4, j, 1) for j in range(4))
    R = sum((j+1)*site(4, j, 3) for j in range(4))
    count = 0
    for _ in range(8):
        times = RNG.uniform(.03, .9, 6)
        readings = []
        for a, b in product((-1, 1), repeat=2):
            H = .8*a*pauli(1, 0, 3, 0) - .6*b*pauli(0, 2, 0, 1)
            H += .37*site(4, 0, 2) + .21*site(4, 3, 3)
            U = np.eye(16)
            for t, profile in zip(times, (R, F, 0, R, 0, F)):
                U = evolution(H+profile, t) @ U
            readings.append(signal(S, S/16, U))
            count += 1
        close(readings, readings[0])
    shared = site(4, 0, 3)+site(4, 2, 3)+2*(site(4, 1, 3)+site(4, 3, 3))
    C = signed(S, state(16, 4))
    U = evolution(S+shared, .57) @ evolution(.8*S + F, .31)
    close(signal(S, C, U), 1)
    print(count, "joint comparisons under independent reversals. Symmetric control is blind.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    weights()
    algebra()
    clock()
    endpoints()
    moving_reference()
    masks()
    sharpness()
    print("PASS. Direct matrix tolerance 2e-10. Constructed examples only.")

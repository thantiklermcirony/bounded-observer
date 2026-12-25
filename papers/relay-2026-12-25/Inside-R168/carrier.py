"""R168. Finite synthetic examples only. Run python -B carrier.py."""

from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import ceil

import numpy as np

assert __debug__, "Replay needs assertions."
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1])
s = np.array([0, 1, -1, 0])/np.sqrt(2)
singlet = np.outer(s, s)
triplet = (np.eye(4)-singlet)/3
bell = np.array([1, 0, 0, 1])/np.sqrt(2)
phib = np.outer(bell, bell)


def tensor(*args):
    return reduce(np.kron, args)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=3e-12)


def circuit():
    # One marker pair, three moving spins, three receiver spins.
    swap = np.eye(64).reshape(8, 8, 8, 8).transpose(1, 0, 2, 3).reshape(64, 64)
    return tensor(np.eye(4)-singlet, np.eye(64)) + tensor(singlet, swap)


def local_gate():
    g = circuit()
    close(g @ g, np.eye(256))
    close(g, g.T)
    assert np.linalg.matrix_rank(g-np.eye(256), tol=1e-11) == 28
    for op in (X, Y, Z):
        total = sum(tensor(*[op if j == k else I for k in range(8)])
                    for j in range(8))
        close(total @ g, g @ total)
    print("One-pair receiver: involution, rank 28 change, all three spin sums preserved.")

    # First send a qubit entangled with an untouched reference. Layout before
    # trace is reference, marker pair, moving data and flag, stored data and flag.
    gate = tensor(I, g)
    start = tensor(phib, singlet, singlet, I/2, triplet)
    # Reorder ref,data,marker pair,flag pair,stored three.
    axes = [0, 2, 3, 1, 4, 5, 6, 7, 8]
    start = start.reshape([2]*18).transpose(axes+[x+9 for x in axes]).reshape(512, 512)

    def reduced(a):
        out = gate @ a @ gate.T
        return np.trace(out.reshape(2, 32, 8, 2, 32, 8),
                        axis1=1, axis2=4).reshape(16, 16)

    saved = tensor(phib, singlet)
    close(reduced(start), saved)
    for omega in (I/2, (I+.4*X+.3*Y-.2*Z)/2):
        p = np.linalg.det(omega).real
        fresh = tensor(*([omega]*5))
        pair = tensor(fresh, saved)
        # Reorder fresh five, reference and stored three.
        axes = [5, 0, 1, 2, 3, 4, 6, 7, 8]
        pair = pair.reshape([2]*18).transpose(axes+[x+9 for x in axes]).reshape(512, 512)
        close(reduced(pair), (1-p)*saved+p*tensor(I/2, omega, omega, omega))
    print("Full local gate: Bell transfer with flag and both replacement channels checked.")


def miniature():
    # Whole tick on period M=2, r=1: ten circulating spins plus three stored.
    m, r = 2, 1
    n = (2*r+3)*m
    g = circuit()
    slots = [(-2*m) % n, (2*m) % n, 0, -m % n, m, n, n+1, n+2]
    axes = slots+[j for j in range(n+3) if j not in slots]
    restore = np.argsort(axes)
    dims = [2]*(n+3)

    def G(v):
        tmp = v.reshape(dims).transpose(axes).reshape(256, -1)
        return (g @ tmp).reshape(dims).transpose(restore).ravel()

    def P(v, shift):
        order = [(j-shift) % n for j in range(n)]+[n, n+1, n+2]
        return v.reshape(dims).transpose(order).ravel()

    def R(v):
        order = [(-j) % n for j in range(n)]+[n, n+2, n+1]
        return G(v.reshape(dims).transpose(order).ravel())

    def U(v):
        return G(P(v, 1))

    rng = np.random.default_rng(168)
    for _ in range(3):
        x = rng.normal(size=2**(n+3))+1j*rng.normal(size=2**(n+3))
        x = x/np.linalg.norm(x)
        close(R(R(x)), x)
        close(R(U(R(x))), P(G(x), -1))
        close(np.linalg.norm(U(x)), 1)
        assert abs(np.vdot(U(U(x)), x)) < .99

    # Check one-site sum conservation rank using normal equations.
    # For O=sum c_j Z_j the normalized trace norm of U O U* - O
    # is read from the real matrix T of its one-site projections.
    z = np.array([tensor(*[Z if j == k else I for k in range(8)]).diagonal().real
                  for j in range(8)])
    t = np.eye(n+3)
    t[np.ix_(slots, slots)] = z @ (abs(g)**2) @ z.T / 256
    t = t[:, [(j+1) % n for j in range(n)]+[n, n+1, n+2]]
    gram = 2*np.eye(n+3)-t-t.T
    close(gram @ np.ones(n+3), 0)
    ev = np.linalg.eigvalsh(gram)
    assert ev[1] > 1e-6 and abs(ev[0]) < 1e-12
    print("13 spins: global reversal on 3 vectors and one conserved sum per axis.")


def route(L, h, k, a):
    # Two excursions. Visit z=0 at the detector, z=2L at the other visit to 0.
    assert h % 2 == k % 2 == 1 and 1 <= h < k and a in (h, k)
    out = []
    for z in range(4*L):
        t = min(z, 4*L-z)
        width = k if t in (0, L, 2*L) else a if t < L else 2*k-a
        out += [min(t, 2*L-t)] * width
    shift = (k-1)//2
    out = out[shift:] + out[:shift]
    assert len(out) == 4*k*L and out[0] == 0
    assert all(x == out[-i] for i, x in enumerate(out))
    assert all(abs(x-y) <= 1 for x, y in zip(out, out[1:]+out[:1]))
    return out


def contacts(out):
    return Counter(zip(out, out[1:]+out[:1]))


def route_check(L, h, k, d, b, r):
    fast, slow = [route(L, h, k, a) for a in (h, k)]
    assert Counter(fast) == Counter(slow)
    assert contacts(fast) == contacts(slow)
    assert all(contacts(fast)[i, i+1] == contacts(fast)[i+1, i] == 2
               for i in range(L))
    rows = []
    for a, pos in ((h, fast), (k, slow)):
        m = len(pos)
        c = a*d + (k-a)//2
        # Minimum time from any slot at d to any slot at 0.
        dist = min((j-i) % m for i, x in enumerate(pos) if x == d
                   for j, y in enumerate(pos) if y == 0)
        assert dist == a*(d-1)+1
        # Every launched packet component reaches its matching port.
        vertices = (2*r+3)*m
        for p in range(-b, b+1):
            t = c+p
            for lane in range(-r-1, r+2):
                idx = (lane*m-t) % vertices
                assert pos[idx % m] == d
                assert (idx+t) % vertices == (lane*m) % vertices
        rows.append((c-b, c+b, dist))
    return rows


def examples():
    count = 0
    for L in range(3, 12):
        for h, k in ((1, 3), (3, 5), (3, 9), (5, 11)):
            for d in range(1, L):
                route_check(L, h, k, d, (h-1)//2, 2)
                count += 1
    print("Route pairs:", count, "matching station and directed contact counts.")
    L, h, k, d, b, r = 64, 3, 9, 40, 1, 9
    m = 4*k*L
    rows = route_check(L, h, k, d, b, r)
    print("Large pair:", m, "bundles,", (2*r+3)*m+3, "qubits per model.")
    q = F(1, 4**r)
    for name, (first, last, dist) in zip(("Fast", "Slow"), rows):
        read = last+76
        survival = (1-q)**(read-first)
        bell = (1+3*survival)/4
        joint = survival+(1-survival)/16
        false = 1-(1-q/4)**(last-1)
        assert survival > F(999, 1000)
        assert false < F(1, 2000)
        print(name, "earliest station", dist, "packet", first, "to", last,
              "read through", read)
        print("  Worst survival %.9f, Bell %.9f, joint %.9f, early flag <= %.9f."
              % (float(survival), float(bell), float(joint), ceil(false*10**9)/10**9))
    assert rows[0][1]+76 < rows[1][2]
    assert (1-q)**78 >= F(999, 1000) > (1-4*q)**78
    print("At 78 further ticks, 9 marker pairs are minimal for 99.9% survival.")
    print("PASS. All examples are synthetic.")


if __name__ == "__main__":
    local_gate()
    miniature()
    examples()

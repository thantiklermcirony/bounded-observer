"""Reversible resource check. Run with Python 3 and NumPy. No downloads or seeds."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import itertools as it
from fractions import Fraction as Fr
import numpy as np


def compositions(size, count):
    if count == 1:
        yield (size,)
        return
    for i in range(size + 1):
        for t in compositions(size-i, count-1):
            yield (i,) + t


def resource_checks():
    cases = 0
    for m in range(2, 6):
        for d in range(1, 9):
            for weights in ([1]*m, list(range(m)), list(range(1, m+1))):
                for eigs in ([1]*d, [1]+[0]*(d-1), list(range(d, 0, -1))):
                    opt = sum(sorted((w*v for w in weights for v in eigs),
                                     reverse=True)[:d])
                    search = max(sum(w*sum(eigs[:k]) for w, k in zip(weights, allocation))
                                 for allocation in compositions(d, m))
                    assert opt == search
                    cases += 1
    print("Exact integer packing vs all rank allocations:", cases, "cases")
    p = [Fr(1, 2), Fr(1, 4), Fr(1, 4)]
    strings = sorted((np.prod(s) for s in it.product(p, repeat=4)), reverse=True)
    print("Four departure trits, correct whole-string probability by clean bits")
    for k in range(4, 8):
        print("k =", k, "P =", sum(strings[:2**k]))
    assert sum(strings) == 1 and sum(strings[:64]) < 1


def triple(actions):
    return np.array([np.kron(np.kron(x, y), z)
                     for x, y, z in it.product(actions, repeat=3)])


eye = np.eye(2)
x = eye[::-1]
z = np.diag([1., -1.])
paulis = triple([eye, x, z, x @ z])
cycle = np.eye(8).reshape(2, 2, 2, 8).transpose(2, 0, 1, 3).reshape(8, 8)
assert np.array_equal(np.linalg.matrix_power(cycle, 3), np.eye(8))
p0, p1 = 1/4, 1/16
time = np.pi / (2 * (p0-p1))
period = 64*64


def terms(h):
    """Q per route, then G after Pauli conjugation, route shift handled below."""
    U = paulis if h else np.broadcast_to(np.eye(8), (64, 8, 8))
    Q = U.transpose(0, 2, 1) @ cycle @ U @ cycle
    p = np.trace(Q, axis1=1, axis2=2).mean() / 8
    assert p == (p0, p1)[h]
    V = paulis[:, None, :, :]
    A = V @ Q[None, :, :, :] @ V.transpose(0, 1, 3, 2)
    assert np.array_equal(A.mean(axis=(0, 1)), p*np.eye(8))
    # All conjugates of G are real signed permutations for this example.
    G = np.zeros((64, 64, 16, 16), dtype=np.int8)
    G[:, :, :8, 8:] = A
    G[:, :, 8:, :8] = A.transpose(0, 1, 3, 2)
    pos = np.argmax(abs(G), axis=-1)
    sign = G.sum(axis=-1)
    assert np.all(abs(G).sum(axis=-1) == 1)
    assert np.all(abs(G).sum(axis=-2) == 1)
    return p, pos, sign


def full_cycle(pos, sign, repeats):
    """All route blocks. Sample several starting phases. No step resets."""
    delta = time / (period*repeats)
    ca, sa = np.cos(delta), 1j*np.sin(delta)
    cb, sb = np.cos(delta*p0), -1j*np.sin(delta*p0)
    rows = np.arange(64)
    other = np.arange(16) ^ 8
    prefix = np.tile(np.eye(16, dtype=complex), (64, 1, 1))
    starts = []
    for j in range(period):
        if j in (0, 1, 935, 2048, 4095):
            starts.append(prefix)
        a, b = divmod(j, 64)
        target = rows ^ b
        gather = pos[a, target]
        signs = sign[a, target]
        temp = ca*prefix + (sa*signs[:, :, None])*prefix[rows[:, None], gather]
        prefix = cb*temp + sb*temp[:, other, :]
    assert np.max(abs(prefix.conj().transpose(0,2,1) @ prefix - np.eye(16))) < 1e-10
    power = np.linalg.matrix_power(prefix, repeats)
    # Starting partway through a period conjugates the full train by its prefix.
    return [u @ power @ u.conj().transpose(0,2,1) for u in starts]


def coherent_checks():
    print("Coherent identity vs uniform Pauli. One packet, 4096 pulses per cycle.")
    print("h p3 cycles Pmin_pure Pmin_bias0.6 bound_pure")
    for h in [0, 1]:
        p, pos, sign = terms(h)
        for repeats in (1, 8, 64, 512):
            pmin = 1.0
            for u in full_cycle(pos, sign, repeats):
                prob = np.mean(np.sum(abs(u[:, 8*h:8*h+8, :8])**2, axis=1))
                pmin = min(pmin, prob)
            bound = max(0., 1 - ((1+p0)**2 * time**2/repeats)**2)
            assert pmin >= bound - 1e-8
            print(h, p, repeats, f"{pmin:.10f} {0.2+0.6*pmin:.10f} {bound:.10f}")
    # If all three use one shared Pauli, even an exact trace measurement is fooled.
    shared = np.array([paulis[i] for i in (0, 21, 42, 63)])
    same = shared.transpose(0, 2, 1) @ cycle @ shared @ cycle
    assert np.trace(same, axis1=1, axis2=2).mean()/8 == p0
    print("Shared-action false perfect score:", p0)
    print("Pmin is over five checked clock phases, averaged over every packet state")
    print("in the computational basis. Bound covers every phase. Values rounded.")


if __name__ == "__main__":
    resource_checks()
    coherent_checks()

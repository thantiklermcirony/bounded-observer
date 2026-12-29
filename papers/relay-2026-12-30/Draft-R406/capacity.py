"""Capacity.md. Deterministic, synthetic NumPy checks in energy units Delta=1."""
from collections import Counter
from math import comb, cos, sin, sqrt
import numpy as np


def adj(A):
    return A.conj().T


def close(A, B):
    np.testing.assert_allclose(A, B, rtol=2e-11, atol=2e-11)


def pair_product(N):
    psi = np.array([0., 1., -1., 0.])/sqrt(2)
    x = np.ones(1)
    for _ in range(N):
        x = np.kron(x, psi)
    return x


def required(T, energies):
    counts = Counter()
    for e in energies:
        for j in range(T+1):
            counts[e-T//2+j] += comb(T, j)
    return counts


def admitted(T, energies, available):
    return all(available[e] >= k for e, k in required(T, energies).items())


def act(A, slot, g, T):
    """Apply g on one logical slot and the last (spectator) factor."""
    r = len(g)//2
    x = A.reshape((2,)*T+(r, -1))
    y = np.moveaxis(x, (slot, T), (0, 1))
    z = (g @ y.reshape(2*r, -1)).reshape(y.shape)
    return np.moveaxis(z, (0, 1), (slot, T)).reshape(A.shape)


def code(T, g):
    """The incoming memory is the inverse image of singlets times spectator."""
    r = len(g)//2
    A = np.kron(pair_product(T//2)[:, None], np.eye(r))
    for slot in reversed(range(T)):
        A = act(A, slot, adj(g), T)
    return A


def embedding(T, spec, extra, incoming):
    """Complete the code within energy sectors, including any unused levels."""
    start = np.array(spec)+T//2
    logical = np.array([i.bit_count()+e for i in range(2**T) for e in spec])
    assert Counter(logical) == required(T, start)
    physical = np.sort(np.array([*logical, *extra]))
    d = len(physical)
    W = np.zeros((d, len(logical)), complex)
    P = np.zeros((d, len(start)), complex)
    for e in np.unique(logical):
        slots = np.flatnonzero(logical == e)
        labels = np.flatnonzero(start == e)
        dest = np.flatnonzero(physical == e)[:len(slots)]
        P[dest[:len(labels)], labels] = 1.
        basis = np.eye(len(slots), dtype=complex)
        if len(labels):
            fixed = incoming[np.ix_(slots, labels)]
            close(adj(fixed)@fixed, np.eye(len(labels)))
            basis, _ = np.linalg.qr(fixed, mode="complete")
            basis[:, :len(labels)] = fixed
        W[np.ix_(dest, slots)] = adj(basis)
    close(adj(W)@W, np.eye(len(logical)))
    close(physical[:, None]*W, W*logical)
    close(W@incoming, P)
    close(physical[:, None]*P, P*start)
    return W, P, physical


def step(T, g, W, physical):
    """Release decoded head, shift untouched slots, append input. Extend by identity."""
    r = len(g)//2
    n = len(W.T)
    decoded = np.kron(np.eye(2), act(np.eye(n), 0, g, T))
    permuted = decoded.reshape(2, 2**T, r, -1).transpose(1, 0, 2, 3).reshape(2*n, -1)
    Z = np.kron(np.eye(2), W)
    U = np.eye(2*len(physical))+Z@(permuted-np.eye(2*n))@adj(Z)
    energy = np.r_[physical, physical+1]
    close(energy[:, None]*U, U*energy)
    close(adj(U)@U, np.eye(len(U)))
    return U


def run(U, P, calls):
    """All computational inputs and prepared labels at once. Outputs remain isolated."""
    n, r = P.shape
    y = np.kron(np.eye(2**calls), P).reshape((2,)*calls+(n, r*2**calls))
    for k in range(calls):
        x = np.moveaxis(y, k, calls-1)
        z = U @ x.reshape(-1, 2*n, r*2**calls)
        y = np.moveaxis(z.reshape(x.shape), calls-1, k)
    return y.reshape(2**calls, n, r*2**calls)


def decoder(T, r, F, W):
    """Test every identity factor in the induction via normalized partial trace."""
    D = adj(F)@W
    for j in range(T):
        m, h = 2**(T-j), 2**j
        D6 = D.reshape(m, h, r, m, h, r)
        prefix = np.einsum("aisbit->asbt", D6)/h
        close(D6, np.einsum("asbt,ij->aisbjt", prefix, np.eye(h)))
    return prefix.reshape(2*r, 2*r)


def thermal(energies):
    z = np.exp(-.7*np.array(energies))
    return z/z.sum()


def trial(T, spec, g, extra=(), swap=False):
    r = len(spec)
    W, P, physical = embedding(T, spec, extra, code(T, g))
    U = step(T, g, W, physical)
    # Recover both isometries from the full physical step without slot access.
    state = run(U, P, T)
    psi = pair_product(T//2)
    w = np.einsum("a,amk->mk", psi, state)
    close(w, W)
    close(state, psi[:, None, None]*w[None, :, :])
    previous = run(U, P, T-1).reshape(2**(T-2), 2, len(physical), -1)
    projected = sqrt(2)*np.einsum("p,pamk->amk", pair_product(T//2-1), previous)
    # Pending states are |1> and -|0> conditional on the penultimate 0 and 1.
    f = np.hstack((-projected[1], projected[0]))
    close(adj(f)@f, np.eye(len(f.T)))
    for b in range(2):
        old = np.kron(np.eye(2)[:, b:b+1], f)
        expected = np.zeros_like(old).reshape(2, len(physical), 2, 2**(T-1), r)
        for z in range(2):
            expected[z, :, z] = w.reshape(len(physical), -1, 2, r)[:, :, b]
        close(U@old, expected.reshape(old.shape))
    if not extra:
        close(decoder(T, r, f, w), g)
        # Gibbs state restricted to the prepared support exhausts its resource.
        q = thermal((0, 1))
        weights = thermal(spec)
        for _ in range(T):
            weights = np.kron(q, weights)
        final = (w*weights)@adj(w)
        close(final, np.diag(thermal(physical)))
        equilibrium = np.kron(np.diag(q), final)
        close(U@equilibrium@adj(U), equilibrium)
        # One more call on the entire encoded basis.
        for b in range(2):
            later = (U @ np.kron(np.eye(2)[:, b:b+1], w)).reshape(2, len(w), -1)
            if swap:
                for s in range(r):
                    close(later[1-s, :, s::r], 0.)
                    close(later[s, :, s::r], w.reshape(len(w), -1, 2, r)[:, :, b].transpose(0, 2, 1).reshape(len(w), -1))
            elif r == 1:
                for s in range(2):
                    for z in range(2):
                        close(later[z, :, s*2**(T-1):(s+1)*2**(T-1)],
                              g[z, s]*w[:, b::2])
    print(f"T={T}, prepared dimension {r}, memory dimension {len(physical)}, unused {len(extra)} passed.")


def demo():
    levels = (2, 3, 3)
    need = required(4, levels)
    assert [need[e] for e in range(6)] == [1, 6, 14, 16, 9, 2]
    bad = need.copy()
    bad[2] -= 1
    bad[0] += 1
    assert sum(need.values()) == sum(bad.values()) == 48
    assert admitted(4, levels, need) and not admitted(4, levels, bad)
    print("Same dimension 48. Moving one state from energy 2 to 0 fails the sector test.")
    # Exact binomial counts for independent offsets and gaps in the spectrum.
    for N in range(1, 13):
        start = (N, N+2, N+2, N+3)
        total = required(2*N, start)
        assert sum(total.values()) == (4**N)*len(start)
        for e in total:
            missing = total.copy()
            missing[e] -= 1
            missing[100] += 1
            assert not admitted(2*N, start, missing)
    phase = np.diag(np.exp(1j*np.array([.36, -.23])))
    for T in (2, 4, 6):
        trial(T, (0,), phase)
    trial(4, (0, 1, 1), np.eye(6))
    trial(4, (0, 1, 1), np.eye(6), extra=(0, 1, 3, 7))
    swap = np.eye(4)[[0, 2, 1, 3]]
    trial(4, (0, 1), swap, swap=True)
    trial(4, (0, 1), cos(.4)*np.eye(4)+1j*sin(.4)*swap)
    print("All initial input columns, singlets, energies and penultimate identities passed.")
    print("At minimum size every decoder suffix, spectator gate and restricted Gibbs return passed.")
    print("Rank-one delayed input and spectator SWAP alternatives checked. Synthetic devices only.")


if __name__ == "__main__":
    demo()

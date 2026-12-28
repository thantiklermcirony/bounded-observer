"""R329. Exact-clock consequences and counterexamples. Python 3.11+, NumPy."""
from itertools import product
from math import pi
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=3e-10, atol=3e-10)


def least(word):
    return next(k for k in range(1, len(word)+1) if word[k:] == word[:-k])


def nodes(p):
    return pi*(2*np.arange(p)+1-p)/p


def bound(p):
    return pi**2*(1-1/p**2)/3


def fourier(p):
    return np.exp(1j*np.outer(np.arange(p), nodes(p))) / np.sqrt(p)


def clock(p, energies=None):
    F = fourier(p)
    return (F*(nodes(p) if energies is None else energies)) @ F.conj().T


def tick(generator, x=1.0):
    energies, V = np.linalg.eigh(generator)
    return (V*np.exp(-1j*x*energies)) @ V.conj().T


def predicted(p, x):
    if float(x).is_integer():
        return np.eye(p)[int(x) % p]
    y = x-np.arange(p)
    return (np.sin(pi*y)/(p*np.sin(pi*y/p)))**2


def words():
    count = 0
    for length in range(1, 11):
        for word in product("01", repeat=length):
            p = least(word)
            assert all(word[a] == word[a % p] for a in range(length))
            for k in range(1, p):
                assert any(word[a] != word[a+k] for a in range(length-k))
            count += 1
    print(f"Least periods and mismatch witnesses for {count} binary words.")


def embedding(word, rank, seed):
    # Random mixed launch with an inaccessible complement. Energies are
    # dimensionless. Spectators include a very distant alias of an active node.
    p = least(word)
    rng = np.random.default_rng(seed)
    N = p*rank+2
    def random(n):
        return rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
    V = np.linalg.qr(random(N))[0]
    S = V[:, :p*rank].reshape(N, p, rank).sum(axis=1)/np.sqrt(p)
    rho = random(rank)
    rho = rho @ rho.conj().T
    rho /= np.trace(rho)
    energies = np.r_[np.repeat(nodes(p), rank), nodes(p)[0]+200*pi, -71.6]
    def evolve(x):
        return (V*np.exp(-1j*x*energies)) @ V.conj().T
    A = (V*energies) @ V.conj().T
    W = evolve(1.0)
    close(S.conj().T @ S, np.eye(rank))
    close(np.trace(rho @ S.conj().T @ A @ S), 0)
    close(np.trace(rho @ (A@S).conj().T @ (A@S)), bound(p))
    for k in range(1, p):
        close(S.conj().T @ evolve(k) @ S, 0)
    for j in range(p):
        block = V[:, j*rank:(j+1)*rank]
        E = block @ block.conj().T
        close(S.conj().T @ E @ S, np.eye(rank)/p)
    T = np.column_stack([np.linalg.matrix_power(W, k) @ S for k in range(p)])
    close(T.conj().T @ T, np.eye(p*rank))
    close(A @ T, T @ np.kron(clock(p), np.eye(rank)))
    close(evolve(p) @ T, (-1)**(p-1)*T)
    outside = V[:, -2:] @ V[:, -2:].conj().T
    alphabet = sorted(set(word))
    effects = {}
    for symbol in alphabet:
        mask = np.repeat([a == symbol for a in word[:p]], rank)
        effects[symbol] = (T*mask) @ T.conj().T + outside/len(alphabet)
    close(sum(effects.values()), np.eye(N))
    for x in list(range(len(word))) + [-1.75, 0.3, 0.5, 1.2, p+0.5]:
        Y = evolve(x) @ S
        probs = predicted(p, x)
        close(probs.sum(), 1)
        for a in alphabet:
            expected = sum(probs[j] for j in range(p) if word[j] == a)
            close(Y.conj().T @ effects[a] @ Y, expected*np.eye(rank))
            if isinstance(x, int):
                close(expected, int(word[x] == a))
    print(f"Word {word}  p={p}  rank={rank}  active={p*rank}  variance={bound(p):.9f}")


def aliases():
    p = 3
    A = clock(p)
    base = tick(A)
    half = np.abs(tick(A, 0.5)[:, 0])**2
    close(half, np.array([4, 4, 1])/9)
    for n in (0, 1, 1000):
        B = (-2-6*n)*A
        close(tick(B), base)
        alt = np.abs(tick(B, 0.5)[:, 0])**2
        close(alt, [0, 0, 1])
        close(np.abs(half-alt).sum()/2, 8/9)
    # Reassigning an endpoint can preserve saturation with a shifted mean.
    moved = nodes(p) + np.array([2*pi, 0, 0])
    close(np.var(moved), bound(p))
    close(tick(clock(p, moved)), base)
    for t in [0.25, 0.5, 1.5, 2.625]:
        close(np.abs(tick(clock(p, moved), t)[:, 0])**2, predicted(p, t))
    print("Word 001  same tick on the entire space  P(1 at half tick)=1/9 or 1.")
    # Two certain readings alone do not imply a periodic continuation.
    U = tick(A)
    v = np.eye(3)[:, 0]
    close(np.abs(U@U@v)**2, [0, 0, 1])
    print("Three-cycle with labels 011  prefix 01  third symbol 1, not 0.")

def variance_min(angles, weights):
    shifts = np.array(list(product((-1, 0, 1), repeat=len(angles))))
    y = angles+2*pi*shifts
    centered = y-(y @ weights)[:, None]
    values = centered**2 @ weights
    best = np.min(values)
    return best, len(shifts), y[values < best+1e-10]


def returns():
    p = 5
    for delta in (0.5, 0.01, 1e-6):
        # A mixed payload with coherence between the two return sectors.
        b = 0.5*np.sqrt(delta*(1-delta))
        rho = np.array([[1-delta, b], [b, delta]])
        assert np.min(np.linalg.eigvalsh(rho))>0
        X = np.diag([0, pi/p])
        A = np.kron(clock(p), np.eye(2)) + np.kron(np.eye(p), X)
        S = np.eye(2*p)[:, :2]
        Y = A @ S
        excess = np.trace(rho @ Y.conj().T @ Y)-np.trace(rho @ S.T @ Y)**2-bound(p)
        close(excess, delta*(1-delta)*(pi/p)**2)
        close(tick(A, p) @ S, (-1)**(p-1)*S @ np.diag([1, -1]))
        for x in [0.5, 1.0, 2.5]:
            Z = (tick(A, x)@S).reshape(p, 2, 2)
            for j in range(p):
                close(Z[j].conj().T @ Z[j], predicted(p, x)[j]*np.eye(2))
        print(f"Opposite return phases  p={p}  rare weight={delta:.6f}  variance excess={excess.real:.10f}")
    # Compare the return-phase answer with exhaustive small branch searches.
    for p, phases, masses in [
        (2, [0.0, pi], [0.3, 0.7]),
        (3, [3.0, -3.1], [0.4, 0.6]),
        (3, [-2.6, 0.3, 2.9], [0.1, 0.3, 0.6]),
    ]:
        a, w = np.asarray(phases), np.asarray(masses)
        circ, _, _ = variance_min(a, w)
        energy = (nodes(p)[None, :] + a[:, None]/p).ravel()
        brute, size, optimizers = variance_min(energy, np.repeat(w/p, p))
        close(brute, bound(p)+circ/p**2)
        for opt in optimizers:
            close(np.exp(-1j*opt), np.exp(-1j*energy))
            for sector in opt.reshape(len(w), p):
                for x in (0.37, 0.5, 1.25):
                    amp = fourier(p) @ np.exp(-1j*x*sector)/np.sqrt(p)
                    close(np.abs(amp)**2, predicted(p, x))
        print(f"Return minimum  p={p}  sectors={len(w)}  tested branches={size}  variance={brute:.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    words()
    for i, word in enumerate(["0000", "01010", "001", "abacab", "0000011", "abbaabb"]):
        embedding(word, 2+i%3, 329+i)
    aliases()
    returns()

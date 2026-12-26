"""R196. Work access under fixed nearest-neighbour hopping. Synthetic examples."""
import numpy as np
from fractions import Fraction as F
from math import factorial, sqrt

def path(m):
    return np.diag(np.ones(m, dtype=int), 1) + np.diag(np.ones(m, dtype=int), -1)

def evolve(K, x, t):
    w, v = np.linalg.eigh(K)
    return v @ (np.exp(-1j*w*t) * (v.conj().T @ x))

def gram(G, output, initial):
    """Stack squared word amplitudes up to dimension minus one."""
    z = output
    for _ in range(len(output) - 1):
        z = output + sum(k.T @ z @ k for k in G)
    return initial.T @ z @ initial

def dark_controls():
    target = np.diag([0, 0, 1])
    I = np.eye(3, dtype=int)
    K = np.array([[0, 0, 1], [0, 0, 1], [1, 1, 0]])
    G = gram([K], target, I[:, :2])
    assert np.array_equal(G, np.ones((2, 2), dtype=int))
    dark = (I[:, 0]-I[:, 1])/sqrt(2.)
    bright = (I[:, 0]+I[:, 1])/sqrt(2.)
    t = np.pi/(2*sqrt(2.))
    assert abs(evolve(K, dark, t)[2]) < 1e-12
    assert abs(evolve(K, bright, t)[2]) > 1-1e-12
    A = path(2)
    A[1, 2] = A[2, 1] = 0
    B = path(2)-A
    assert gram([A], target, I[:, :1])[0, 0] == gram([B], target, I[:, :1])[0, 0] == 0
    assert gram([A, B], target, I[:, :1])[0, 0] == 1
    switched = evolve(B, evolve(A, I[:, 0], np.pi/2), np.pi/2)
    assert abs(switched[2]) > 1-1e-12
    print('Connected three-state example has one exact dark input.')
    print('Two separate static choices miss the target. One allowed switch reaches it.')

def check_path(m):
    K = path(m)
    I = np.eye(m+1, dtype=int)
    j = np.arange(m+1)
    X2 = np.diag((j+1)**2)
    comm = K @ X2-X2 @ K
    expected = 8*I-2*K@K
    expected[m, m] -= 4*(m+2)
    assert np.array_equal(comm@K-K@comm, expected)
    w, v = np.linalg.eigh(K)
    times = m*np.linspace(.25, 1/3, 17)
    psi = v @ (np.exp(-1j*w[:, None]*times) * v[0, :, None])
    prob = abs(psi)**2
    mean = j @ prob
    high = prob[8*j >= m].sum(axis=0)
    assert min(mean) >= m/10 and min(high) >= 1/16
    assert min((j*(j+2)) @ prob-2*times**2) >= -1e-8
    assert F(m, 3)**m/factorial(m) < 1
    assert F(7*m-16, 63*m+112) >= F(1, 16)
    # A positive but small first link retains ordinary graph connectivity.
    slow = K.astype(float)
    slow[0, 1] = slow[1, 0] = m**(-2)
    slow_mean = j @ abs(evolve(slow, I[:, 0], m/3))**2
    assert slow_mean <= 1/(9*m)+1e-12
    return psi[:, 0], slow_mean

def discharge(bits, size):
    # Left to right, control on the next cell, with a resonant work ladder.
    load = 0
    for i in range(size-1):
        if bits[i+1] == 1:
            if bits[i] == 1 and load < size:
                bits[i], load = 0, load+1
            elif bits[i] == 0 and load > 0:
                bits[i], load = 1, load-1
    return bits, load

def energy_example(psi, slow):
    m, n = 64, 128
    j = np.arange(m+1)
    source = np.hypot(1., 2*(n-j))
    neutral = j
    cells = (4*j)//3
    battery = .75*cells
    residue = 2+source[0]-source-neutral-battery
    assert residue.min() >= 0 and residue.max() < 4.75
    bare = source+neutral+battery+residue
    assert max(abs(bare-bare[0])) < 1e-12
    # Memory initially entangled with an inert reference.
    bell = np.array([1., 0., 0., 1.])/sqrt(2.)
    K = path(m)
    joint = np.kron(K, np.eye(4))
    launch = np.kron(np.eye(m+1)[0], bell)
    state = evolve(joint, launch, 16.).reshape(m+1, 4)
    assert np.max(abs(state-psi[:, None]*bell)) < 1e-10
    assert np.max(abs(state.T @ state.conj()-np.outer(bell, bell))) < 1e-10
    L = int(cells.max())
    for q in range(L+1):
        row, amount = discharge([1]*q+[0]*(L-q), L)
        assert sum(row) == min(q, 1) and amount == max(0, q-1)
        assert q == 0 or row[q-1] == 1
    prob = abs(psi)**2
    stored = battery @ prob
    delivered = (.75*np.maximum(0, cells-1)) @ prob
    assert delivered >= stored-.75-1e-10 and delivered >= m/10-1.5
    print('n=128, m=64, Jt=16. Motion plus packets, cells and reserve have constant bare energy.')
    print('An entangled logical input survives. All 86 battery prefixes discharged reversibly.')
    print(f'Mean steps {j@prob:.6f}, stored energy {stored:.6f}, ladder gain {delivered:.6f}.')
    print(f'Weak first link, m=64 and Jt=m/3. Mean steps {slow:.9f}.')
    assert F(15, 16)**47 < F(1, 20) <= F(15, 16)**46
    print('47 independent trials give no high output with probability at most %.6f.' % (15/16)**47)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    dark_controls()
    examples = {m:check_path(m) for m in (8, 9, 16, 31, 32, 63, 64, 96, 127, 160)}
    print('10 exact acceleration identities, 170 finite-time checks and 10 weak links passed.')
    energy_example(*examples[64])

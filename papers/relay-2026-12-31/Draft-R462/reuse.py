"""R462 synthetic channel calculations. Python 3.11 and NumPy, no sampling."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import permutations, product
from math import ceil, log, log1p, pi, sin
import numpy as np


def adj(A):
    return A.conj().swapaxes(-2, -1)


def close(a, b):
    assert np.max(np.abs(a-b)) < 1e-10


def unitary(H, t):
    e, V = np.linalg.eigh(H)
    return (V*np.exp(-1j*t*e)) @ adj(V)


def channel(kraus):
    return np.einsum("nab,ncd->acbd", kraus, kraus.conj()).reshape(
        kraus.shape[1]**2, kraus.shape[1]**2) / len(kraus)


def channels(group, H, J, times):
    plus, minus = [], []
    for t in times:
        U, V = unitary(H, t), unitary(J, t)
        A, B = group @ U, U @ adj(V) @ group @ V
        plus.extend((A+B)/2)
        minus.extend((A-B)/2)
    return channel(np.array(plus)), channel(np.array(minus))


def probability(v):
    return np.trace(v.reshape((round(len(v)**.5),)*2)).real


def sectors():
    w = .1**2/4
    X = np.array([[0., 1.], [1., 0.]])
    group = np.stack([np.eye(4), np.diag([1., -1., 1., -1.])])
    H = np.kron(np.diag([0., pi/2]), X)
    rho = np.diag([1-w, 1-w, w, w])/2
    # The uniform endpoint grid integrates cos^2(pi t/2) exactly.
    plus, minus = channels(group, H, 0*H, np.linspace(0, 1, 17))
    close((plus+minus) @ rho.ravel(), rho.ravel())
    close(probability(minus @ rho.ravel()), w/4)
    limit = np.diag([1., 1., 0., 0.])
    close(np.linalg.matrix_power(adj(plus), 200) @ np.eye(4).ravel(), limit.ravel())
    Z = group[1]
    U = unitary(H, 1)
    diff = adj(U) @ Z @ U - Z
    close(np.trace(rho @ adj(diff) @ diff), 4*w)
    print("Two sectors. Discrepancy 0.1, initial mean minus probability 0.000625.")
    print("checks      fresh all-plus    reused all-plus    weakly moving first sector")
    delta = .001
    slow = .75 + sin(2*delta)/(8*delta)
    m = ceil(log(.01)/log1p(-.1**2/24))
    for k in (1, 2, 10, 100, m):
        actual = probability(np.linalg.matrix_power(plus, k) @ rho.ravel())
        close(actual, 1-w+w*.75**k)
        weak = (1-w)*slow**k + w*.75**k
        print(f"{k:6d}    {(1-w/4)**k:16.10f}    {actual:15.10f}    {weak:27.10f}")
    s = ceil(log(.01)/log1p(-w))
    assert (1-w)**s <= .01 < (1-w)**(s-1)
    print("Independent preparations necessary in this example at 1% risk"
          f" and zero exact-candidate rejection: {s}")
    print(f"Alternate-trial budget for an irreducible action: {2*m-1}")


def irreducible():
    # Standard 3-dimensional representation of S4, orthogonal to constants.
    Q, _ = np.linalg.qr(np.eye(4)[:, :3]-np.ones((4, 3))/4)
    group = np.stack([Q.T @ np.eye(4)[:, p] @ Q for p in permutations(range(4))])
    rho = np.eye(3)/3
    H = np.array([[.3, .8j, .2], [-.8j, .9, .1], [.2, .1, -.3]])
    J = .61*group[1]
    close(J, adj(J))
    plus, minus = channels(group, H, J, np.linspace(0, 2, 23))
    reset = plus + minus
    close(reset, np.outer(rho.ravel(), np.eye(3).ravel()))
    p = probability(minus @ rho.ravel())
    detection = (adj(minus) @ np.eye(3).ravel()).reshape(3, 3)
    assert np.linalg.eigvalsh(detection).min() >= (1-np.sqrt(1-2*p))/2 - 1e-11
    for bits in product((0, 1), repeat=4):
        v = rho.ravel()
        for i, bit in enumerate(bits):
            if i:
                v = reset @ v
            v = (plus, minus)[bit] @ v
        close(probability(v), p**sum(bits)*(1-p)**(4-sum(bits)))
    consecutive = probability(plus @ plus @ rho.ravel())
    assert abs(consecutive-(1-p)**2) > 1e-6
    print(f"Irreducible S4. Mean minus {p:.9f}.")
    print(f"Two consecutive plus {consecutive:.9f}, independent prediction {(1-p)**2:.9f}.")
    print("All 16 patterns on the first four odd trials agree with the independent law.")


def mixing():
    # Trivial plus sign sector with noncommuting true evolution.
    group = np.stack([np.eye(2), np.diag([1., -1.])])
    X = np.array([[0., 1.], [1., 0.]])
    plus, minus = channels(group, pi*X/2, 0*X, np.linspace(0, 1, 17))
    N = plus + minus
    uniform = np.eye(2).ravel()/2
    kappa = np.linalg.norm(N-np.outer(uniform, np.eye(2).ravel()), 2)
    assert 0 < kappa < 1
    for b in range(1, 9):
        v = np.linalg.matrix_power(N, b) @ np.diag([1., 0.]).ravel()
        distance = sum(abs(np.linalg.eigvalsh((v-uniform).reshape(2, 2))))/2
        assert distance <= kappa**b/2 + 1e-11
    print(f"Reducible mixing example. Hilbert-Schmidt contraction {kappa:.9f}.")


if __name__ == "__main__":
    sectors()
    irreducible()
    mixing()

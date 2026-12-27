"""One conserved pulse charge and an actuator carrying a species reference."""

from math import acos, cos, sin, sqrt
import os

if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"

import numpy as np


COINS = (.5, .6, .8)
ETA = -.25
I2 = np.eye(2)
I3 = np.eye(3)
DIM = 3**4*2
ID = np.eye(DIM)
Q = np.ones((3, 3))/3


def tensor(*ops):
    result = np.array([[1.]])
    for op in ops:
        result = np.kron(result, op)
    return result


def direct(*ops):
    eye = np.eye(len(ops))
    return sum(np.kron(np.diag(e), op) for e, op in zip(eye, ops))


def H(k, n=1):
    z = np.exp(1j*n*k)
    return np.array([[0, z], [z.conjugate(), 0]])


def free(k, c):
    s = sqrt(1-c*c)
    return np.diag(np.exp(1j*np.array([k, -k]))) @ np.array([[c, s], [s, -c]])


def gamma(c):
    return c/sqrt(1-c*c)


def D(k, c):
    return (1+ETA*(gamma(c)*cos(k))**2)*H(k)


def exchange(i, j):
    indices = np.arange(81).reshape((3,)*4).swapaxes(i, j).ravel()
    return np.eye(81)[indices]


def charge(q):
    return sum(tensor(*[q if j == i else I3 for j in range(4)], I2)
               for i in range(4))


# Order A,B1,B2,B3,direction. The injected actuator is |0,1,2>.
J = tensor(I3, I3[:, [0]], I3[:, [1]], I3[:, [2]], I2)
M = charge(Q)


def factors(k):
    # Every factor is a real coefficient times a Hermitian involution.
    for j, c in enumerate(COINS, 1):
        b = ETA*gamma(c)**2
        for n, coeff in ((1, 1+b/2), (3, b/4), (-1, b/4)):
            yield coeff, np.kron(exchange(0, j), H(k, n))


def act(parts, lam, start):
    out = start
    for a, involution in parts:
        out = cos(lam*a)*out + 1j*sin(lam*a)*(involution @ out)
    return out


def same(a, b, tol=3e-13):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def norm(a):
    return np.linalg.norm(a, ord=2)


def columns(out):
    return out.reshape(3, 54, 3, 2)


def leakage(out, i):
    # Maximum off-label amplitude for any input direction on carrier i.
    return norm(np.delete(columns(out)[:, :, i, :], i, axis=0).reshape(-1, 2))


def check_pulses(k):
    # A retaining pulse with a nontrivial actuator output.
    good = [(1., np.kron(np.eye(81), H(k))), (.4, np.kron(exchange(1, 2), H(k)))]
    W = act(good, .4, ID)
    same(W.conj().T @ W, ID)
    same(W @ M, M @ W)
    cols = columns(W @ J)
    assert norm((ID-J @ J.T) @ W @ J) > .1
    for i in range(3):
        assert leakage(W @ J, i) == 0
        same(cols[i, :, i], cols[0, :, 0])
    print("PASS  retaining pulse, same full output isometry on three labels")

    parts = list(factors(k))
    K = sum(a*op for a, op in parts)
    W = act(parts, .27, ID)
    same(W.conj().T @ W, ID)
    # Check also a different, complex, noncommuting choice of total charge.
    for total in (M, charge(np.array([[1, 1j, 0], [-1j, 0, .3], [0, .3, -1]]))):
        same(K @ total, total @ K)
        same(W @ total, total @ W)
    G = J.T @ K @ J
    expected = direct(*(D(k, c) for c in COINS))
    same(G, expected)
    beta = np.array([leakage(K @ J, i) for i in range(3)])
    transfers = columns(K @ J)
    delta_R = sqrt(2/3)
    for i in range(3):
        for j in range(i):
            diff = norm(D(k, COINS[i])-D(k, COINS[j]))
            pair = norm(transfers[j, :, i])+norm(transfers[i, :, j])
            assert 0 < abs(Q[i, j])*diff <= delta_R*pair
    print(f"Swap pulse at k={k:g}  charge commutator norm {norm(W @ M-M @ W):.3e}")
    print(f"Effective G1-G3 norm {norm(D(k, COINS[0])-D(k, COINS[2])):.8f}")
    print("lambda     maximum transfer probability divided by lambda squared, by input")
    for lam in (.1, .01, .001, .0001):
        out = act(parts, lam, J)
        ratio = np.array([(leakage(out, i)/lam)**2 for i in range(3)])
        print(f"{lam:7.4f}", *(f"{v:12.8f}" for v in ratio))
    print("limit  ", *(f"{v:12.8f}" for v in beta**2))
    same(ratio, beta**2, 2e-7)
    return parts


def check_rates():
    count = 0
    rates = []
    for speed in (0., .15, .30, .40):
        p = speed/sqrt(1-speed**2)
        predicted = (1+ETA*p*p)/sqrt(1+p*p)
        for c in COINS:
            for sign in (-1, 1):
                for mirror in (-1, 1):
                    k = mirror*acos(sign*p/gamma(c))
                    # Compress each actual actuator generator to the input state.
                    G = sum(a*(J.T @ (op @ J)) for a, op in factors(k))
                    same(G, direct(*(D(k, ci) for ci in COINS)))
                    i = COINS.index(c)
                    g = G[2*i:2*i+2, 2*i:2*i+2]
                    vals, vec = np.linalg.eig(free(k, c))
                    for z, col in zip(vals, vec.T):
                        rate = np.vdot(col, g @ col).real
                        same(rate, np.sign(z.real)*predicted)
                        count += 1
        rates.append((speed, predicted, sqrt(1-speed*speed)))
    print(f"PASS  {count} signed band responses from compressed swap generators")
    print("speed       shared rate   speed-one rate")
    for row in rates:
        print(*(f"{v:13.8f}" for v in row))


def fresh_actuators(k, parts):
    # Recycle the carrier, never the actuator. Both control arms are coherent.
    free_step = direct(*(free(k, c) for c in COINS))
    G = direct(*(D(k, c) for c in COINS))
    e, V = np.linalg.eigh(G)
    state = np.arange(1, 13) + 1j*np.arange(12, 0, -1)
    state /= np.linalg.norm(state)
    initial = np.outer(state, state.conj())
    print("T fresh actuators, lambda=1/T    trace distance   T times distance")
    for T in (16, 32, 64, 128, 256):
        kraus = np.zeros((27, 12, 12), complex)
        ideal = []
        for a, sign in enumerate((-1, 1)):
            sl = slice(6*a, 6*a+6)
            out = act(parts, sign/T, J @ free_step)
            kraus[:, sl, sl] = out.reshape(3, 27, 2, 6).transpose(1, 0, 2, 3).reshape(27, 6, 6)
            ideal.append((V*np.exp(1j*sign*e/T)) @ V.conj().T @ free_step)
        adjoint = kraus.conj().transpose(0, 2, 1)
        same((adjoint @ kraus).sum(axis=0), np.eye(12))
        psi = np.linalg.matrix_power(direct(*ideal), T) @ state
        rho = initial
        for _ in range(T):
            rho = (kraus @ rho @ adjoint).sum(axis=0)
        same(np.trace(rho), 1.)
        distance = .5*np.abs(np.linalg.eigvalsh(rho-np.outer(psi, psi.conj()))).sum()
        budget = sum(abs(a) for a, _ in parts)
        assert 0 < distance <= 2*budget**2/T + 1e-12
        print(f"{T:32d} {distance:16.8f} {T*distance:18.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    momentum = .37
    pulse = check_pulses(momentum)
    check_rates()
    fresh_actuators(momentum, pulse)

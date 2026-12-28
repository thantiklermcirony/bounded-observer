"""R358. Charge-conserving finite experiment. Python 3.11 and NumPy."""
from math import sqrt, sin, cos, pi, comb
import numpy as np


def check(a, b):
    assert np.max(np.abs(a-b)) < 3e-11


def tensor(*args):
    value = 1
    for x in args:
        value = np.kron(value, x)
    return value


I = np.eye(2)
H = np.array([[1., 1.], [1., -1.]])/sqrt(2)
J = np.array([[0., 1.], [-1., 0.]])
Xgate = np.array([[0., 1.], [1., 0.]])
zero, one = I
plus = (zero+one)/sqrt(2)
phase = (zero+1j*one)/sqrt(2)
aligned = (tensor(zero, zero)-tensor(one, one))/sqrt(2)
refs = (tensor(phase, phase), tensor(phase.conj(), phase.conj()), aligned)
S, A, R, T, X, Y = range(6)
eye = np.eye(64)


def op(k, a):
    return tensor(*[a if j == k else I for j in range(6)])


def ctrl(k, bit, target, a):
    p = op(k, np.diag([1-bit, bit]))
    return eye + p @ (op(target, a) - eye)


def cx(k, t):
    return ctrl(k, 1, t, Xgate)


swap = cx(S, A) @ cx(A, S) @ cx(S, A)
V = op(S, H) @ swap
analyze = op(S, H) @ ctrl(S, 0, T, J.T)


def gates(route, g):
    read = g == 3
    pulse = cx(S, X) if read else ctrl(S, 0, R, np.linalg.matrix_power(J, g))
    if route == 'main':
        flight = V
        clean = cx(X, A) if read else op(A, H) @ ctrl(A, 0, R, np.linalg.matrix_power(J, -g))
    else:
        assert not read
        flight = analyze
        k = g-1
        clean = eye if k == 0 else (
            op(R, (I-k*J)/sqrt(2)) @ ctrl(Y, 1, R, np.linalg.matrix_power(J, -k)))
    return np.stack([V, pulse, flight, cx(S, Y), cx(Y, S), clean])


def check_clock(G, launch, end):
    # Full 13-position, 64-work-coordinate Hamiltonian action in the logical sector.
    # All physical configurations in this sector have the same bare energy.
    G = np.concatenate([G, np.repeat(eye[None], 6, axis=0)])
    n = len(G)
    weights = np.sqrt(np.arange(1, n+1)*np.arange(n, 0, -1))/n
    mats = weights[:, None, None]*G

    def action(v):
        w = np.zeros_like(v)
        w[1:] += np.einsum('kij,kja->kia', mats, v[:-1])
        w[:-1] += np.einsum('kji,kja->kia', mats, v[1:])
        return w

    psi = np.zeros((n+1, 64, len(refs)), complex)
    psi[0] = launch
    check(np.sum(abs(action(psi))**2, axis=(0, 1)), 1/n)
    dt = pi*n/2/24
    for step in range(1, 49):
        term = psi.copy()
        for j in range(1, 20):
            term = (-1j*dt/j)*action(term)
            psi += term
        angle = step*dt/n
        coeff = np.array([sqrt(comb(n, k))*(-1j*sin(angle))**k*cos(angle)**(n-k)
                          for k in range(n+1)])
        check(np.sum(abs(psi)**2, axis=1), abs(coeff[:, None])**2)
        check(psi[6:], coeff[6:, None, None]*end)
        if step == 24:
            check(psi[n], (-1j)**n*end)
        if step == 48:
            check(psi[0], (-1)**n*launch)


def run():
    check(J @ phase, 1j*phase)
    check((-tensor(J, J)) @ aligned, aligned)
    check(aligned.reshape(2, 2) @ aligned.reshape(2, 2).T, I/2)
    launch = np.stack([tensor(zero, zero, r, zero, zero) for r in refs], axis=1)
    assert all(np.array_equal(gates('main', g)[1], gates('cal', g)[1]) for g in range(3))
    for route, num in [('cal', 3), ('main', 4)]:
        for g in range(num):
            G = gates(route, g)
            check(G.transpose(0, 2, 1) @ G, eye)
            psi = launch
            for i, gate in enumerate(G):
                psi = gate @ psi
                if i == 0:
                    check(np.sum(abs(psi[32:])**2, axis=0), .5)
                if i == 3:
                    prob = np.sum(abs(psi.reshape(16, 4, len(refs)))**2, axis=0)
            first = plus if g == 3 else zero
            last = zero if route == 'cal' and g == 1 else plus
            end = np.stack([tensor(zero, zero, r, first, last) for r in refs], axis=1)
            check(psi, end)
            check(prob, abs(tensor(first, last)[:, None])**2)
            print(route, g, 'XY =', ' '.join(f'{v:.2f}' for v in prob[:, 0]))
            check_clock(G, launch, end)
    trials = 5800
    n = 12*trials
    assert 3**(n//2)*10**4347 < 4**(n//2)
    print('Seven instructions, three reference states, 21 exact-output targets checked numerically.')
    print('Static Hamiltonian, 832 coordinates, 48 times per input, all checks within 3e-11.')
    print('For 5800 instructions, occupied rails', 5+4*trials, 'clock positions', n+1)
    print('Calculated unfinished probability in read window below 10^-4347.')


if __name__ == '__main__':
    run()

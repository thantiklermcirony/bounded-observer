"""R345. Direct path-spin calculations. Run python -B line.py with NumPy."""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
import numpy as np

if not __debug__:
    raise RuntimeError("Use assertions.")
rng = np.random.default_rng(345)
tol = 3e-11


def near(x, y):
    assert np.max(np.abs(np.asarray(x) - y)) < tol


def trace_distance(a, b):
    return np.sum(np.abs(np.linalg.eigvalsh(a-b))) / 2


def outer(x):
    return np.outer(x, np.conj(x))


def splitter(theta):
    return np.cos(theta)*np.eye(2) + 1j*np.sin(theta)*np.array([[0, 1], [1, 0]])


def gate(n, i, w):
    # Occupied-site order i,i+1 maps to the two-qubit strings 10,01.
    local = np.eye(4, dtype=complex)
    local[np.ix_([2, 1], [2, 1])] = w
    local[3, 3] = np.linalg.det(w)
    return np.kron(np.kron(np.eye(2**i), local), np.eye(2**(n-i-2)))


def draw(shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def path(n, fixed):
    many = np.eye(2**n, dtype=complex)
    single = np.eye(n, dtype=complex)
    for _ in range(6*n):
        i = int(rng.integers(n-1))
        w = splitter(np.pi/4) if fixed else np.linalg.qr(draw((2, 2)))[0]
        many = gate(n, i, w) @ many
        single[i:i+2] = w @ single[i:i+2]
    return many, single


def memory(n, d, spectator=1):
    # Ordinary spin order, no fermionic reordering, inactive spectator last.
    order = np.moveaxis(np.arange(2**n).reshape((2,)*n), d, 0).reshape(2, -1)
    p = np.kron([(-1)**i.bit_count() for i in range(2**d)],
                np.ones(2**(n-1-d)*spectator))
    return order, p


def outputs(U, n, d, rho, spectator=1):
    order, _ = memory(n, d, spectator)
    blocks = []
    err = []
    for x in (0, 1):
        contributions = []
        for y in (0, 1):
            K = np.kron(U[np.ix_(order[y], order[x])], np.eye(spectator))
            contributions.append(K @ rho @ K.conj().T)
        err.append(np.trace(contributions[1-x]).real)
        blocks.append(sum(contributions))
        near(np.trace(blocks[-1]), 1)
    return np.array(err), blocks[0], blocks[1]


def randomized():
    cases = end = 0
    for n in range(2, 7):
        for fixed in (False, True):
            for _ in range(3):
                U, V = path(n, fixed)
                for d in range(n):
                    _, parity = memory(n, d, 2)
                    pp = np.outer(parity, parity)
                    a = draw((len(parity), 4))
                    rho = a @ a.conj().T
                    rho /= np.trace(rho)
                    for s in (rho, rho*(1+pp)/2):
                        e, m0, m1 = outputs(U, n, d, s, 2)
                        E = sum(e)
                        k = trace_distance(s, pp*s)
                        delta = 1-abs(V[d, d])**2
                        assert abs(E-delta) <= delta*k + tol
                        # The best measurement commuting with left parity.
                        dist = trace_distance(m0*(1+pp)/2, m1*(1+pp)/2)
                        assert dist <= k+E+tol
                        if d in (0, n-1):
                            near(trace_distance(m0, m1), E)
                            near(E, delta)
                            end += 1
                        if k < tol:
                            near(E, delta)
                            for j in range(n):
                                if d == j:
                                    continue
                                ix = j-int(j>d)
                                occ = np.kron(np.tile(np.repeat([0, 1], 2**(n-2-ix)),
                                                      2**ix), np.ones(2))
                                near(occ @ np.diag(m1-m0), abs(V[j, d])**2)
                        cases += 1
    print(cases, "path cases on 2 to 6 sites with an idle spectator, including",
          end, "endpoint equalities.")


def sharpness():
    G = [gate(3, i, splitter(np.pi/4)) for i in (0, 1)]
    C = np.linalg.matrix_power(G[0], 6) @ G[1] @ np.linalg.matrix_power(G[0], 2)
    L, R = np.eye(4)[[2, 1]]
    e, m0, m1 = outputs(C, 3, 1, outer(L))
    near(e, 0)
    near(m0, outer((L-R)/np.sqrt(2)))
    near(m1, outer((L+R)/np.sqrt(2)))
    near(trace_distance(m0, m1), 1)
    near(np.diag(m0), np.diag(m1))
    print("Nine identical half-swaps. Basis memory gives orthogonal joint outputs with equal occupations.")
    count = 0
    for k in np.linspace(0, 1, 11):
        for phase, delta in ([(0., t) for t in np.linspace(0, 1, 11)] +
                             [(p, 1.) for p in np.linspace(0, np.pi, 11)]):
            psi = (L+np.exp(1j*phase)*R)/np.sqrt(2)
            rho = (1-k)*(outer(L)+outer(R))/2 + k*outer(psi)
            P = np.diag([1, 1, -1, -1])
            near(trace_distance(rho, P@rho@P), k)
            U = gate(3, 1, splitter(np.arcsin(np.sqrt(delta)))) @ C
            e, m0, m1 = outputs(U, 3, 1, rho)
            near(e, delta*(1-k*np.cos(phase))/2)
            gap = np.sum(np.diag(m1-m0)[[1, 3]]).real
            near(gap, min(1., k+sum(e)))
            count += 1
    print(count, "three-site saturation checks, including coherent single-site records at zero return error.")
    count = 0
    for phase, delta in ([(0., t) for t in np.linspace(0, 1, 11)] +
                         [(p, 1.) for p in np.linspace(0, np.pi, 11)]):
        psi = np.kron([1., 1.], [1., np.exp(1j*phase)]) / 2
        U = gate(3, 1, splitter(np.arcsin(np.sqrt(delta)))) @ C
        e, m0, m1 = outputs(U, 3, 1, outer(psi))
        near(e, delta*(1-0.5*np.cos(phase))/2)
        gap = np.sum(np.diag(m1-m0)[[1, 3]]).real
        near(gap, min(1., 0.5+sum(e)))
        count += 1
    print(count, "coherent product preparations attain the separable occupation bound.")


if __name__ == "__main__":
    randomized()
    sharpness()

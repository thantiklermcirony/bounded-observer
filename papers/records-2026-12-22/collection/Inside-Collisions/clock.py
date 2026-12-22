"""Two-attempt autonomous comparator. Python 3, NumPy and SciPy, no network.
Full finite work and clock in each classical control sector. No sampled events.
Carrier sources are exactly restricted to their restored neutral eigenspaces.
"""
from itertools import product
from math import cos, sin, pi, sqrt
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from math import factorial
from scipy.sparse.linalg import expm_multiply

n, m = 2, 4
g, tau = 1., 2.
T = tau/g
omega = pi/(2*T)
# Target integer 4a + 2b + c. Two bath pairs and two archive pairs.
# Each pair is base 3 with digits 0 blank, 1 sum, 2 difference.
shape = (8, 9, 9, 9, 9)
dim = int(np.prod(shape))
index = np.arange(dim)
labels = np.unravel_index(index, shape)
start = 6  # target 110 can expose either even or odd, depending on the edge.
psi = np.zeros(3*dim, complex)
psi[np.ravel_multi_index((start, 0, 0, 0, 0), shape)] = 1
u, v = 1/n, 1/m
rho = np.hypot(u, v)
rot = np.array([[1., 0., 0.], [0., 1/sqrt(2), 1/sqrt(2)], [0., 1/sqrt(2), -1/sqrt(2)]])
drive = np.array([[0., u, v], [u, 0., 0.], [v, 0., 0.]])
one = rot@drive@rot.T
I = np.eye(3)
pair = np.kron(one, I)+np.kron(I, one)


def near(a, b):
    assert np.linalg.norm(a-b) < 2e-10


def at(op, k):
    before, after = int(np.prod(shape[:k])), int(np.prod(shape[k+1:]))
    return sparse.kron(sparse.eye(before), sparse.kron(op, sparse.eye(after)),
                       format="csr")


# Both fresh bath pairs evolve under the same two independent source gains.
F = g*(at(pair, 1)+at(pair, 3))


def step(k, edge, coin):
    # Permutation on *all* basis states, including nonblank archive slots.
    z, bath = labels[0], labels[k]
    x, y = (z >> (2-edge)) & 1, (z >> (1-edge)) & 1
    accepted = (bath == 4) | (bath == 8)   # 11 or 22
    exchange = accepted & (x == y)
    shuffle = accepted & (x != y) & (coin == 1)
    newbit = (bath == 8).astype(int)
    a = np.where(exchange, newbit, np.where(shuffle, y, x))
    b = np.where(exchange, newbit, np.where(shuffle, x, y))
    dst = list(labels)
    dst[0] = z + ((a-x) << (2-edge)) + ((b-y) << (1-edge))
    dst[k] = np.where(exchange, 4+4*x, bath)
    dst[k+1] = (labels[k+1]+bath) % 9
    perm = np.ravel_multi_index(tuple(dst), shape)
    assert np.all(np.bincount(perm, minlength=dim) == 1)
    hop = sparse.csr_matrix((np.ones(dim), (perm, index)), shape=(dim, dim))
    return perm, hop


steps = {(i, e, b): step(i, e, b) for i in (1, 3) for e, b in product(range(2), repeat=2)}


def onsite(p):
    inv = np.argsort(p)
    return F[inv, :][:, inv]


def hamiltonian(e1, c1, e2, c2):
    p, a = steps[1, e1, c1]
    q, b = steps[3, e2, c2]
    a, b = omega*sqrt(2)*a, omega*sqrt(2)*b
    H = sparse.bmat([[F, a.T, None], [a, onsite(p), b.T],
                     [None, b, onsite(q[p])]], format="csr")
    assert (H-H.T).nnz == 0
    return H


def sequential(t, e1, c1, e2, c2, j):
    # Independent branch enumeration using analytical unrotated exposure.
    wave = rot@np.array([cos(g*t*rho), -1j*sin(g*t*rho)*u/rho,
                         -1j*sin(g*t*rho)*v/rho])
    weights = np.kron(wave, wave)
    strip = np.zeros(shape, complex)
    for bi, bj in product(range(9), repeat=2):
        bits = [1, 1, 0]
        record = []
        for a, (x, edge, coin) in enumerate([(bi, e1, c1), (bj, e2, c2)]):
            old, saved = x, 0
            if a < j:
                saved = x
                l, r = divmod(x, 3)
                if l == r and l:
                    pair0 = bits[edge:edge+2]
                    if pair0[0] == pair0[1]:
                        old = 4*(1+pair0[0])
                        bits[edge:edge+2] = [l-1, r-1]
                    elif coin:
                        bits[edge:edge+2] = pair0[::-1]
            record.extend([old, saved])
        target = 4*bits[0]+2*bits[1]+bits[2]
        strip[(target, *record)] += weights[bi]*weights[bj]
    return strip.ravel()


def reference(t, controls):
    u, v = cos(omega*t), -1j*sin(omega*t)
    return np.concatenate([amp*sequential(t, *controls, j)
                           for j, amp in enumerate((u*u, sqrt(2)*u*v, v*v))])


print(f"n={n}, m={m}, tau={tau:g}, attempts=2, target=110, bath/archives initially blank")
print(f"work per control={dim}, clock levels=3, total with 16 control sectors={3*dim*16}")
print("Static block Hamiltonian, off-time check in one sector and all sectors at transfer.")
out = np.zeros(8)
for ctrl in product(range(2), repeat=4):
    H = hamiltonian(*ctrl)
    if ctrl == (0, 1, 1, 0):
        t = .63*T
        y = expm_multiply(-1j*t*H, psi)
        near(y, reference(t, ctrl))
        print(f"t/T=0.63 clock law:", *(f"{p:.8f}" for p in np.sum(abs(y.reshape(3,-1))**2, axis=1)))
    y = expm_multiply(-1j*T*H, psi)
    near(y, reference(T, ctrl))
    near(y[:2*dim], 0.)
    out += np.sum(abs(y[2*dim:].reshape(8,-1))**2, axis=1)/16
print("target law 000..111:", *(f"{v:.9f}" for v in out))
near(out.sum(), 1.)
near(out[[1, 2, 4, 7]], 0.)
print("PASS: 16 controls, full clock amplitudes and stored history, tolerance 2e-10.")


def prefix_clock(ctrl):
    e1, c1, e2, c2 = ctrl
    full = expm(-1j*tau*pair)
    # Degree chosen by a source-independent norm majorant.
    degree = 0
    while (2*sqrt(2)*tau)**(degree+1)/factorial(degree+1) > 1e-12:
        degree += 1
    term = poly = np.eye(9)
    for k in range(1, degree+1):
        term = (-1j*tau/k)*pair@term
        poly = poly+term
    assert np.linalg.norm(poly-full, 2) < 1e-12
    print(f"Sequential variant, source-independent Taylor degree for 1e-12: {degree}")
    a = omega*sqrt(2)*(steps[1, e1, c1][1]@at(full, 1))
    b = omega*sqrt(2)*(steps[3, e2, c2][1]@at(full, 3))
    return sparse.bmat([[None, a.getH(), None], [a, None, b.getH()],
                        [None, b, None]], format="csr")


ctrl = (0, 1, 1, 0)
H = prefix_clock(ctrl)
for t in (.63*T, T):
    state = expm_multiply(-1j*t*H, psi).reshape(3, dim)
    amp = -1j*sin(omega*t)
    near(state[0], cos(omega*t)**2*psi[:dim])
    # All unvisited registers remain blank in the sequential variant.
    mask = (labels[3] == 0) & (labels[4] == 0)
    near(state[1][~mask], 0.)
    # Generate the one-step prefix independently, suppressing bath 2.
    wave = rot@np.array([cos(tau*rho), -1j*sin(tau*rho)*u/rho,
                         -1j*sin(tau*rho)*v/rho])
    first = np.zeros(shape, complex)
    first[start, :, 0, 0, 0] = np.kron(wave, wave)
    prefix = steps[1, ctrl[0], ctrl[1]][1]@first.ravel()
    near(state[1], sqrt(2)*cos(omega*t)*amp*prefix)
    near(state[2], amp**2*sequential(T, *ctrl, 2))
print("PASS: fixed-link prefix clock amplitudes at t/T=0.63 and 1, one control sector.")

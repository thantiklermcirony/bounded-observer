"""Two pointers coupled by a fixed generator. Python 3.11, NumPy and SciPy."""
import os

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.linalg import block_diag, eigh, expm, hessenberg
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import expm_multiply


def check(ok):
    if not ok:
        raise ArithmeticError("two-pointer comparison failed")


def spectral(M):
    p = np.convolve(np.ones(M)/M, np.ones(M)/M)
    return np.sqrt(p), M + np.pi*np.arange(len(p))


def pointer(M):
    # Move the ready vector to site zero and tridiagonalize fixing that site.
    u, w = spectral(M)
    v = u.copy()
    v[0] -= 1
    R = np.eye(len(u))-2*np.outer(v, v)/(v@v)
    H, V = hessenberg((R*w)@R.T, calc_q=True)
    B = R@V
    J = diags([np.diag(H, -1), np.diag(H), np.diag(H, 1)], [-1, 0, 1], format="csr")
    check(np.linalg.norm(B[:, 0]-u) < 1e-12)
    check(np.linalg.norm(B@(J@B.T)-np.diag(w)) < 1e-9)
    P = diags([1.]+[0.]*(len(u)-1))
    Q = eye(len(u))-P
    return J, Q@J@Q, P, Q


def relay(m, n, connected=True):
    J1, A1, P1, Q1 = pointer(m)
    J2, A2, P2, Q2 = pointer(n)
    I1, I2 = eye(J1.shape[0]), eye(J2.shape[0])
    following = kron(P1, A2)+kron(Q1, J2 if connected else A2)
    # The port sign changes only the first pointer's generator.
    C = [(kron(first, I2)+following).tocsr() for first in (A1, J1)]
    Q = [kron(Q1, I2), kron(I1, Q2)]
    start = np.zeros(C[0].shape[0], dtype=complex)
    start[0] = 1
    check(np.linalg.norm(C[0]@start) < 1e-13)
    check(np.linalg.norm(Q[1]@(C[1]@start)) < 1e-13)
    # Secondary departure is second order in amplitude after a first flip.
    coeff = np.linalg.norm(Q[1]@(C[1]@(C[1]@start)))
    expected = np.pi**2*np.sqrt((m*m-1)*(n*n-1))/6 if connected else 0.
    check(abs(coeff-expected) < 1e-9)
    return C, Q, start


def trajectory(model, flips, reads, until):
    # Source impulses are given. Only requested readings project the state.
    C, Q, psi = model
    sign = 0
    prev = 0.
    for time, bit in sorted([(t, -1) for t in flips]+list(reads)+[(until, 2)]):
        check(prev <= time <= until)
        if time > prev:
            psi = expm_multiply((-1j*(time-prev))*C[sign], psi)
        if bit == -1:
            sign ^= 1
        elif bit < 2:
            psi = Q[bit]@psi
        prev = time
    def norm2(x):
        return np.vdot(x, x).real
    return np.array([norm2(psi), norm2(Q[0]@psi), norm2(Q[1]@psi),
                     norm2(Q[1]@(Q[0]@psi))])


def dense(m, n, flips, reads):
    # Independent evolution in the original spectral bases, keeping both port signs.
    def matrices(M):
        u, w = spectral(M)
        P = np.outer(u, u)
        Q = np.eye(len(u))-P
        return u, np.diag(w), (Q*w)@Q, P, Q
    u, J, A, P, Q = matrices(m)
    v, L, B, R, S = matrices(n)
    Iv, Iu = np.eye(len(v)), np.eye(len(u))
    following = np.kron(P, B)+np.kron(Q, L)
    G = block_diag(np.kron(A, Iv)+following, np.kron(J, Iv)+following)
    ops = [np.kron(np.eye(2), np.kron(Q, Iv)), np.kron(np.eye(2), np.kron(Iu, S)),
           np.kron(np.array([[0, 1], [1, 0]]), np.eye(len(u)*len(v)))]
    x = np.kron([1., 0.], np.kron(u, v))
    prev = 0.
    for t, bit in sorted([(t, -1) for t in flips]+list(reads)):
        x = ops[bit]@(expm(-1j*(t-prev)*G)@x)
        prev = t
    return np.vdot(x, x).real


def hidden(m, n, rng):
    C, Q, x = relay(m, n)
    G = block_diag(C[0].toarray(), C[1].toarray())
    a = min(m, n)
    eig = np.linalg.eigvalsh(G)
    check(abs(eig[0]) < 1e-11 and eig[1] >= a-1e-11)
    N = len(x)
    e = np.r_[x, np.zeros(N)]
    count = 0
    for d in (1, 2, 3):
        raw = rng.normal(size=(2*d, 2*d))+1j*rng.normal(size=(2*d, 2*d))
        h = raw+raw.T.conj()
        w = np.linalg.eigvalsh(h)
        h = (2*h-(w[0]+w[-1])*np.eye(2*d))/(w[-1]-w[0])
        launch = np.kron(e[:, None], np.eye(d))
        for K in (.05*a, .17*a, .4*a):
            # Tensor order is port, pointer pair, hidden memory.
            hidden_op = np.kron(K*h, np.eye(N)).reshape(2, d, N, 2, d, N)
            hidden_op = hidden_op.transpose(0, 2, 1, 3, 5, 4).reshape(2*N*d, -1)
            w, U = eigh(np.kron(G, np.eye(d))+hidden_op)
            for t in (.03, .37, .7, 1.):
                f = U@(np.exp(-1j*t*w)[:, None]*(U.T.conj()@launch))
                departure = f-launch@(launch.T.conj()@f)
                # Worst initial private vector for any departure at this one time.
                bound = (2*K/a)**2
                check(np.linalg.norm(departure, 2)**2 <= bound+2e-11)
                lit = f.reshape(2, N, d, d)[:, 1:].reshape(-1, d)
                check(np.linalg.norm(lit, 2)**2 <= bound+2e-11)
                count += 1
    return count


if __name__ == "__main__":
    np.random.seed(451)
    print("Unit duration. Triangular pointer weights, gap a_i=M_i, spacing pi.")
    print("Both start ready. Sign flips act only on the port.")
    print("No intermediate read. Columns are separate final event probabilities.")
    print(" M1 M2    prescribed flip times      end    first     second      both")
    cases = [([.10], .12), ([.10], .30), ([.10], .70), ([.10, .25], .70),
             ([.10, .11], .70), ([.10, .25, .50, .58], 1.)]
    orders = [((.70, 0), (.94, 1)), ((.70, 1), (.94, 0)),
              ((.70, 0), (.70, 1), (.85, 0), (.94, 1))]
    records = []
    for m, n in ((4, 3), (12, 4), (24, 6), (48, 8), (4, 24)):
        model = relay(m, n)
        check(np.allclose(trajectory(model, [], [], 1.), [1., 0., 0., 0.], atol=1e-11))
        for flips, end in cases:
            mass, p, q, both = trajectory(model, flips, [], end)
            check(abs(mass-1) < 2e-10 and both <= min(p, q)+2e-10)
            word = ",".join(f"{t:.2f}" for t in flips)
            print(f"{m:3d} {n:2d}  {word:>23s}   {end:.2f}  {p:.7f}  {q:.7f}  {both:.7f}")
        # Disabling the relay leaves the second pointer blank after a port flip.
        _, on, off, _ = trajectory(relay(m, n, False), [.1], [], .70)
        check(off < 1e-20 and on > .9)
        for flips in ([.10], [.10, .25, .50, .58]):
            values = [trajectory(model, flips, r, .94)[0] for r in orders]
            check(min(values) >= 0 and max(values) <= 1+2e-10)
            records.append((m, n, len(flips), values))
    print("All lit joint probabilities with actual selective inspections.")
    print("AB at .70,.94. BA reverses labels. ABAB at .70,.70,.85,.94.")
    print(" M1 M2   flips       AB         BA       ABAB")
    for m, n, number, values in records:
        print(f"{m:3d} {n:2d}   {number:3d}    "+"  ".join(f"{p:.7f}" for p in values))
    small = relay(3, 2)
    for flips in ([], [.1], [.1, .25], [.1, .25, .50, .58]):
        for reads in orders:
            check(abs(trajectory(small, flips, reads, .94)[0]-dense(3, 2, flips, reads)) < 2e-11)
    rng = np.random.default_rng(1451)
    tries = sum(hidden(m, n, rng) for m, n in ((2, 2), (3, 2), (2, 4)))
    print("Five no-event and five disconnected controls passed.")
    print("Twelve explicit dense port comparisons passed.")
    print(tries, "closed single-time gap bounds over hidden launches passed.")
    print("Synthetic examples. Repeated false alarm control requires a separate argument.")

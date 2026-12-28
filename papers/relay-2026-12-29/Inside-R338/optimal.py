"""R338. Exact identities checked numerically on four amplitudes. NumPy only."""
from math import cos, sin, pi, sqrt, hypot
import numpy as np

X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
J = np.array([[0., -1.], [1., 0.]])
I = np.eye(2)
kron = np.kron
Ax, Ay = kron(X, I), -kron(Y, Y)
Bx, By = kron(X, Z), kron(X, X)
u = kron([0, 1], [1, 1j])/sqrt(2)
basis = np.column_stack([u, Bx@u, Ax@u, Ax@Bx@u])
swap = np.eye(4)[:, [0, 2, 1, 3]]
rng = np.random.default_rng(338)
tol = 3.e-11

def adj(M):
    return M.conj().T

def close(A, B):
    assert np.max(np.abs(np.asarray(A)-B)) < tol

def pulse(R, x, y, tau):
    lower = (x*I+y*J)@np.diag([1, R])
    H = np.block([[0*I, lower.T], [lower, 0*I]])
    c, b = (1+R)/2, (1-R)/2
    close(H, c*(x*Ax+y*Ay) + b*(x*Bx+y*By))
    lam, vec = np.linalg.eigh(H)
    return (vec*np.exp(-1j*tau*lam))@adj(vec)

def F(U, W):
    # W inserts a tag and logical qubit into the physical basis.
    M = (adj(W)@U@W).reshape(2, 2, 2, 2)
    return np.linalg.norm(np.trace(M, axis1=1, axis2=3))**2/8

def survival(U, W, psi):
    # psi is a logical by reference array, with Frobenius norm one.
    M = (adj(W)@U@W).reshape(2, 2, 2, 2)
    overlaps = np.einsum("ir,aibj,jr->ab", psi.conj(), M, psi)
    return np.linalg.norm(overlaps)**2/2

def random_complex(n):
    return rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))

def single(alpha, R, theta, sign=1):
    beta = alpha*R
    U = pulse(R, cos(theta), sin(theta), sign*alpha)
    D = np.array([[1, 1], [np.exp(1j*theta), -np.exp(1j*theta)]])/sqrt(2)
    W = basis@kron(D, D)
    pairs = [W, W@swap, W[:, [0, 3, 1, 2]]]
    expected = [cos((alpha-beta)/2)**2, cos((alpha+beta)/2)**2,
                (cos(alpha)**2+cos(beta)**2)/2]
    close([F(U, V) for V in pairs], expected)
    close(F(U, basis), expected[0])
    close(F(U, basis@swap), expected[1])
    best = max(expected)
    W = pairs[int(np.argmax(expected))]
    close(survival(U, W, I/sqrt(2)), best)
    psi = random_complex(2)
    psi /= np.linalg.norm(psi)
    z = np.vdot(psi, Z@psi).real
    close(survival(U, W, psi), best+(1-best)*z*z)
    # Reverse the logical order within the second tag. The first two
    # pairings then implement dephasing, even away from their winning range.
    rho = psi@adj(psi)
    for pair, rate in zip(pairs[:2], expected[:2]):
        W = pair[:, [0, 1, 3, 2]]
        V = adj(W)@U@W
        out = V@kron(I/2, rho)@adj(V)
        close(np.trace(out.reshape(2, 2, 2, 2), axis1=0, axis2=2),
              rate*rho+(1-rate)*Z@rho@Z)
    for _ in range(25):
        V = np.linalg.qr(random_complex(4))[0]
        assert F(U, V) <= best + tol
    return expected

def revival():
    # Tag-major ordering, with a different tag basis on the second block.
    W = np.block([[I, 0*I], [0*I, (I-1j*X)/sqrt(2)]])@swap
    for theta in np.linspace(0., pi, 129):
        U = pulse(2., cos(theta), sin(theta), pi)
        close(U, -np.block([[Z, 0*I], [0*I, cos(2*theta)*Z+sin(2*theta)*X]]))
        close(F(U, W), .5)
    for _ in range(200):
        V = np.linalg.qr(random_complex(4))[0]
        assert F(pulse(2, 1, 0, pi), V)+F(pulse(2, 0, 1, pi), V) <= 1+tol

def sequence(R):
    L = pi/(2*max(1, R))
    expected = cos((1-R)*L/2)**2
    U = np.eye(4)
    for _ in range(8):
        U = pulse(R, 1., 0., L/8)@U
    close(F(U, basis), expected)
    for _ in range(120):
        U = np.eye(4)
        for s in rng.dirichlet(np.ones(8)):
            x, y = rng.normal(size=2)
            tau = rng.choice([-1., 1.])*s*L/hypot(x, y)
            U = pulse(R, x, y, tau)@U
        psi = random_complex(2)
        psi /= np.linalg.norm(psi)
        assert survival(U, basis, psi) >= expected - tol
        assert F(U, basis) >= expected - tol
    print(f"R={R:.3f}  L={L:.6f}  aligned survival={expected:.9f}  120 sequences above or at bound")

if __name__ == "__main__":
    close(adj(basis)@basis, np.eye(4))
    for M, label in [(Ax, kron(X,I)), (Ay, kron(Y,I)), (Bx, kron(I,X)), (By, kron(I,Y))]:
        close(adj(basis)@M@basis, label)
    print("Fixed change of basis verified.")
    print("Known direction. Entries are the three pairing fidelities.")
    for a, R in [(.6, .5), (pi/2, 3), (pi, 2), (1.2, 1)]:
        values = single(a, R, .71)
        print(f"alpha={a:.6f}  R={R:.3f}  "+"  ".join(f"{x:.9f}" for x in values))
    for _ in range(196):
        single(rng.uniform(.001, 12), rng.uniform(.05, 5),
               rng.uniform(-pi, pi), rng.choice([-1, 1]))
    print("200 pulses, 5000 random factorizations. No bound violations.")
    revival()
    print("alpha=pi, beta=2pi. 129 directions at F=1/2, 200 orthogonal-direction sums <= 1.")
    print("Unknown sequences of eight pulses, one fixed factorization.")
    for R in (.2, .5, 1., 2., 7.):
        sequence(R)

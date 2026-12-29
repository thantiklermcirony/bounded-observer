"""Contact.md. Synthetic checks, Python 3.11 and NumPy. No optimization."""
import numpy as np

rng = np.random.default_rng(40612)
psi = np.array([[0., 1.], [-1., 0.]])/np.sqrt(2)
K = np.array([0, 1, 1, 2])
total = np.r_[K, K+1]
g, b, a, e = np.eye(4, dtype=complex)


def adj(U):
    return U.conj().T


def n2(x):
    return np.vdot(x, x).real


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-11, atol=2e-11)


def random_unitary(n):
    return np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))[0]


def rotate_middle():
    W = np.eye(4, dtype=complex)
    W[1:3, 1:3] = random_unitary(2)
    return W


def conserving(J):
    close(adj(J)@J, np.eye(8))
    close(J*total, total[:, None]*J)


def random_gate():
    J = np.zeros((8, 8), complex)
    for t in range(4):
        i = np.flatnonzero(total == t)
        J[np.ix_(i, i)] = random_unitary(len(i))
    return J


def operators(J, other):
    # The reversed contact order is first J then other.
    # Pair output rows are 00, 01, 10, 11 in this order of contacts.
    J1 = J.reshape(2, 4, 2, 4)
    J2 = other.reshape(2, 4, 2, 4)
    G = np.sqrt(2)*np.einsum("uair,vbja,ij->uvbr", J1, J2, psi)
    G = G.reshape(4, 4, 4)
    close(sum(adj(x)@x for x in G), 2*np.eye(4))
    for x, change in zip(G, (1, 0, 0, -1)):
        close(K[:, None]*x-x*K, change*x)
    # Compare the first output from a full reverse pair with direct contact
    # against its initially mixed first wire. This is an operator identity.
    C, D = J1[1, :, 0], J1[1, :, 1]
    close(adj(G[2])@G[2]+adj(G[3])@G[3], adj(C)@C+adj(D)@D)
    return G


def products(G):
    # Rows indexed by later reverse pair, earlier reverse pair.
    return (G[:, None]@G[None, :]).reshape(16, 16)


def four_calls(J, other):
    # Explicit purification with four wire axes, register, and its reference.
    y = np.einsum("ij,kl,ar->ijklar", psi, psi, np.eye(4)/2)
    for i, gate in enumerate((J, other, J, other)):
        block = np.moveaxis(y, (i, 4), (0, 1))
        u = (gate @ block.reshape(8, -1)).reshape(block.shape)
        y = np.moveaxis(u, (0, 1), (i, 4))
    return y.transpose(2, 3, 0, 1, 4, 5).reshape(16, 16)


def equal_gate_checks():
    for _ in range(80):
        J = random_gate()
        conserving(J)
        A, B, C, D = J[:4, :4], J[:4, 4:], J[4:, :4], J[4:, 4:]
        G = operators(J, J)
        close(G, np.stack([B@A-A@B, D@A-C@B, B@C-A@D, D@C-C@D]))
        Z = products(G)
        y = four_calls(J, J)
        close(y, Z/4)
        close(n2(y), 1.)
        # The matrix-unit test is independent of the vectorization convention.
        def channel(x):
            return sum(v@x@adj(v) for v in G)/2
        actual = np.stack([channel(channel(np.outer(x, z))) for x in np.eye(4)
                           for z in np.eye(4)]).reshape(4, 4, 4, 4)
        choi = actual.transpose(2, 0, 3, 1).reshape(16, 16)
        close(choi, Z.T@Z.conj()/4)
        close(n2(choi-np.eye(16)/4), 16*n2(y@adj(y)-np.eye(16)/16))
    print("80 repeated conserving gates passed block, marginal, four-call and channel identities.")


def pair_gate_control():
    # A genuine positive control with alternating reverse gates. The first
    # maps (i,p,q) to (q,i,p), the second is the identity.
    J = np.eye(8).reshape(2, 2, 2, 8).transpose(2, 0, 1, 3).reshape(8, 8)
    conserving(J)
    G0 = operators(J, np.eye(8))
    close(four_calls(J, np.eye(8)), products(G0)/4)
    close(products(G0)@adj(products(G0)), np.eye(16))
    # Permit a joint rotation of the two emitted neutral wire states. This
    # remains a pair operation. It need not be a sequential one-wire circuit.
    for k in range(32):
        W = rotate_middle()
        Q = np.eye(4) if k == 0 else rotate_middle()
        G = np.einsum("ij,jab->iab", Q, W@G0@adj(W))
        Z = products(G)
        close(adj(Z)@Z, np.eye(16))
        close(Z@adj(Z), np.eye(16))
        close([n2(x) for x in G], np.full(4, 2.))
        u, v = G[0]@g, G[3]@e
        close([n2(u), n2(v), np.vdot(u, v)], [1, 1, 0])
        close(G[0]@v, 0.)
        close(G[3]@u, 0.)
        close([n2(G[0]@u), n2(G[3]@v)], [1., 1.])
        x = np.array([np.vdot(g, z@g) for z in G[1:3]])
        y = np.array([np.vdot(e, z@e) for z in G[1:3]])
        close([n2(x), n2(y), np.vdot(x, y)], [1, 1, 0])
        close([n2(z@u) for z in G[1:3]], abs(x)**2)
    print("Alternating control and 32 pair-level cases passed all orthogonal-product deductions.")


def last_step_checks():
    # These are witnesses for the last implications only. They meet the listed
    # row, column, and annihilation hypotheses, not the full corner identities.
    for d in [0., .4, .8j, .4+.5j]:
        s = np.sqrt(1-abs(d)**2)
        A = np.diag([1., d.conjugate(), 1., d])
        B = s*(np.outer(b, g)+np.outer(e, a))
        C = -adj(B)
        D = np.diag([d, 1., d.conjugate(), 1.])
        J = np.block([[A, B], [C, D]])
        conserving(J)
        G = operators(J, J)
        close(C@a, 0.)
        close(B@b, 0.)
        close(G[0]@b, 0.)
        close(n2(B@g), s*s)
        close(n2(B@a), s*s)
        close(n2(C@b), s*s)
        close(n2(A@b), abs(d)**2)
        close(n2(C@a)+n2(D@a), abs(d)**2)
        if d == 0:
            close(n2(C@B@g), 1.)
        else:
            close(np.vdot(A@a, A@b), 0.)
            close(np.vdot(A@a, B@g), 0.)
        close(np.vdot(a, G[0]@g), 0.)
    print("Both final branches checked on four conserving matrices satisfying the last hypotheses.")


if __name__ == "__main__":
    equal_gate_checks()
    pair_gate_control()
    last_step_checks()
    print("Synthetic algebra checks only. The exclusion follows from the written argument.")

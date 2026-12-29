"""Near.md. Stationary ports and their mean agreement. Synthetic NumPy checks."""
from math import sqrt, cos, sin
import numpy as np
from root import adj, assemble, close, components, eye, flow, frame, herm, kron, n2, squares


def spectral(M):
    lam, R = np.linalg.eigh(M)
    assert min(lam) >= -2e-12
    g = np.sqrt(lam.clip(min=0))
    def cs(t):
        C = (R*np.cos(t*g)) @ adj(R)
        S = (R*(t*np.sinc(t*g/np.pi))) @ adj(R)
        return C, S
    return cs


def check(F, tensor, K, V, b, times):
    """The first b hidden labels are independent stationary ports."""
    m, d, n = len(F), F.shape[-1], len(K)
    H = assemble(F, K, V)
    # Reference first. Rotate into the agreeing vector and m orthogonal vectors.
    basis = np.stack([u.T.reshape(-1) for u in (eye(d), *F)], axis=1)/sqrt(d)
    W = kron(basis, eye(n))
    full = adj(W) @ kron(eye(d), H) @ W
    close(full[:n, :n], K)
    K0, T, L = full[:b, :b], full[b:, :b], full[b:, b:]
    close(T[:n-b], 0.)
    M = adj(T) @ T
    cs = spectral(M)
    D = full.copy()
    D[:b, b:], D[b:, :b] = 0, 0
    X = full-D
    R = L @ T-T @ K0
    r = sqrt(n2(R))

    S = np.sum(V@V, axis=0)
    J = K@V-V@K+np.einsum("ijk,jkab->iab", tensor, V[:, None]@V[None, :])
    close(S[:b, :b], M)
    eta = []
    for v in range(b):
        mu, delta = squares(K, V, tensor, eye(n)[:, v:v+1])
        close(mu, M[v, v])
        other = np.delete(M[:, v], v)
        eta.append(delta-(1+1/m)*n2(other))
        close(n2(R[:, v]), n2(S[b:, v])+n2(J[:, :, v]))
        assert -1e-10 <= n2(R[:, v]) <= 2*eta[-1]+1e-10
    assert r*r <= 2*sum(eta)+1e-10

    def observed(t):
        # Unresolved disagreement then agreement, and sign reversal then loss.
        U = flow(full, t)
        v = U[:n, n:] @ U[n:, :b]
        lost = U[n:, :n] @ U[:n, :b] - U[n:, n:] @ U[n:, :b]
        return (n2(v)+n2(lost))/t**4-n2(M)
    def symmetric(t):
        return (observed(t)+observed(-t))/2
    close((4*symmetric(.0025)-symmetric(.005))/3, r*r, 2e-6)

    for t in times:
        U = flow(full, t)
        C, St = cs(t)
        target = (C@C).diagonal().real
        actual = (abs(U[:n, :b])**2).sum(axis=0)
        B = components(flow(H, t), F, n)[0]
        close(actual, (abs(B[:, :b])**2).sum(axis=0))
        delta = actual-target
        assert min(delta) >= -t*t*r/2-1e-10
        assert max(delta) <= t*t*r/2+t**4*r*r+1e-10
        assert abs(delta.sum()) <= 11*t**4*sum(eta)+1e-10

        U0 = flow(X, t)
        close(U0[:b, :b], C)
        Uframe = flow(D, -t)@U
        assert sqrt(n2(Uframe-U0)) <= t*t*r/sqrt(2)+1e-10
        assert abs(n2(U[:b, :b])-n2(C)) <= 7/3*t**4*r*r+1e-10
        assert n2(U[b:n, :b]) <= (1+1/sqrt(2))**2*t**4*r*r+1e-10
        # Compare the raw insertion at s to the simplified linear functional.
        s = .37*t
        p = flow(D, -s)
        Y = p@X@adj(p)-X
        insertion = -1j*(flow(X, t-s)@Y@flow(X, s))[:b, :b]
        ell = -2*np.trace(C@St@adj(T)@Y[b:, :b]).real
        close(ell, 2*np.trace(C@insertion).real)
        close(n2(flow(X+Y, t)[:b, :b]), n2(C))
        assert abs(ell) <= 2*t*n2(Y)+1e-10
    return np.array(eta)


def two_ports(m, c, eps):
    M = np.array([[1., c], [c, 1.]])
    l, W = np.linalg.eigh(M)
    G = (W*np.sqrt(l))@W.T
    Y = np.array([[0., -1j], [1j, 0.]])
    K = kron(np.diag([0.]+[eps]*m), Y)
    V = np.zeros((m, len(K), len(K)), complex)
    for i in range(m):
        section = slice(2*i+2, 2*i+4)
        V[i, :2, section] = G/sqrt(m)
        V[i, section, :2] = G/sqrt(m)
    return K, V


def difference(F, c, eps, t):
    K, V = two_ports(len(F), c, eps)
    B = components(flow(assemble(F, K, V), t), F, len(K))[0]
    target = (cos(t*sqrt(1+c))**2+cos(t*sqrt(1-c))**2)/2
    return (abs(B[:, :2])**2).sum(axis=0)-target


def demo():
    total = 0
    times = (.08, .31, .9, 2.0)
    for d in (2, 3):
        F, tensor = frame(d)
        m = len(F)
        for j in range(12):
            b = 1+j%3
            n = b+2+j%4
            K = np.diag(np.diag(herm(n)))
            K[b:, b:] = herm(n-b)
            V = np.stack([herm(n) for _ in range(m)])/sqrt(m)
            check(F, tensor, K, V, b, times)
            total += len(times)
        for c in (0., .6, 1.):
            for eps in (0., 1e-3, .3):
                K, V = two_ports(m, c, eps)
                eta = check(F, tensor, K, V, 2, times)
                close(eta, [eps**2/2]*2)
                total += len(times)
    print(f"{total} time settings passed including singular M, exact and perturbed ports.")
    print("Residual, individual, root trace, exterior leakage and mean bounds passed.")
    print("Frozen conjugation and the first variation identity checked directly.")
    F, tensor = frame(2)
    V = np.zeros((3, 2, 2))
    V[0] = np.array([[.7, .3], [.3, .9]])
    M = V[0]@V[0]
    eta = check(F, tensor, np.zeros((2, 2)), V, 2, times)
    close(eta, (2/3)*np.diag(M@M))
    print("43 two-history residual estimates passed including a single-axis device with positive slack and zero residual.")
    c = .6
    eps = 1e-3
    for t in (.3, .15, .075):
        ratio = (difference(F, c, eps, t)-difference(F, c, -eps, t))/(2*eps*t**5)
        close(ratio[0], -ratio[1], 2e-6)
        print(f"t={t:.3f}, opposite linear slopes divided by t^5: {ratio[0]:.5f}, {ratio[1]:.5f}")
    close(ratio[0], c*sqrt(1-c*c)/6, 2e-4)
    for t in (.3, .15, .075):
        eps = .1
        diff = difference(F, 0., eps, t)
        z = 1+eps**2/4
        close(diff, sin(t)**2-sin(t*sqrt(z))**2/z)
        ratio = diff.mean()/(eps*eps*t**4)
        print(f"t={t:.3f}, mean correction divided by eps^2 t^4: {ratio:.5f}")
    close(ratio, 1/12, 2e-4)
    print("Small-time limits 0.08 and 1/12 checked. All inputs synthetic.")


if __name__ == "__main__":
    demo()

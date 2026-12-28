"""R352. Floating-point checks of Near.md. Requires Python 3.10+ and NumPy."""
from itertools import combinations
from math import cos, sin, sqrt, tan
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def norm(x):
    return np.linalg.norm(x)

def unit(z):
    return z / abs(z) if z else 1.0 + 0.0j

def incidence(n, edges):
    assert len({tuple(sorted(e)) for e in edges}) == len(edges)
    B = np.zeros((len(edges), n))
    for k, (u, v) in enumerate(edges):
        assert 0 <= u < n and 0 <= v < n and u != v
        B[k, u], B[k, v] = 1, -1
    return B

def local(B, A):
    # Z requires the matrix entries. Residual budgets use only pair
    # magnitudes and real star products, with one reference per vertex.
    m, n = B.shape
    Z = np.zeros_like(B, dtype=complex)
    eta, eps = abs(A).copy(), abs(A).copy()
    np.fill_diagonal(eta, 0)
    np.fill_diagonal(eps, 0)
    for v in range(n):
        star = np.flatnonzero(B[:, v])
        r = star[0]
        for e in star:
            assert abs(A[e, r]) > 0
            Z[e, v] = unit(A[e, r])
        for e, f in combinations(star, 2):
            L = abs(A[e, f])
            assert L > 0
            c = 1.0
            if r != e and r != f:
                a = A[e, f]*A[f, r]*A[r, e]
                c = np.clip(a.real / (L*abs(A[f, r])*abs(A[r, e])), -1, 1)
            eta[e, f] = eta[f, e] = sqrt((L-1)**2 + 2*L*(1-c))
            eps[e, f] = eps[f, e] = abs(L*c-1)
    return Z, norm(eta), norm(eps)

def check(B, A):
    m, n = B.shape
    b = m-n+1
    assert b >= 0 and norm(A-A.conj().T) < 1e-11
    assert norm(np.diag(A)-2) < 1e-11
    lam, modes = np.linalg.eigh(A)
    assert lam[0] >= -1e-11
    rho = max(lam[b-1], 0.0) if b else 0.0
    Z, eta, eps = local(B, A)
    # Moduli of triples near 1 are rounded in the observable-only formula.
    # Use the full complex matrix to cross-check and avoid cancellation here.
    true_eta = norm(A-Z@Z.conj().T)
    assert abs(true_eta**2 - eta**2) <= 1e-11*max(1, eta**2)
    eta = true_eta
    U = B.T@B
    spec, Q = np.linalg.eigh(U)
    gap = spec[1]
    assert gap > 1e-10
    kappa = sqrt(2*max(np.diag(U)))
    inverse = (Q[:, 1:]/spec[1:])@Q[:, 1:].T
    d = np.diag(inverse)
    R = np.max(d[:, None]+d-2*inverse)
    C = sqrt(n)*(1+sqrt(2/gap)*kappa)
    w = sqrt(rho+eta)
    margin = 1/sqrt(n)-sqrt(R)*w
    if margin > 0:
        C = min(C, 1/margin)
    K = sqrt(2*b)*C + sqrt(2/gap)*(1+C)
    # Stable upper bound using just the rank-cutoff eigenvalue.
    s = (K*eta + sqrt((K*eta)**2 + 4*(b*rho+sqrt(b)*eps)))/2
    if not b:
        s = 0
    bound = eta + 2*kappa*C*min(w, s)
    # Independently construct the phase alignment and check each estimate.
    _, V = np.linalg.eigh(Z.conj().T@Z)
    x = V[:, 0]
    sigma = norm(Z@x)
    Z = Z*np.array([unit(z) for z in x])
    row = []
    for e in range(m):
        v = np.flatnonzero(B[e])[0]
        row.append(B[e, v]*Z[e, v].conjugate())
    r = np.array(row)
    Z = r[:, None]*Z
    A = r[:, None]*A*r.conj()
    T = r[:, None]*modes[:, :b]
    P = T@T.conj().T
    P0 = np.eye(m)-B@inverse@B.T
    y = norm(P@Z)
    E = A - Z@Z.conj().T
    drift = norm(A-B@B.T)
    tol = 2e-9
    assert sigma <= min(w, y)+tol
    assert norm(Z-B) <= C*sigma+tol
    assert norm(E.real) <= eps+sqrt(2)*C*sigma*eta+tol
    assert norm(P-P0) <= sqrt(2/gap)*(1+C)*y+tol
    assert y*y <= b*rho + sqrt(b)*eps + K*eta*y+tol
    assert drift <= bound+tol
    return drift, bound, eta+2*kappa*C*w, rho

def ring(n):
    return incidence(n, [(j, (j+1) % n) for j in range(n)])

def twist(B, angle):
    T = B.astype(complex)
    T[-1, 0] *= np.exp(1j*angle)
    return T@T.conj().T

def cycles():
    print("Cycles, fixed total twist 0.6 rad. Exact max-entry and Frobenius distances.")
    print(" n     lambda_n    max-entry   Frobenius   F upper   rank-restored p    max-entry")
    phi = 0.6
    for n in (4, 8, 16, 32, 64, 128):
        B = ring(n)
        A = twist(B, phi)
        theta = phi/n
        _, bound, _, rho = check(B, A)
        opt = 2*sin(theta/2)
        assert abs(opt**2-rho) < 1e-12
        # Uniformly distributed twist attains both optima.
        gauge = np.exp(-1j*np.arange(n)*theta)
        uniform = gauge[:, None]*A*gauge.conj()
        assert abs(np.max(abs(uniform-B@B.T))-opt) < 1e-12
        assert abs(norm(uniform-B@B.T)-sqrt(2*n)*opt) < 1e-12
        a = 1/cos(theta)
        altered = 2*np.eye(n) + a*(A-2*np.eye(n))
        _, _, _, defect = check(B, altered)
        assert defect < 1e-12
        U = gauge[:, None]*altered*gauge.conj()
        assert abs(np.max(abs(U-B@B.T))-tan(theta)) < 1e-12
        print(f"{n:3d} {rho:12.5g} {opt:11.5g} {sqrt(2*n)*opt:11.5g} "
              f"{bound:10.5g} {a-1:15.5g} {tan(theta):14.5g}")

def stars():
    B = incidence(4, [(0, 1), (0, 2), (0, 3)])
    for t in (0.6, 0.06, 0.006, 0.0006):
        A = (B@B.T).astype(complex)
        A[1, 2] *= np.exp(1j*t)
        A[2, 1] = A[1, 2].conjugate()
        _, bound, _, _ = check(B, A)
        assert abs(bound-sqrt(8)*sin(t/2)) < 1e-11
        assert min(np.linalg.eigvalsh(A)) > 0
    print("Three-arm star: four pure contact-phase perturbations checked.")

def mixed():
    # Four-cycle with one leaf. Add phase at one star contact, then
    # rescale all contacts to set the least eigenvalue back to zero.
    B = incidence(5, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4)])
    print("Cycle with leaf. Locally imperfect star, cutoff eigenvalue zero.")
    print("phase      fitted F     F upper    Weyl-only F upper")
    for h in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        A = (B@B.T).astype(complex)
        A[3, 4] *= np.exp(1j*h)
        A[4, 3] = A[3, 4].conjugate()
        a = 2/(2-np.linalg.eigvalsh(A)[0])
        A = 2*np.eye(5) + a*(A-2*np.eye(5))
        drift, bound, naive, rho = check(B, A)
        assert rho < 1e-12
        print(f"{h:5.0e} {drift:13.5g} {bound:12.5g} {naive:17.5g}")

def random_checks():
    rng = np.random.default_rng(352)
    count = 0
    for n in range(3, 11):
        for _ in range(12):
            edges = [(i-1, i) for i in range(1, n)]
            edges += [(i, j) for i, j in combinations(range(n), 2)
                      if j-i > 1 and rng.random() < 0.30]
            B = incidence(n, edges)
            for h in (0, 1e-5, 0.001, 0.1):
                Z = B*np.exp(1j*rng.normal(size=(len(edges), 1)))
                Z += h*(rng.normal(size=Z.shape) + 1j*rng.normal(size=Z.shape))
                Z *= np.sqrt(2/np.sum(abs(Z)**2, axis=1))[:, None]
                check(B, Z@Z.conj().T)
                count += 1
    print(f"Seed 352: {count} additional normalized Grams, including complex row phases.")

if __name__ == "__main__":
    cycles()
    stars()
    mixed()
    random_checks()

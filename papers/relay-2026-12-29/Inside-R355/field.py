"""Finite replays for Field.md. Exact star identities and numerical checks."""
from fractions import Fraction as F
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")


def stars():
    # Rational matrix checks for n a square. All radicals are squared
    # analytically. The low pole is the leaf-contrast projector.
    for root in range(2, 21):
        n = root**2
        m = n-1
        p = F(1, root)
        q = (1-p)/m
        alpha2 = 1/(2*n*q)
        beta2 = m*alpha2
        assert m*q/p + 1 == root
        assert q*(alpha2+beta2) == F(1, 2)
        # The high-mode matrix times twice its frequency is exactly
        # the projector onto hub and leaf-constant vectors.
        for hub_i in (0, 1):
            for hub_j in (0, 1):
                def overlap(hub, b):
                    if hub:
                        return -F(1, m) if b else F(1)
                    return -F(1, m)
                gram = p*(1-p)*sum(w*overlap(hub_i, b)*overlap(hub_j, b)
                                    for b, w in enumerate((alpha2, beta2)))
                target = (F(1) if hub_i else F(1, m)) if hub_i == hub_j else 0
                assert 2*root*gram == target
    print("Exact star pole weights: n=4, 9, ..., 400 (19 square sizes).")


def sin_matrix(A, t):
    d, U = np.linalg.eigh(A)
    return (U*np.sin(t*d)) @ U.T


def star_dynamics():
    for n in range(3, 14):
        m = n-1
        p = 1/sqrt(n)
        q = (1-p)/m
        omega = np.sqrt([p]+[q]*m)
        I = np.eye(n)
        rows = I[1:]-sqrt(q/p)*I[0]
        h = rows.T @ rows
        dif = I[1:]-I[0]
        L = dif.T @ dif
        P = np.ones((n,n))/n
        assert np.linalg.norm(h@omega) < 1e-12
        alpha = 1/sqrt(2*n*q)
        beta = sqrt(m)*alpha
        channels = (alpha*np.ones(n), beta*np.array([-1/m]+[1.]*m))
        W = [(I-np.outer(omega, omega))*coeff*omega for coeff in channels]
        A = L+n*P
        eig, U = np.linalg.eigh(A)
        for t in (0.01, 0.5, 1.4, 3.0):
            actual = sum(2*V.T @ sin_matrix(h, t) @ V for V in W)
            expected = (U*(np.sin(t*np.sqrt(eig))/np.sqrt(eig))) @ U.T
            assert np.linalg.norm(actual-expected) < 1e-11
    print("Star propagation from local bonds: n=3 to 13, four times each.")


def embed(x, i, n):
    d = len(x)
    return np.kron(np.eye(d**i), np.kron(x, np.eye(d**(n-1-i))))


def spins():
    # Three field sites and one material qubit. The local material terms
    # fail to commute, but sum to Hm=diag(0,1).
    n = 3
    X = np.array([[0.,1.],[1.,0.]])
    Z = np.diag([1.,-1.])
    Hm = np.diag([0.,1.])
    E = [Z/2+X/4, -X/4+np.eye(2)/4, Hm-Z/2-np.eye(2)/4]
    assert np.allclose(sum(E), Hm)
    assert np.linalg.norm(E[0]@E[1]-E[1]@E[0]) > 0.1
    e = np.array([v[0,0] for v in E])
    b = [embed(np.array([[0.,1.],[0.,0.]]), i, n) for i in range(n)]
    F0 = np.stack([v.T+v for v in b])
    read = [np.kron(v, np.eye(2)) for v in F0]
    V = sum(np.kron(x, y) for x, y in zip(F0, E))
    L = np.array([[1.,-1.,0.],[-1.,2.,-1.],[0.,-1.,1.]])
    A = L+np.eye(n)
    Hf = sum(A[i,j]*b[i].T@b[j] for i in range(n) for j in range(n))
    H0 = np.kron(Hf, np.eye(2))+np.kron(np.eye(8), Hm)
    gap = np.linalg.eigvalsh(H0)[1]
    assert abs(gap-1) < 1e-12
    normV = np.linalg.norm(V, 2)
    ev, R = np.linalg.eigh(A)
    t = 2.
    pred = 2*(R*((1-np.cos(t*ev))/ev))@R.T@e
    print("Pinned path. Scaled response error at t=2 and averaged residual at T=10000.")
    for g in (0.04, 0.02, 0.01, 0.005):
        val, U = np.linalg.eigh(H0+g*V)
        # Launch in the bare vacuum and material ground state.
        psi = U@(np.exp(-1j*t*val)*U[0])
        actual = -np.array([np.vdot(psi, M@psi).real for M in read])/g
        err = np.max(abs(actual-pred))
        assert err <= 4*g*g*t**3*normV**3/3
        T = 10000.
        z = T*(val[:,None]-val[None,:])
        integral = np.sinc(z/np.pi)*np.outer(U[0],U[0])
        avg = -np.array([np.sum(integral*(U.T@M@U)) for M in read])/g
        residual = np.max(abs(A@avg-2*e))
        eps = 2*g*normV/gap
        C = max(np.linalg.norm(y, 2) for y in E)
        bound = 2*eps/(g*T)+4*(2/g+C)*eps**2+4*C*eps
        assert residual < bound
        print(f"g={g:.3f}  error={err:.6e}  residual={residual:.6e}  bound={bound:.6e}")


def feedback():
    # Two copies in their invariant one-particle sectors. The material
    # is initially coherent and the comparison uses its actual means.
    n = 4
    m = n-1
    p, q = 1/sqrt(n), (1-1/sqrt(n))/m
    I = np.eye(n)
    omega = np.sqrt([p]+[q]*m)
    alpha = 1/sqrt(2*n*q)
    coeff = sqrt(m)*alpha*np.array([-1/m]+[1.]*m)
    rows = I[1:]-sqrt(q/p)*I[0]
    h = rows.T@rows
    field = np.kron(h, I)+np.kron(I, h)
    D = [np.diag(I[i])-omega[i]**2*I for i in range(n)]
    X = [alpha*np.kron(D[i], I)+coeff[i]*np.kron(I, D[i]) for i in range(n)]
    Hm = np.diag([0., 0.3])
    E = [np.array([[0.,0.2],[0.2,0.]]), np.diag([0.1,-0.1]), np.eye(2)*0.1]
    E.append(Hm-sum(E))
    init = np.kron(np.kron(omega, omega), np.array([1.,1.])/sqrt(2))
    Iff = np.eye(n*n)
    H0 = np.kron(field, np.eye(2))+np.kron(Iff, Hm)
    V = sum(np.kron(x, e) for x, e in zip(X, E))
    nv = np.linalg.norm(V, 2)
    diff = I[1:]-I[0]
    center = I-np.ones((n,n))/n
    S = np.linalg.inv(diff.T@diff+np.ones((n,n)))
    print("Star feedback with a material superposition, T=10000.")
    for g in (0.01, 0.005):
        T = 10000.
        val, U = np.linalg.eigh(H0+g*V)
        amp = U.T@init
        z = T*(val[:,None]-val[None,:])
        rho = U@(np.sinc(z/np.pi)*np.outer(amp, amp))@U.T
        r = -np.array([np.trace(rho@np.kron(x, np.eye(2))) for x in X])/g
        e = np.array([np.trace(rho@np.kron(Iff, v)) for v in E])
        err = np.max(abs(r-S@e))
        eps = 2*g*nv/0.7
        # ||R_i|| <= ||X_i|| / gap, with sector gap one.
        bd = max(np.linalg.norm(x, 2) for x in X)*(
            2*eps/(g*T)+eps**2/g+8*nv*(eps+eps**2))
        assert err <= bd
        centered = np.linalg.norm(center@r-np.linalg.pinv(diff.T@diff)@e)
        assert centered <= sqrt(n)*err+1e-10
        print(f"g={g:.3f}  error={err:.6e}  bound={bd:.6e}  centered norm={centered:.6e}")


def oscillator():
    # Local truncation of the pinned three-site path. Keep the top-level
    # contribution lost by multiplying compressed x or p matrices.
    n = 3
    A = np.array([[2.,-1.,0.],[-1.,3.,-1.],[0.,-1.,2.]])
    lam, U = np.linalg.eigh(A)
    h = (U*np.sqrt(lam)) @ U.T
    invh = np.linalg.inv(h)
    print("Pinned path oscillators. Norm errors and residual bounds at t=2 and statically.")
    for d in (2, 4, 6, 8):
        low = np.diag(np.sqrt(np.arange(1, d)), 1)
        x = (low+low.T)/sqrt(2)
        ip = (low-low.T)/sqrt(2)
        top = np.diag([0.]*(d-1)+[d/2])
        X = [embed(x, i, n) for i in range(n)]
        M = sum(embed(-ip@ip+top + A[i,i]*(x@x+top), i, n)/2
                for i in range(n))
        for i in range(n):
            for j in range(i):
                if A[i,j]:
                    M += A[i,j]*X[i]@X[j]
        vals, vecs = np.linalg.eigh(M)
        dE = vals[1:]-vals[0]
        V = vecs[:,1:].T @ np.stack([v@vecs[:,0] for v in X], axis=1)
        norm = lambda x: np.linalg.norm(x, 2)
        rho = norm(2*V.T@V-invh)
        eta = norm(dE[:,None]*V-V@h)
        dynamic = norm(2*(V.T*np.sin(2*dE))@V-invh@sin_matrix(h, 2))
        static = norm(2*(V.T/dE)@V-np.linalg.inv(A))
        bt = rho+4*norm(V)*eta
        bs = (rho+2*norm(V)*eta/dE[0])/sqrt(lam[0])
        assert dynamic <= bt+1e-10 and static <= bs+1e-10
        print(f"d={d}  dynamic={dynamic:.5e} <= {bt:.5e}  static={static:.5e} <= {bs:.5e}")


if __name__ == "__main__":
    stars()
    star_dynamics()
    spins()
    feedback()
    oscillator()

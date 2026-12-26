"""R192 synthetic tests of finite Hermitian pencils. No experimental data."""
import numpy as np

tol = 2e-10
axes = np.eye(3)
settings = np.array([np.zeros(3), *(s*axes[0] for s in (-2,-1,1,2)),
                     -axes[1], axes[1], -axes[2], axes[2]])
X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]], complex)
Z = np.diag([1.,-1.])
pauli = np.array([X,Y,Z])
rng = np.random.default_rng(2192)


def unitary(r):
    return np.linalg.qr(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))[0]


def check(a, b=0):
    assert np.max(np.abs(a-b)) < tol


def adj(a):
    return a.conj().swapaxes(-2,-1)


def dot(p, A):
    return np.einsum('j,jab->ab', p, A)


def clifford_gap(B, A, m, g):
    I = np.eye(len(B))
    gaps = [B@B-m*m*I]
    for j, a in enumerate(A):
        gaps.append(B@a+a@B)
        for l, b in enumerate(A):
            gaps.append(a@b+b@a-2*g[j,l]*I)
    return max(np.linalg.norm(x, 2) for x in gaps)


def recover(U, J, p, e):
    # One right inverse for all three current matrices and the intercept.
    V = np.linalg.pinv(U)
    check(U@V, np.eye(len(U)))
    A = adj(V)@J@V
    W = U*e - sum((a@U)*pi for a,pi in zip(A,p.T))
    B = W@V
    check(B@U, W)
    check(adj(U)@A@U, J)
    check(adj(B), B)
    check(adj(A), A)
    return B, A


def test(B, A, m, k, P, g, *, saturated, clifford, velocity):
    r = len(B)
    assert (r == 2*k) == saturated
    check(B, adj(B))
    check(A, adj(A))
    e0 = np.sqrt(m*m + np.einsum('ij,jk,ik->i',P,g,P))
    frames, speed_errors = [], []
    for point, E in zip(P,e0):
        H = B+dot(point,A)
        values, vectors = np.linalg.eigh(H)
        sel = np.abs(values-E) < tol
        assert np.count_nonzero(sel) == k
        # Independent unitary choices within each observed energy block.
        F = vectors[:,sel]@unitary(k)
        check(adj(F)@F, np.eye(k))
        check(H@F, E*F)
        frames.append(F)
        speed_errors.append(np.max(np.abs(adj(F)@A@F -
                            (g@point/E)[:,None,None]*np.eye(k))))
        if clifford:
            check(values, np.repeat([-E,E],k))
    assert bool(max(speed_errors)<tol) == velocity
    U = np.hstack(frames)
    p = np.repeat(P,k,axis=0)
    e = np.repeat(e0,k)
    D, J = adj(U)@U, adj(U)@A@U
    check(J, adj(J))
    check(D, adj(D))
    # Every ordered beat, including degenerate and same-momentum pairs.
    check(D*(e[None,:]-e[:,None]),
          sum(J[j]*(p[None,:,j]-p[:,None,j]) for j in range(3)))
    assert np.linalg.matrix_rank(U,tol) == np.linalg.matrix_rank(D,tol) == r
    B1,A1 = recover(U,J,p,e)
    check(B1,B)
    check(A1,A)
    # Density beats determine a frame up to one unitary. Reconstruct again
    # from only the observed Gram matrix, currents and phase labels.
    vals, vecs = np.linalg.eigh(D)
    assert np.min(vals) > -tol
    U2 = np.sqrt(vals[-r:,None])*adj(vecs[:,-r:])
    check(adj(U2)@U2,D)
    Q = U2@np.linalg.pinv(U)
    check(Q@adj(Q),np.eye(r))
    check(Q@U,U2)
    B2,A2 = recover(U2,J,p,e)
    check(B2,Q@B@adj(Q))
    check(A2,Q@A@adj(Q))
    gap = clifford_gap(B2,A2,m,g)
    if clifford:
        assert gap < tol
        # Check the intercept blocks in the recovered zero-momentum frame.
        plus = U2[:,:k]@adj(U2[:,:k])
        minus = np.eye(r)-plus
        assert np.linalg.matrix_rank(minus,tol) == k
        check(B2,m*(plus-minus))
        F = plus@A2@minus
        check(A2,F+adj(F))
        for j in range(3):
            for l in range(3):
                check(F[j]@adj(F[l])+F[l]@adj(F[j]),2*g[j,l]*plus)
                check(adj(F[j])@F[l]+adj(F[l])@F[j],2*g[j,l]*minus)
    else:
        assert gap > .1


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("Synthetic affine pencils. Ordered complex continuity, rank, and reconstruction.")
    change = np.array([[1.,.4,-.3],[.2,.9,.5],[.1,.2,1.3]])
    for copies,m in [(1,1.),(2,.75),(3,1.5)]:
        r,k = 4*copies,2*copies
        B = m*np.kron(np.eye(copies),np.kron(Z,np.eye(2)))
        A = np.array([np.kron(np.eye(copies),np.kron(X,s)) for s in pauli])
        for T,R in [(axes,np.eye(r)), (change,unitary(r))]:
            # p=T p' transforms the current by T transpose.
            P = np.linalg.solve(T,settings.T).T
            g = T.T@T
            Br,Ar = R@B@adj(R), R@np.array([dot(t,A) for t in T.T])@adj(R)
            test(Br,Ar,m,k,P,g,saturated=True,clifford=True,velocity=True)
            test(Br,Ar,m,k,P[[0,2,3,6,8]],g,saturated=True,clifford=True,velocity=True)
            # Held out mixed direction, absent from the nine settings.
            q = np.array([.8,-.6,.3])
            H = Br+dot(q,Ar)
            check(H@H,(m*m+q@g@q)*np.eye(r))
        print(f"Five-setting reconstruction and 9 settings, m={m:g}, k={k}, rank={r}, {(9*k)**2} beats per basis."
              " Spectrum, current blocks and Clifford checks passed in two bases.")

    # Two positive roots of (1-a^2)t^2-2ab t + m^2-b^2 = 0.
    m,a,b = 1.,.6,.9
    radii = (a*b+np.array([-1.,1.])*np.sqrt(b*b-(1-a*a)*m*m))/(1-a*a)
    assert 0 < radii[0] < radii[1]
    P = np.array([s*t*v for t in radii for v in axes for s in (-1,1)])
    test(b*np.eye(2),a*pauli,m,1,P,axes,saturated=True,clifford=False,velocity=False)
    assert abs(b-m) > .09
    print(f"Two-radius control, radii {radii[0]:.6f}, {radii[1]:.6f}."
          " Both momentum signs fit on each axis. Origin, velocities and Clifford fail.")

    B = np.diag([m,-m,-m,-m])
    A = np.zeros((3,4,4))
    A[:,0,1:] = A[:,1:,0] = axes
    test(B,A,m,1,settings,axes,saturated=False,clifford=False,velocity=True)
    p = np.array([.5,-.7,1.3])
    E = np.sqrt(m*m+p@p)
    check(np.linalg.eigvalsh(B+dot(p,A)),np.array([-E,-m,-m,E]))
    print("Extra-channel control, rank=4, k=1. Positive energies and velocities fit."
          " Two surplus negative channels remain. Saturation and Clifford fail.")

    # Axis spectra alone cannot fix anticommutators between distinct axes.
    B = m*np.kron(Z,np.eye(2))
    A = np.repeat(np.kron(X,X)[None,:,:],3,axis=0)
    test(B,A,m,2,settings,axes,saturated=True,clifford=False,velocity=False)
    p = np.array([1.,-1.,0.])
    assert abs(np.linalg.eigvalsh(B+dot(p,A))[-1]-np.sqrt(m*m+p@p)) > .7
    print("Axis-only control, rank=4, k=2. All nine energies and continuity fit."
          " Transverse currents, mixed direction and Clifford fail.")
    # Impostor passes the four positive settings, even with all current components.
    N = np.linalg.cholesky(1.05*axes-.05*np.ones((3,3)))
    C = np.sqrt(.8)*np.array([dot(n,pauli) for n in N])
    B = np.diag([3.,3.,-2.04,-2.04])
    A = np.zeros((3,4,4),complex)
    A[:,:2,2:], A[:,2:,:2], A[:,2:,2:] = adj(C), C, .16*np.eye(2)
    test(B,A,3,2,4*np.vstack([np.zeros(3),axes]),axes,
         saturated=True,clifford=False,velocity=True)
    for _ in range(1000):
        w = rng.normal(size=3)
        w /= np.linalg.norm(w)
        assert np.linalg.norm(dot(w,A),2) <= 1+tol
    rev = np.linalg.eigvalsh(B-4*A[0])
    check(rev[2],rev[3])
    assert rev[2] < 4.8
    print(f"Four-setting control fits positive energies and all within-setting velocities."
          f" Reversed energy {rev[2]:.8f}, required 5.00000000.")
    print("PASS")


if __name__ == "__main__":
    main()

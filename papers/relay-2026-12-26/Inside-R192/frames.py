"""R192. Synthetic finite boosts of positive waves. Run beside components.py."""
import numpy as np
from components import X, Z, pauli, unitary, check, adj, dot, clifford_gap, axes, tol


def positive_basis(B, A, m, points):
    frames, labels = [], []
    for p in points:
        E = np.sqrt(m*m+p@p)
        e, F = np.linalg.eigh(B+dot(p,A))
        keep = np.abs(e-E)<tol
        assert keep.any()
        U = F[:,keep]@unitary(int(keep.sum()))
        frames.append(U)
        labels.extend([[E,*p]]*U.shape[1])
    U = np.hstack(frames)
    assert U.shape == B.shape and np.linalg.matrix_rank(U,tol) == len(B)
    return U,np.array(labels)


def boost_labels(labels,a,t):
    boosted = labels.copy()
    c,s = np.cosh(t),np.sinh(t)
    boosted[:,[0,a+1]] = labels[:,[0,a+1]]@np.array([[c,s],[s,c]])
    assert np.min(boosted[:,0]) > 0
    check(boosted[:,0]**2-(boosted[:,1:]**2).sum(axis=1),
          labels[:,0]**2-(labels[:,1:]**2).sum(axis=1))
    return boosted


def intercept_from_waves(A,U,labels):
    # Columns give B u = (E I - sum p_j A_j) u. No negative modes enter.
    W = U*labels[:,0]-sum((v@U)*p for v,p in zip(A,labels[:,1:].T))
    B = W@np.linalg.inv(U)
    check(B,adj(B))
    return B


def spectral_test(A,t):
    # Any S with S^* S=G must have S=V sqrt(G) for some unitary V.
    # Therefore G^(-1/2) F G^(-1/2) must have the same spectrum as A.
    c,s = np.cosh(t),np.sinh(t)
    G,F = c*np.eye(len(A))+s*A,s*np.eye(len(A))+c*A
    vals,Q = np.linalg.eigh(G)
    assert vals.min()>0
    D = (Q/np.sqrt(vals))@adj(Q)
    before = np.linalg.eigvalsh(A)
    after = np.linalg.eigvalsh(D@F@D)
    check(after,(s+c*before)/(c+s*before))
    return before,after


def check_boost(A,U,labels,a,t,S):
    r = len(U)
    I = np.eye(r)
    c,s = np.cosh(t),np.sinh(t)
    up = S@U
    new = boost_labels(labels,a,t)
    assert np.linalg.matrix_rank(up,tol)==r
    # Test every complex bilinear current between spanning positive waves.
    old = [adj(U)@v@U for v in (I,*A)]
    now = [adj(up)@v@up for v in (I,*A)]
    check(now[0],c*old[0]+s*old[1+a])
    check(now[1+a],s*old[0]+c*old[1+a])
    for b in range(3):
        if b!=a:
            check(now[1+b],old[1+b])
    check(adj(S)@S,c*I+s*A[a])
    check(adj(S)@A[a]@S,s*I+c*A[a])
    B = intercept_from_waves(A,U,labels)
    Bnew = intercept_from_waves(A,up,new)
    check(Bnew,B)  # The boosted columns solve the same pencil.
    check(adj(S)@Bnew@S,B)
    vals,mapped = spectral_test(A[a],t)
    check(vals,mapped)
    check(vals**2,1)
    # Degenerate sectors permit different unitary factors within each block.
    for sign in (-1,1):
        P = (I+sign*A[a])/2
        check(P@S,S@P)
        V = np.exp(-sign*t/2)*P@S@P
        check(adj(V)@V,P)
        check(V@adj(V),P)
        for Y in (B,*(A[b] for b in range(3) if b!=a)):
            check(adj(S)@Y@S,Y)
            check(P@Y@P,0)
            check(A[a]@Y+Y@A[a],0)
    return B


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("Synthetic finite boosts. Only positive input modes enter the spanning tables.")
    rapidities = (-.7,.35,1.1)
    for copies,m in ((1,1.),(2,.75),(3,1.5)):
        r = 4*copies
        R = unitary(r)
        B = R@(m*np.kron(np.eye(copies),np.kron(Z,np.eye(2))))@adj(R)
        A = R@np.array([np.kron(np.eye(copies),np.kron(X,v)) for v in pauli])@adj(R)
        U,labels = positive_basis(B,A,m,[np.zeros(3),np.array([.35,-.6,.8])])
        for a,t in enumerate(rapidities):
            # The internal multiplicity rotation commutes with every block.
            V = R@np.kron(unitary(copies),np.eye(4))@adj(R)
            canonical = np.cosh(t/2)*np.eye(r)+np.sinh(t/2)*A[a]
            for S in (canonical,V@canonical):
                recovered = check_boost(A,U,labels,a,t,S)
                check(recovered,B)
                check((recovered@recovered-m*m*np.eye(r))@U)
                assert clifford_gap(recovered,A,m,axes)<tol
        print(f"m={m:g}, rank={r}, 2 momenta, {r*r} ordered beats per boost."
              " Three axes, canonical and unitary-mixed boosts passed.")

    m = 1.
    B = np.diag([m,-m,-m,-m])
    A = np.zeros((3,4,4))
    A[:,0,1:] = A[:,1:,0] = axes
    U,labels = positive_basis(B,A,m,[np.zeros(3),*axes])
    check(intercept_from_waves(A,U,labels),B)
    for a,t in enumerate(rapidities):
        # Each individual boosted frequency still exists as a positive mode.
        for row in boost_labels(labels,a,t):
            check(np.linalg.eigvalsh(B+dot(row[1:],A))[-1],row[0])
        before,after = spectral_test(A[a],t)
        check(before,np.array([-1.,0.,0.,1.]))
        check(after,np.array([-1.,np.tanh(t),np.tanh(t),1.]))
        assert np.max(np.abs(after-before))>.3
    print("Surplus channels, rank=4. Boosted positive energies fit on all axes.")
    print("Two zero current eigenvalues move to tanh(t). No invertible S fits both currents.")
    print("PASS")


if __name__ == "__main__":
    main()

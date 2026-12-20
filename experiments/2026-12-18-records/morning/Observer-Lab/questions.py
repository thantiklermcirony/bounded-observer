"""Find revealing questions using symmetrized endpoint tables. Requires NumPy."""
import numpy as np


def questions(p, pair1, pair2):
    """Each pair table sums to one and splits opposite orientations equally.
    All column and row marginals are p. Returns questions and r1^2 - r2.
    Exact first-order identities should not be imposed on noisy data.
    """
    s = np.sqrt(p)
    for table in (pair1,pair2):
        assert np.allclose(table,table.T) and np.allclose(table.sum(axis=0),p)
    S, B2 = (table/np.outer(s,s) for table in (pair1,pair2))
    # Eigenbasis perpendicular to the constant function, including degeneracies
    U = np.linalg.qr(s[:,None],mode="complete")[0][:,1:]
    eig, V = np.linalg.eigh(U.T@S@U)
    Q = U@V
    return Q/s[:,None], eig**2-np.diag(Q.T@B2@Q)


def experiment(K, p):
    flux1 = p[:,None]*K
    flux2 = flux1@K
    f,gaps = questions(p,(flux1+flux1.T)/2,(flux2+flux2.T)/2)
    assert np.allclose(p@f, 0)
    assert np.allclose(f.T@(p[:,None]*f), np.eye(len(p)-1))
    gap_check = np.diag(f.T@flux1@f)**2 - np.diag(f.T@flux2@f)
    M = flux1/np.sqrt(np.outer(p,p))
    A = (M-M.T)/2
    assert np.allclose(gaps,gap_check)
    assert np.allclose(gaps,((A@(np.sqrt(p)[:,None]*f))**2).sum(axis=0))
    assert np.isclose(gaps.sum(),np.sum(A*A))
    assert gaps.min() > -1e-10
    return gaps


def main():
    ring = np.array([[.1,.8,.1],[.1,.1,.8],[.8,.1,.1]])
    print("Two orthogonal questions on the ring, gaps:",experiment(ring,np.ones(3)/3))
    rng = np.random.default_rng(1812)
    counts = [0,0]
    for n in range(3,11):
        for reversible in (True,False):
            for _ in range(20):
                R = rng.random((n,n))+.02
                if reversible:
                    R += R.T.copy()
                K = R/R.sum(axis=1,keepdims=True)
                p = np.linalg.solve(np.eye(n)-K.T+np.ones_like(K),np.ones(n))
                assert np.allclose(p@K,p) and np.isclose(p.sum(),1)
                score = experiment(K,p).sum()
                assert (score < 1e-10) == reversible
                counts[int(not reversible)] += 1
    print("Symmetrized-pair checks passed, balanced and unbalanced:",*counts)


if __name__ == "__main__":
    main()

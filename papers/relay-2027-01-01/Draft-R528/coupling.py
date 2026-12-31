"""Finite-dimensional stress checks for the contraction completion."""
import numpy as np
from numpy.linalg import eigh, norm, svd, pinv
def adj(X):
    return X.conj().T
def basis(X):
    U,s,_ = svd(X,full_matrices=True)
    k = np.count_nonzero(s>1.e-9)
    return U[:,:k], U[:,k:]
def contraction(V,W):
    A = V @ adj(V)
    B = W @ adj(W)
    val, U = eigh(A-B)
    P = U[:,val>1.e-11]
    Q = U[:,val<=1.e-11]
    F,Fp = basis(adj(V)@P)
    G,Gp = basis(adj(W)@Q)
    row = pinv(adj(P)@V@F)@(adj(P)@W)
    col = adj(pinv(adj(Q)@W@G)@(adj(Q)@V))
    C, D, E = row@G, row@Gp, adj(Fp)@col
    assert norm(C-adj(F)@col) < 1.e-8
    def root_inverse(X):
        y,R = eigh(X)
        return (R * [1./np.sqrt(v) if v>1.e-10 else 0. for v in y])@adj(R)
    L = root_inverse(np.eye(C.shape[0])-C@adj(C))@D
    R = E@root_inverse(np.eye(C.shape[1])-adj(C)@C)
    K = F@row + Fp@E@adj(G) - Fp@R@adj(C)@L@adj(Gp)
    assert norm(K,2)<1+1.e-8
    e = (norm(V)**2+norm(W)**2-np.abs(val).sum())/2
    assert abs(np.trace(adj(W)@V@K)-e)<1.e-8
    assert max(norm(V@K)**2,norm(W@adj(K))**2)<e+1.e-8
    return K
if __name__ == '__main__':
    rng = np.random.default_rng(528)
    def random_array(*shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    n = 0
    for d in (2,3,5,10):
        for r in (1,d-1,d,d+3):
            for s in (1,d-1,d,d+3):
                for mu in (.1,.5,.9):
                    for _ in range(5):
                        v = random_array(d,r)
                        w = random_array(d,s)
                        contraction(v*np.sqrt(1-mu)/norm(v),w*np.sqrt(mu)/norm(w))
                        n += 1
    print(f'Passed {n} complex rectangular contraction checks.')

"""Two-level audit of the cost and locality identity. No experimental inputs."""
import numpy as np
from itertools import product

kron = np.kron
norm = lambda a: np.linalg.norm(a, 2)
I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
W = kron(X,I)
H = W+kron(I,X)
rng = np.random.default_rng(362363)


def hermitian():
    a = rng.standard_normal((2,2))+1j*rng.standard_normal((2,2))
    return (a+a.conj().T)/2


def close(a,b):
    assert np.allclose(a,b,atol=3e-12,rtol=0)


def check(theta):
    U = np.diag([np.exp(1j*theta),1,1,1])
    move = lambda a: U.conj().T @ a @ U
    Xt = np.cos(theta)*X+np.sin(theta)*Y
    A = (Xt-X)/2
    B = (Xt+X)/2
    s = abs(np.sin(theta/2))
    close(move(W),kron(B,I)+kron(A,Z))
    close(norm(move(W)-kron(B,I)),s)
    K = move(H)-kron(B,I)-kron(I,B)
    close(K,kron(A,Z)+kron(Z,A))
    close(np.linalg.eigvalsh(K),[-2*s,0,0,2*s])
    T = A/s if s>1.e-10 else X
    g,h = kron(T,Z),kron(Z,T)
    close(g@h,h@g)
    for _ in range(4):
        M,N = hermitian(),hermitian()
        residual = move(H)-kron(M,I)-kron(I,N)
        twirl = sum(v@residual@v.conj().T for v in (np.eye(4),g,h,g@h))/4
        close(twirl,K+np.trace(residual)*np.eye(4)/4)
        assert norm(residual)+3e-12>=norm(twirl)>=2*s-3e-12
        assert norm(move(W)-kron(M,I))>=s-3e-12
    for a,b in product([I,Z],repeat=2):
        close(move(kron(a,b)),kron(a,b))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Require assertions")
    for t in np.linspace(-np.pi,np.pi,513):
        check(t)
    print("513 angles. 2052 random local subtractions and all four diagonal sign products per angle.")
    print("Price = twice the flip calibration error. Price at angles 0 and pi is 0 and 2.")
    print("Numerical checks of identities. The continuum proof is in Seal.md.")

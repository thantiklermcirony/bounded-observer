"""R340. Finite spin and four-qubit relay checks. Python 3.11, NumPy."""
import sys
from math import cos, sin, sqrt
import numpy as np

tol = 1.e-10
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
A = (X, Y, Z)
kron = np.kron

def dim_commutant(gens):
    # Column vectorization, complex-linear commutant.
    n = len(gens[0])
    D = np.eye(n)
    L = np.vstack([kron(D, H)-kron(H.T, D) for H in gens])
    return n*n-np.linalg.matrix_rank(L, tol=tol)

def doubled_spin(s):
    m = np.arange(s, -s-1, -1)
    up = np.diag(np.sqrt((s-m[1:])*(s+m[1:]+1)), 1)
    return up+up.T, (up-up.T)/1j, np.diag(2*m)

def variance(H):
    n = len(H)
    assert np.linalg.norm(H-H.conj().T) < tol and abs(np.trace(H)) < tol
    return np.trace(H@H).real/n

def comm_norm(S, H):
    return np.linalg.norm(S@H-H@S, 2)

def spins():
    print("Normalized variance per axis for 2J, in units of Pauli variance")
    for twice_s in range(1, 7):
        s = twice_s/2
        G = doubled_spin(s)
        ratio = 4*s*(s+1)/3
        assert all(abs(variance(H)-ratio) < tol for H in G)
        assert np.linalg.norm(sum(H@H for H in G)-3*ratio*np.eye(twice_s+1)) < tol
        print(f"s={s:.1f}  measured={variance(G[0]):.8f}  4s(s+1)/3={ratio:.8f}")

    U = cos(.37)*I-1j*sin(.37)*(X+2*Y+3*Z)/sqrt(14)
    assert np.linalg.norm(U.conj().T@U-I) < tol
    cases = [
        ("same axes", A, 2),
        ("proper rotation", tuple(U@H@U.conj().T for H in A), 2),
        ("opposite orientation", (X,Y,-Z), 1),
        ("twice the scale", (2*X,2*Y,2*Z), 1),
        ("spin one, 2J", doubled_spin(1), 2),
    ]
    print("\nComplex dimensions of common commutants of the three labelled sums")
    for label, B, expected in cases:
        left = [kron(a, np.eye(len(B[0]))) for a in A]
        total = [L+kron(I,b) for L,b in zip(left,B)]
        dim = dim_commutant(total)
        assert dim == expected
        if dim == 2:
            V = sum(kron(a,b) for a,b in zip(A,B))
            assert all(comm_norm(V,H) < tol for H in total)
            assert all(comm_norm(V,L) > 1 for L in left)
        print(f"{label:22s} {dim}")

def relay():
    # A, B1, B2, C in this order. Check the full four-qubit operators.
    B = [kron(a,I)+2*kron(I,a) for a in A]
    assert dim_commutant(B) == 1
    words = [np.eye(4)]
    for _ in range(4):
        words += [P@H for P in words for H in B]
    rank = np.linalg.matrix_rank(np.array(words).reshape(-1,16), tol=tol)
    assert rank == 16
    S = np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
    AB, BC = kron(S,np.eye(4)), kron(np.eye(4),S)
    assert np.linalg.norm(AB@BC-BC@AB) == 0
    print("\nRelay A, B1, B2, C")
    print(f"Middle carrier commutant dimension 1. Associative word span dimension {rank}.")
    print("axis   ||[AB,A+B]||  ||[AB,A]||   ||[BC,B+C]||  ||[BC,C]||    variances A B C")
    for name, a, b in zip("XYZ", A, B):
        L, M, R = kron(a,np.eye(8)), kron(I,kron(b,I)), kron(np.eye(8),2*a)
        errors = [comm_norm(AB,L+M), comm_norm(AB,L), comm_norm(BC,M+R), comm_norm(BC,R)]
        var = [variance(H) for H in (L,M,R)]
        assert np.allclose(errors,[0,2,0,4],rtol=0,atol=tol)
        assert np.allclose(var,[1,5,4],rtol=0,atol=tol)
        assert np.linalg.norm(L@L-np.eye(16)) == np.linalg.norm(R@R-4*np.eye(16)) == 0
        assert np.linalg.norm(M@M-5*np.eye(16)) > 1
        print(f"{name:3s}    {errors[0]:8.1f}      {errors[1]:8.1f}    {errors[2]:8.1f}      {errors[3]:8.1f}           {var[0]:.0f} {var[1]:.0f} {var[2]:.0f}")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}, rank tolerance {tol:g}")
    spins()
    relay()

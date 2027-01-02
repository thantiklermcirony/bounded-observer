"""Independent finite examples for Span.md. Requires Python 3 and NumPy."""
import itertools as it
import numpy as np

X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
I = np.eye(2)
S = [X, Y, Z]
tol = 1.e-9


def verify(label, K, G, expect):
    """G is a pure m x 2 pilot table. K acts on its rows."""
    d, m, _ = np.shape(K)
    inner = np.vdot
    norm = np.linalg.norm
    assert abs(inner(G,G)-1) < tol
    residual = 0.
    for i,A in enumerate(K):
        assert norm(A-A.conj().T)<tol and abs(inner(G,A@G))<tol
        for j,B in enumerate(K):
            E = A@B+B@A-2*(i==j)*np.eye(m)
            assert norm(E@G)<tol
            residual = max(residual,norm(E))

    cols = np.array([G]+[A@G for A in K]).reshape(d+1,-1).T
    rank = np.linalg.matrix_rank(cols,tol)
    for _ in range(2*m):
        V,s,_ = np.linalg.svd(cols,full_matrices=False)
        r = int(np.sum(s>tol))
        cols = V[:,:r]
        if r==2*m:
            break
        more = np.column_stack([np.kron(A,I)@cols for A in K])
        if np.linalg.matrix_rank(np.column_stack((cols,more)),tol)==r:
            break
        cols = np.column_stack((cols,more))
    assert r==2*m
    # Real Bloch coordinates of transposed signed contrast.
    V = np.array([[inner(B,G.conj().T@A@G).real for A in K] for B in S])
    sing = np.linalg.eigvalsh(V.T@V)
    least = np.sqrt(max(0.,sing.min())) if sing.min()>tol else 0.
    pil = mixed = 0.
    if d>=3:
        T = K[0]@K[1]@K[2]
        pil, mixed = inner(G,T@G).imag,np.trace(T).imag/m
    measured = [d,2*m,2*m-rank,least,pil,mixed,int(residual<tol)]
    if expect is not None:
        assert np.allclose(measured,expect,atol=tol,rtol=tol), (label,measured)
    print(f"{label:22s} {d:2d} {2*m:3d} {2*m-rank:3d} {least:6.3f}"
          f" {pil:7.3f} {mixed:7.3f} {int(residual<tol):2d}")
    return measured


def large_deficit_three(m):
    """Even m, d=2m-4. Quaternionic off-diagonal family."""
    J = np.kron(np.eye((m-2)//2),1j*Y)
    K = []
    for z in [1.,1j]:
        for v in z*np.eye(m-2):
            C = np.column_stack([v,J@v.conj()])
            K.append(np.block([[np.zeros((2,2)), C.conj().T],
                               [C, np.zeros((m-2,m-2))]]))
    return K,np.eye(m,2)/np.sqrt(2)


def gapless():
    V = S+[I]
    K=[]
    for i in range(4):
        A = np.zeros((10,10),complex)
        A[:2,2+2*i:4+2*i] = I
        A[2+2*i:4+2*i,:2] = I
        for j,k,l in it.permutations([x for x in range(4) if x!=i]):
            p = [i,j,k,l]
            sign = (-1)**sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))
            A[2+2*j:4+2*j,2+2*k:4+2*k] = 1j*sign*V[l]
        K.append(A)
    return K,np.eye(10,2)/np.sqrt(2)


def sphere(K,N=20):
    # Flux of the positive spectral projector by determinant overlap.
    # Finite-grid numerical consistency check only.
    def state(v):
        H = sum(x*M for x,M in zip(v,K))
        w,U = np.linalg.eigh(H)
        assert np.min(abs(w))>1e-6
        return U[:,w>0]
    states=[]
    for t in np.linspace(0,np.pi,N+1):
        states.append([state([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)])
              for p in np.arange(2*N)*np.pi/N])
    angle=0.
    for i in range(N):
        for j in range(2*N):
            nodes=[states[i][j-1], states[i+1][j-1], states[i+1][j], states[i][j]]
            L = [np.linalg.det(a.conj().T@b) for a,b in zip(nodes,nodes[1:]+nodes[:1])]
            assert min(abs(x) for x in L)>1.e-5
            angle+=np.angle(np.prod(L))
    return angle/(2*np.pi)


def main():
    print("Every row verifies the pilot equations and full complex cyclic rank.")
    print("Columns d, dimension, tangent codimension, minimum branch visibility,")
    print("pilot triple, normalized trace triple, global Clifford condition.")
    p = .8
    V = np.array([[1,1],[1j,-1j]])/np.sqrt(2)
    verify("two axes", [X,Z], V@np.diag(np.sqrt([p,1-p])), [2,4,1,.8,0,0,1])
    verify("Pauli", S, I/np.sqrt(2), [3,4,0,1,1,1,1])
    K = [np.kron(Z,A) for A in S]+[np.kron(A,I) for A in [X,Y]]
    for d in [4,5]:
        verify(f"Clifford {d}",K[:d],np.eye(4,2)/np.sqrt(2),[d,8,3,0,1,0,1])
    G = np.vstack([np.sqrt(p)*I,np.sqrt(1-p)*I])/np.sqrt(2)
    verify("unequal chirality",K[:3],G,[3,8,4,.6,.6,0,1])
    for m in [4,6,8]:
        verify(f"off-diagonal m={m}",*large_deficit_three(m),
               [2*m-4,2*m,3,0,0,0,int(m==4)])
    A,g = gapless()
    verify("gapless extension",A,g,[4,20,15,0,-1,-1.4,0])
    B = sum(M@M for M in A)
    J = np.zeros((5,5),complex)
    J[1:3,1:3] = Y
    J = np.kron(J,I)+np.kron(np.eye(5),Z/2)
    E = np.eye(10)
    Q = np.diag([1.,1.]+[0.]*8)
    assert np.array_equal((B-5*E)@(B-13*E),9*Q)
    V = A[2]
    assert np.array_equal((V@V-E)@(V@V-4*E),np.zeros_like(V))
    assert np.trace((7*V-V@V@V)@J)==-18
    kernel = np.kron([0,0,1,1j,0],[1,1])
    assert np.all((A[0]+A[3])@kernel==0)
    print("\nFlux on first three axes, before tensoring the conserved bit")
    print("Model                    grid 12    grid 24")
    for name,fam,expected in [("Pauli",S,1),("opposite chirality",K[:3],0),
                              ("gapless extension",A[:3],-3)]:
        values = [sphere(fam,n) for n in [12,24]]
        assert np.allclose(values,expected,atol=tol,rtol=tol)
        print(f"{name:22s} {values[0]:8.3f}   {values[1]:8.3f}")


if __name__=="__main__":
    main()

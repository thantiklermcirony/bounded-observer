"""Hand.md. Numerical examples for Python 3 + NumPy, no input files."""
import itertools
import numpy as np

X = np.array([[0,1], [1,0]], complex)
Y = np.array([[0,-1j], [1j,0]])
Z = np.diag([1.,-1.])
pauli = [X,Y,Z]
I = np.eye(2)
inner, norm, kron = np.vdot, np.linalg.norm, np.kron
unit = lambda v: v/norm(v)
project = lambda v: np.outer(v,v.conj())
p = unit(np.array([2+3j,1-1j]))
p_perp = np.array([-p[1].conj(),p[0].conj()])
phase = np.exp(.67j)
m,a,b = .4,.24,.32
u = np.array([.41,-.38,.77])
tol = 1e-11


def evo(H,t):
    w,V = np.linalg.eigh(H)
    return (V*np.exp(-1j*t*w))@V.conj().T


def nullity(K,sign):
    """Complex nullity of the simultaneous linear equations LQ=sign QL."""
    n = len(K[0])
    T = np.vstack([kron(np.eye(n),L)-sign*kron(L.T,np.eye(n)) for L in K])
    return n*n-np.linalg.matrix_rank(T,tol)


def direction(L,v):
    return sum(x*y for x,y in zip(L,v))


def run(x,y):
    G = np.diag([x,y])
    L = [kron(G,S) for S in pauli]
    g = np.concatenate([p,phase*(p if x!=y else p_perp)])/np.sqrt(2)
    assert max(abs(inner(g,T@g)) for T in L)<tol
    pulse = [evo(T,np.pi/2) for T in L]

    def signed(word):
        # Rightmost pulse acts first. Norm after a balanced comparison.
        U = np.linalg.multi_dot([pulse[j] for j in word])
        prob = norm(g-1j*1j**len(word)*U@g)**2/4
        return 2*prob-1

    A = np.array([signed([1,2]),signed([2,0]),signed([0,1])])
    B = signed([0,1,2])
    if abs(B)<tol:
        B = 0.
    assert abs(B-(x+y)/2)<tol and abs(A@A+B*B-1)<tol
    assert abs(np.trace(L[0]@L[1]@L[2]).imag/4-B)<tol
    n = unit(A) if norm(A)>.5 else np.array([0.,0.,1.])
    v = unit(np.cross(n,[1.,0.,0.]))
    k = direction(L,v)@direction(L,n)@g
    null = nullity(L,-1)
    assert null==(2 if x!=y else 0)
    print(f"{x:+d} {y:+d}    {norm(A):.3f}   {B:+.3f}      {null:d}")
    if x==y:
        cases = [("reflection",m*(2*project(g)-np.eye(4)),False)]
    else:
        r = np.array([1,phase])/np.sqrt(2)
        T = np.column_stack([r,G@r])
        M = kron(T@(a*Z+b*Y)@T.conj().T,I)
        assert norm(project(k)-project(kron(r,p_perp)))<tol
        cases = [("symmetric",M,True),("shifted",M+.37*project(k),False)]
        assert nullity(L+[M],1)==1
        assert nullity([kron(I,B) for B in L+[M]],1)==4
        for w in [u,np.zeros(3)]:
            energy = np.sqrt(w@w+m*m)
            for t in [.6,1.71,np.pi/(2*m)]:
                f = evo(direction(L,w)+M,t)@kron([1.,0.],p)
                assert abs(norm(f[2:])**2-(m*np.sin(energy*t)/energy)**2)<tol
        for t in [.2,1.,3.]:
            P = direction(L,u)
            assert norm((evo(P+M,t)-evo(P+cases[1][1],t))@g)<tol

    for label,N,valid in cases:
        delta = (inner(k,N@k)-inner(g,N@g)).real
        assert abs(delta-np.trace(N))<tol
        avg = np.mean([inner(L[i]@L[j]@g,N@L[i]@L[j]@g)-inner(g,N@g)
                       for i,j in [(1,2),(2,0),(0,1)]])
        assert abs(avg-delta*(2+B*B)/3)<tol
        for w in [np.zeros(3),*np.eye(3),u]:
            H = direction(L,w)+N
            defect = H@H-(w@w+m*m)*np.eye(4)
            assert norm(defect@g)<tol
            assert (norm(defect,ord=2)<tol)==(valid or (x==y and norm(w)==0))
        print(f"          {label:11s}  shift {delta:+.3f}   "
              f"pilot defect <1e-11   sector defect {norm(defect,ord=2):.4f}")


if __name__=="__main__":
    print("Sector defects below use u=(.41,-.38,.77) and the operator norm.")
    print("signs   |pair|  triple   complex dimension of anticommutants")
    for signs in itertools.product([1,-1],repeat=2):
        run(*signs)
    print("Common commutant dimensions for one / two massive copies: 1 / 4.")
    print("Rest m=0.4. Full rest flip at t=pi/(2m). Tested two momenta, three times.")

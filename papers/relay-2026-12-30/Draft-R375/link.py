"""Transport, polynomial fits and changing frames. NumPy, deterministic seed."""
import numpy as np
from numpy.linalg import norm,matrix_rank
rng=np.random.default_rng(375)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
a,b,c,d=[np.kron(m,n) for m,n in ((X,I),(Y,I),(Z,X),(Z,Y))]
V=(np.eye(4)-b@a)/np.sqrt(2.)
assert norm(V.conj().T@a@V-b)<1.e-12


def op(s,t):
    return s.real*a+s.imag*b+t.real*c+t.imag*d


def flatten(m):
    return np.r_[m.real.ravel(),m.imag.ravel()]


def short():
    g=(-1-1j)/2
    u,w=[],[]
    for t in range(4):
        M=np.linalg.matrix_power(V,t)
        err=[]
        for z in (1,1j):
            P=op((1+t*g)*z,(1+t*g)*z)
            Q=op((1+t*g.conjugate())*z,(1+t*g)*z)
            err.append(norm(M.conj().T@P@M-Q))
            u.append(flatten(P))
            w.append(flatten(Q))
        if t<3:
            assert max(err)<1.e-12
        else:
            assert min(err)>1.
    assert matrix_rank(u)==2 and matrix_rank(w)==4
    print("Three counts conceal rank 2 vs 4. Fourth-count discrepancy %.6f"%err[0])
    # Phase -1 and quadratic p interpolating over 0..4
    p=lambda t:(t-1)*(t-3)
    assert all((-1)**t*p(t)==p(t) for t in range(5)) and -p(5)!=p(5)
    print("Quadratic p=(k-1)(k-3) conceals a sign at five values. Sixth discrepancy 16.")


def transfer():
    def unitary():
        z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
        return np.linalg.qr(z)[0]
    def turn(G,U):
        return U.conj().T@G@U
    def fit(raw,edges):
        W=np.eye(4)
        out=[]
        for j,B in enumerate(raw):
            out.append(turn(B,W))
            if j<len(edges):
                M=edges[j]
                assert norm(M.conj().T@M-np.eye(4))<1.e-11
                W=M@W
        return norm(np.diff(out,n=3,axis=0))
    for _ in range(30):
        G=[a+j*b+j*(j-1)*c/2 for j in range(6)]
        Q=[unitary() for _ in G]
        B=[turn(J,U) for J,U in zip(G,Q)]
        for L,closed in [(np.eye(4),True),(V,False)]:
            links=[Q[j+1].conj().T@L@Q[j] for j in range(5)]
            assert (fit(B,links)<1.e-9)==closed
        U=unitary()
        X0,Y0=unitary(),unitary()
        x,y=X0+X0.conj().T,Y0+Y0.conj().T
        z=[turn(x+j*y,np.linalg.matrix_power(U,j)) for j in range(4)]
        eps=max(norm(e) for e in np.diff(z,n=2,axis=0))
        assert norm(turn(x,U)-x)**3<=6*eps*norm(x)**2+1.e-10
        assert norm(turn(y,U)-y)**2<=2*eps*norm(y)+1.e-10
    print("30 arbitrary changes of basis at six counts, with and without a port rotation.")
    print("Both displacement bounds passed in 30 complex examples.")


if __name__=="__main__":
    short()
    transfer()

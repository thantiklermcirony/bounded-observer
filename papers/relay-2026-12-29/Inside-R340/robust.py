"""R340. Exchange under imperfect conservation. Python 3.11, NumPy, SciPy."""
import sys
from math import pi, sqrt
import numpy as np
import scipy
from scipy.linalg import expm

X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
I = np.eye(2)
rng = np.random.default_rng(340)
tol = 2.e-10

def op(A):
    return np.linalg.norm(A, 2)

def adj(A):
    return A.conj().T

def comm(V, A):
    return V@A-A@V

def swap(n):
    return np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)

def random_mat(n):
    return rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))

def lift(A, B):
    return np.kron(A, np.eye(len(B))), np.kron(np.eye(len(A)), B)

def pair(a, b):
    A, B = lift(a, b)
    return A+B

def combine(parts, p):
    return sum(x*A for x, A in zip(p, parts))

def bound(e):
    return 1 if e >= .1 else 2*e/(1-8*e)

def sharpness():
    print("Matched controls on two qubits, B=(1-e)A and swap")
    print("e          local loss/defect   squared discrepancy/e   global bound")
    V = swap(2)
    for e in [1.e-2, 1.e-4, 1.e-6]:
        A, B = lift(X, (1-e)*X)
        eta, eps = op(comm(V,A)), op(comm(V,A+B))
        loss = (op(A)-op(B))*eta/op(A)
        diff = abs(op(A)**2-op(B)**2)
        assert abs(loss-eps) < tol and abs(eps/eta-e) < tol
        assert diff <= bound(e)+tol
        print(f"{e:9.1e}       {loss/eps:.7f}          {diff/e:.7f}      {bound(e):.8f}")

def hidden():
    V = swap(2)
    print("\nStrongly noncommuting basis controls. Hidden direction (-1,-1,1).")
    print("delta     defect     least basis commutator   hidden speed ratio   hidden squared discrepancy")
    for delta in (1.e-2, 1.e-4, 1.e-6):
        A = [X,Y,X+Y+delta*Z]
        B = [X,Y,X+Y+2*delta*Z]
        eps = max(op(comm(V,pair(a,b))) for a,b in zip(A,B))
        least = min(op(comm(T[i],T[j])) for T in (A,B) for i in range(3) for j in range(i))
        a,b = (op(combine(T,[-1,-1,1])) for T in (A,B))
        assert least >= 2-tol and abs(eps-2*delta) < tol and abs(b/a-2) < tol
        print(f"{delta:7.0e}   {eps:8.1e}         {least:.3f}                    {b/a:.2f}                  {b*b-a*a:.1e}")
    # Two ways an absolute statement can fail.
    print("\nWeak partial swaps. First two columns are commutator norms.")
    print("exchange   defect    squared discrepancy")
    for t in (1.e-2, 1.e-4, 1.e-6):
        W = sqrt(1-t*t)*np.eye(4)+1j*t*V
        assert op(adj(W)@W-np.eye(4)) < tol
        for a,b in [(1.,2.), (1/t, 1/t+1)]:
            A,B = lift(a*X,b*X)
            eta, eps = op(comm(W,A)), op(comm(W,A+B))
            assert abs(eta-2*t*a) < tol and abs(eps-2*t) < tol
            print(f"{eta:8.1e}   {eps:8.1e}   {b*b-a*a:.6g}")

def random_checks():
    # The control norm is l1. Tests on basis controls certify both
    # common upper bounds throughout the ball by linearity.
    count, turns, active = 0, 0, 0
    for size in (2,4):
        G = [X,Y,Z] if size == 2 else [np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
        for trial in range(16):
            U = np.linalg.qr(random_mat(size))[0]
            twist = np.kron(np.eye(size),U)
            S = twist@swap(size)@adj(twist)
            d = 10.**rng.uniform(-5,-2.5)
            C = np.eye(len(G))+d*rng.normal(size=(len(G),len(G)))
            A, B = zip(*(lift(a,U@combine(G,r)@adj(U)) for a,r in zip(G,C)))
            noise = random_mat(size*size)
            noise = (noise+adj(noise))/op(noise+adj(noise))
            V = S+d*noise if trial%2 else expm(1j*d*noise)@S
            eta = op(comm(V,A[0]))
            eps = max(op(comm(V,x+y)) for x,y in zip(A,B))
            scale = max(op(x) for x in (*A,*B))
            e = eps/eta
            assert e < .1
            for step in range(20):
                p = rng.normal(size=len(G))
                p /= sum(abs(p))
                P, Q = combine(A,p), combine(B,p)
                if op(Q) > op(P):
                    P,Q,U0 = Q,P,B[0]
                else:
                    U0 = A[0]
                m, n = op(P), op(Q)
                F = op(comm(V,P))
                residual = op(comm(V,P+Q))
                assert residual <= eps+tol and (1-n/m)*F <= residual+tol
                assert F+tol >= eta*(m/scale-6*e)
                assert (1-n/m)*(m/scale-6*e) <= e+tol
                assert m-n <= 7*e*scale+tol
                assert m*m-n*n <= bound(e)*scale**2+tol
                active += int(m/scale > 6*e)
                # A second norm convention, retaining the same energy scales.
                fro = lambda M: np.linalg.norm(M)/size
                eta2 = fro(comm(V,A[0]))
                eps2 = max(fro(comm(V,x+y)) for x,y in zip(A,B))
                F2 = fro(comm(V,P))
                assert (1-n/m)*F2 <= fro(comm(V,P+Q))+tol
                assert F2+tol >= eta2*m/scale-6*eps2
                assert m*m-n*n <= bound(eps2/eta2)*scale**2+tol
                count += 1
                if step == 0:
                    # Check the reflection by evolving the full two-factor sum.
                    w0 = np.zeros(len(G))
                    w0[0] = 1/op(U0)
                    sign = 1 if op(U0/op(U0)+P/m) >= sqrt(2) else -1
                    w = w0+sign*p/m
                    L = U0/op(U0)+sign*P/m
                    assert op(L) >= sqrt(2)-tol
                    tau = pi/(2*op(L))
                    H = combine(A,w)+combine(B,w)
                    W = expm(1j*tau*H)
                    assert op(W@(U0/op(U0))@adj(W)-sign*P/m) < tol
                    assert op(comm(V,W)) <= tau*op(comm(V,H))+tol
                    turns += 1
    print(f"\n{count} random control checks in operator and normalized Frobenius norms, {active} with positive transported bounds.")
    print(f"{turns} full reflection identities checked. Hermitian and unitary contacts in dimensions 4 and 16.")

if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}, SciPy {scipy.__version__}.")
    sharpness()
    hidden()
    random_checks()

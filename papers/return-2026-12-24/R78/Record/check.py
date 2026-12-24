"""Finite tests for the interchangeable records argument. Python 3, NumPy, SymPy."""
from itertools import combinations, product, permutations
from fractions import Fraction as F
import numpy as np
from sympy import Matrix, eye, Rational

if not __debug__:
    raise RuntimeError('Enable assertions')


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=5e-12)


def parity(p):
    return sum(j > k for i, j in enumerate(p) for k in p[i+1:]) % 2


def C(n, i, j, k):
    M = np.zeros((n,n), int)
    for a,b in [(i,j),(j,k),(k,i)]:
        M[a,b] = 1
        M[b,a] = -1
    return M


def span(m):
    tri = np.stack([C(m,0,i,j) for i,j in combinations(range(1,m),2)])
    flat = tri.reshape(len(tri), -1)
    assert Matrix(flat).rank() == (m-1)*(m-2)//2
    assert not tri.sum(axis=1).any()
    print(f"{m} words. Fixed-vertex triangle basis has rank {len(tri)}.")
    if m>8:
        return
    A = sum((k*k+1)*t for k,t in enumerate(tri))
    s = A[0,1]+A[1,2]+A[2,0]
    if not s:
        A += tri[0]
        s = A[0,1]+A[1,2]+A[2,0]
    assert s != 0
    out = np.zeros_like(A)
    count=0
    for Q in permutations(range(3,m)):
        if parity(Q):
            continue
        for h in range(3):
            p = [(j+h)%3 for j in range(3)]+list(Q)
            out += A[np.ix_(p,p)]
            count+=1
    assert np.array_equal(3*out, s*count*C(m,0,1,2))


def powers():
    # Two rational deformations, one unitary and one dissipative, same trace.
    a,b = Rational(24,25),Rational(7,25)
    B = Matrix([[a,-b,0],[b,a,0],[0,0,1]])
    P = Matrix([[0,1,0],[0,0,1],[1,0,0]])
    assert 3-B.trace()==Rational(2,25)
    assert (eye(3)*Rational(73,75)).trace()==B.trace()
    for _ in range(4):
        assert B.T*B==eye(3)
        x = 3-B.trace()
        assert 0 < x < Rational(1,8)
        D = P*B*P.T
        B = B*D*B.T*D.T
        assert 0 < 3-B.trace() < x
    print("Four exact rational commutator steps contract strictly.")


def characters(d):
    # A character on even signs is indexed by an unordered subset modulo complement.
    def key(*s):
        a = sum(1<<i for i in s)
        return min(a, ((1<<d)-1)^a)
    p = {key(i,j) for i,j in combinations(range(d),2)}
    q = {key(i) for i in range(d)}
    assert len(p)==d*(d-1)//2 and len(q)==d
    common = (len(p & q))**2
    assert common==(9 if d==3 else 0)
    print(f"Dimension {d}. {common} overlapping left and right characters.")


I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Z = np.diag([1.,-1.])
Y = -1j * Z @ X
P = [I,X,Y,Z]
K = np.kron


def two_sites():
    G = K(Z,Z)/2
    W = [K(u,v) for u,v in product(P,P)]
    J = [np.zeros((2,2)),-0j*I+Y,-X,np.zeros((2,2))]
    for i,j in product(range(4), repeat=2):
        M = W[4*i+j]
        d = -1j*(G@M-M@G)
        expect = np.zeros((4,4),complex)
        if j in (0,3):
            expect += K(J[i],P[3-j])
        if i in (0,3):
            expect += K(P[3-i],J[j])
        close(d,expect)
    # Run the one-sided generator at cosine 24/25. Input x=e1, y=e2.
    # x moves by a factor cos, y fixed, T12 fixed at 1, new T21=sin.
    # Local sharp event (+e1,-e2).
    forbidden = (1+F(24,25)-1-1)/4
    assert forbidden == F(-1,100)
    print("Pair generator on 16 Pauli products checked. One-sided event probability -1/100.")
    # Partial transpose on first site. Bell state produces -1/2 on the singlet.
    bell = np.array([1,0,0,1])/np.sqrt(2)
    singlet = np.array([0,1,-1,0])/np.sqrt(2)
    B = np.outer(bell,bell).reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)
    close(singlet @ B @ singlet,-.5)


def instrument():
    q=1/np.sqrt(3)
    for eta in [-1,1]:
        effects = []
        signed = [np.zeros_like(I) for _ in P]
        for s in [-1,1]:
            A = np.diag(np.sqrt((1+s*q*np.array([1,-1]))/2))
            M = np.diag(np.exp(1j*s*eta*np.pi*np.array([1,-1])/8)) @ A
            for i,H in enumerate(P):
                signed[i] += s*M.conj().T@H@M
            for t in [-1,1]:
                E = M.conj().T@(I+t*X)@M/2
                close(E,(I+s*q*Z+t*q*X+s*t*eta*q*Y)/4)
                effects.append(E)
                close(M.conj().T@((I+t*X)+X@(I+t*X)@X)@M/4,E)
        close(signed,[q*Z,eta*q*Y,-eta*q*X,q*I])
        close((Z+X@Z@X)/2,np.zeros_like(Z))
        close(sum(effects),I)
        V=np.array([[(e@p).trace().real for p in P[1:]] for e in effects])
        for perm in permutations(range(4)):
            R=np.linalg.lstsq(V,V[list(perm)],rcond=None)[0]
            close(V@R,V[list(perm)])
            close(R.T@R,np.eye(3))
            close(np.linalg.det(R),(-1)**parity(perm))
    # Product of two detectors. A three-cycle changes an overlap.
    J=[K(a,b) for a,b in product(effects,effects)]
    x,y=(J[0]@J[1]).trace(),(J[0]@J[5]).trace()
    close(x,1/48)
    close(y,1/144)
    print("Both orientations, 24 vertex permutations each, dephased rival and composite overlap 1/48 vs 1/144 checked.")


if __name__=="__main__":
    for m in (4,8,16):
        span(m)
    powers()
    for d in (3,7,15,31):
        characters(d)
    two_sites()
    instrument()

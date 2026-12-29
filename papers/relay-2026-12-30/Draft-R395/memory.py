"""Time-integral comparison at one reassigned reader bit. Synthetic checks only."""
from math import sin
import numpy as np
from scipy.linalg import eigh, expm

I = np.eye(2)
X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])


def kron(*ops):
    out = np.ones((1,1))
    for q in ops:
        out = np.kron(out,q)
    return out


def one(n,i,P):
    return kron(*(P if j == i else I for j in range(n)))


def average(op,state):
    return np.einsum("ij,ji->",op,state).real


def check(theta, scale, rng):
    # 3 sources, one active reader and one idle reader included. The third
    # reader is idle throughout and traced out. All times in units of T.
    n, r, g = 3,.65,2.35
    A = -g*sum(one(n,i,Z) for i in range(n))
    a = rng.normal(size=A.shape)+1j*rng.normal(size=A.shape)
    A = A + scale*.5*(a+a.conj().T)
    S = [one(4,i,Z) for i in range(n)]
    R = one(4,3,Z)
    C = (one(4,0,Y)@one(4,3,X)-one(4,0,X)@one(4,3,Y))/2
    O = (one(4,0,X)@one(4,3,X)+one(4,0,Y)@one(4,3,Y))/2
    H = kron(A,I)-g*R+theta*O
    rho = kron(np.eye(8)/8,(I+r*Z)/2)
    assert np.allclose(1j*(H@R-R@H),-2*theta*C)
    e,V = eigh(H)
    dif = e[:,None]-e[None,:]
    initial = V.conj().T@rho@V
    times = [0.,.03,.29,.8,1.]
    integrals = {}
    for v in times:
        # Analytical primitive in the eigenbasis, including zero frequencies.
        integ = v*np.exp(-.5j*v*dif)*np.sinc(v*dif/(2*np.pi))
        tot = V@(initial*integ)@V.conj().T
        U = expm(-1j*v*H)
        state = U@rho@U.conj().T
        assert abs(average(R,state)-r+2*theta*average(C,tot)) < 1.e-9
        J = expm(-1j*v*theta*O)
        s = sin(v*theta)**2
        assert np.allclose(J@R@J.conj().T,(1-s)*R+s*S[0]+sin(2*v*theta)*C)
        for i in [0,1]:
            integrals[i,v] = average(S[i],tot)
    start = kron(rho,(I+r*X)/2)
    err = []
    for lam in [.4,.04,.004]:
        diffs = []
        for i in [0,1]:
            monitor = kron(H,I)-g*kron(np.eye(16),Z)+lam*kron(S[i],Z)
            e,V = eigh(monitor)
            for v in times:
                U = (V*np.exp(-1j*v*e))@V.conj().T
                T = expm(1j*v*g*Z)
                axis = kron(np.eye(16),T@Y@T.conj().T)
                val = average(axis,U@start@U.conj().T)
                remainder = abs(val-2*r*lam*integrals[i,v])
                assert remainder <= 2*(lam*v)**2 + 1.e-10
                diffs.append(remainder/(2*r*lam))
        err.append(max(diffs))
    return err



def derivative_check():
    from math import factorial, pi
    L,r,eps = .4,.65,1.e-4
    print(f"Primitive discrepancy, one strength optimized {2*np.sqrt(2*eps)/r:.9f}")
    print("degree positive settings weight norm bound")
    for m in [1,3,5,7,9,11,13]:
        x = np.sin(np.arange(1,m+1,2)*pi/(2*m))
        weights = []
        for j,s in enumerate(x):
            y = np.delete(x,j)**2
            w = np.prod(-y/(s**2-y))/s
            assert (-1)**j*w > 0
            weights.append(w)
        total = sum(abs(w) for w in weights)
        assert abs(total-m)<1.e-10
        for k in range(1,m+1,2):
            assert abs(np.dot(x**k,weights)-(k==1))<1.e-10
        bound = m/(r*L)*(eps+(2*L)**(m+1)/factorial(m+1))
        print(f"{m} {len(x)} {total:.4f} {bound:.9f}")

if __name__ == "__main__":
    rng = np.random.default_rng(395)
    print("angle scale max error in recovered integral at lambda=.4 .04 .004")
    for t in [.71,1.165561,1.5]:
        for s in [0.,.3,5.,200.]:
            err = check(t,s,rng)
            print(f"{t:.6f} {s:6.1f}", *(f"{v:.4e}" for v in err))
    print("PASS: 360 monitored means on active/idle sites, 60 current integrals, ideal rotations")
    derivative_check()

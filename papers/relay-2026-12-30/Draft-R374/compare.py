"""Full signed instruments and a dense, independent check on the relay."""
import numpy as np
from scipy.linalg import expm, block_diag
from itertools import product
from numpy.linalg import norm
rng = np.random.default_rng(374)
I = np.eye(2)
X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
kron = np.kron
g1,g2,g3,g4 = [kron(a,b) for a,b in ((Z,I),(Y,Z),(Y,X),(X,I))]
gamma = [g1,g2,g3,g4]
for i,j in product(range(4),repeat=2):
    assert norm(gamma[i]@gamma[j]+gamma[j]@gamma[i]-2*(i==j)*np.eye(4)) == 0


def state(d):
    a = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    a = a @ a.conj().T + np.eye(d)
    return a/np.trace(a)


def measure(G,t,s):
    d = len(s)
    m = len(G)//d
    U = expm(-1j*t*G)
    pad = lambda a: np.pad(a, ((0,m-2),)*2)
    # Sum signed probabilities over random inputs and detector signs.
    b = np.zeros_like(s, dtype=complex)
    for x,y in product([-1,1],repeat=2):
        R = U@kron(pad((I+x*X)/2),s)@U.conj().T
        post = kron(pad((I+y*Y)/2),np.eye(d))@R
        b += x*y*.5*np.trace(post.reshape(m,d,m,d),axis1=0,axis2=2)
    return b


def score(G,H,t,u,s,transfer=lambda a:a):
    z = np.trace(measure(H,u,transfer(measure(G,t,s))))
    assert abs(z.imag) < 1e-10
    return z.real


def gap(G,d):
    return G[:d,:d]-G[d:2*d,d:2*d]


def inner(A,B,s):
    return np.trace(s@A@B).real


def test():
    for _ in range(70):
        d = 3
        s = state(d)
        def gen(m):
            b = rng.normal(size=(d*m,d*m))+1j*rng.normal(size=(d*m,d*m))
            h = b+b.conj().T
            return h/norm(h,2)
        G,H = gen(3),gen(5)
        A,B = gap(G,d),gap(H,d)
        V = expm(-1j*gen(1))
        tr = lambda a: V@a@V.conj().T
        ad = lambda a: V.conj().T@a@V
        truth = inner(A,B,s)
        predicted = inner(A,ad(B),s)
        delta = inner(B,B,s)+inner(B,B,tr(s))-2*inner(B,ad(B),s)
        assert abs(truth-predicted) <= np.sqrt(inner(A,A,s)*max(delta,0))+1e-11
        for t in (.02,.0001):
            assert abs(score(G,H,t,t,s)/t**2-truth) < 8*t
            assert abs(score(G,H,t,t,s,tr)/t**2-predicted) < 8*t
    print("70 complex pairs with leakage, transfer, derivative and calibration checks passed.")


def twins():
    for k in range(1,81):
        u,v = 2-k,k-1
        angle = np.arctan2(v,u)
        R = expm(angle*g3@g1/2)@expm(angle*g4@g2/2)@expm(-angle*g2@g1/2)
        for a,b in ((u*g1+v*g2,u*g1+v*g3),(u*g2-v*g1,u*g2+v*g4)):
            assert norm(R@a@R.conj().T-b) < 1e-11
    print("80 count-dependent conjugacies passed on both axes.")
    t = np.pi/4
    G = kron(Z,g1)
    s = state(4)
    for name,D in (("same",g1),("opposite",-g1),("orthogonal",g4)):
        H = kron(Z,D)
        z = score(G,H,t,t,s)
        assert abs(z-inner(g1,D,s))<1e-12
        print(name, "probability of opposite signs %.6f"%max(0,(1-z)/2))
    U = expm(-np.pi*g4@g1/4)
    drift = lambda a: U@a@U.conj().T
    assert abs(score(G,kron(Z,g4),t,t,s,drift)+1)<1e-12
    assert abs(score(G,G,t,t,s,drift))<1e-12
    print("Uncontrolled rotation counterexample passed.")


def relay():
    # Dense evolution on clock, both comparison qubits and the 4-state hidden system.
    edge = np.sqrt(np.arange(1,16)*np.arange(15,0,-1))*2/3
    T = np.diag(edge,1)+np.diag(edge,-1)
    A = kron(kron(Z,I),g1)
    done = np.diag([0]*12+[1]*4)
    S = kron(done,kron(kron(Y,Y),np.eye(4)))
    P = kron(done,np.eye(16))
    init = kron(np.eye(16)[:,0:1],kron(np.ones((4,1))/2,np.eye(4)))
    for name,D in (("orthogonal",g4),("opposite",-g1)):
        B = kron(kron(I,Z),D)
        H = kron(T,np.eye(16))+block_diag(*([A]*4+[B]*8+[np.zeros_like(A)]*4))
        e,U = np.linalg.eigh(H)
        for t in (2.,2.15,2.3):
            W = U@(np.exp(-1j*e*t)[:,None]*(U.conj().T@init))
            C,L = [W.conj().T@O@W for O in (P,S)]
            c,z = C[0,0].real,L[0,0].real
            assert max(norm(C-c*np.eye(4)),norm(L-z*np.eye(4)))<1e-12
            assert c>.96 and (abs(z)<1e-12 if name=="orthogonal" else z<-.90)
            print("dense %s t %.2f completion %.6f score %.6f"%(name,t,c,0 if abs(z)<1e-12 else z))


if __name__=="__main__":
    test()
    twins()
    relay()

"""Check the seven pair identity, complete positivity correction and two clock rates."""
from fractions import Fraction as F
from math import exp,pi,sqrt
import numpy as np
from numpy.linalg import norm
rng=np.random.default_rng(375)
pairs={(0,1):-4,(0,2):4,(1,1):4,(2,1):-4,(3,1):2,(1,2):-4,(2,2):2}


def generator(H,jumps):
    def D(X):
        Y=1j*(H@X-X@H)
        for M in jumps:
            m=M.conj().T
            Y+=m@X@M-.5*(m@M@X+X@m@M)
        return Y
    d=len(H)
    return np.column_stack([D(z.reshape(d,d)).ravel() for z in np.eye(d*d)])


def apply(T,X):
    return (T@X.ravel()).reshape(X.shape)


def resolvent(D,rate):
    return np.linalg.inv(np.eye(len(D))-D/rate)


def check(D,A):
    P=(np.eye(len(A))+A)/2
    Q=np.eye(len(A))-P
    R=resolvent(D,1)
    S=resolvent(D,2)
    B=apply(R,A)
    C=apply(R,B)
    # Directly compute the observable for the signed sum of seven read pairs.
    score=np.eye(len(A),dtype=complex)
    for (i,j),w in pairs.items():
        X=apply(np.linalg.matrix_power(R,j),A)
        score+=w*apply(np.linalg.matrix_power(S,i),P@X@P-Q@X@Q)
    Y=A-2*B+2*C
    def diss(X):
        d=apply(D,X)
        return apply(D,X@X)-d@X-X@d
    # Z(t) = exp(-t) (a+t b), integral powers 1, t, t^2.
    a,b=2*(C-B),2*B
    c0,c2=diss(a),diss(b)
    c1=diss(a+b)-c0-c2
    extra=.5*apply(S,c0)+.25*apply(S@S,c1)+.25*apply(S@S@S,c2)
    assert norm(score-Y@Y-extra)<1.e-10
    assert np.linalg.eigvalsh(extra)[0]>-1.e-10
    assert np.linalg.eigvalsh(score)[0]>-1.e-10
    return score


def tests():
    for d in range(2,6):
        for i in range(30):
            gen=lambda: (rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/4
            E=gen()
            H=E+E.conj().T
            U=np.linalg.qr(gen())[0]
            A=(U*np.where(np.arange(d)<d//2,1,-1))@U.conj().T
            D=generator(H,[gen(),gen()] if i%2 else [])
            check(D,A)
    print("Seven correlations and integrated loss agree for 60 closed and 60 noisy examples.")
    I=np.eye(2)
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    H=np.kron(X,I)/2
    A=np.kron(Z,I)
    low=np.array([[0.,1.],[0.,0.]])
    for k in [0.,.001,.05,.4]:
        D=generator(H,[np.kron(I,low),sqrt(k/2)*np.kron(X,I)])
        S=check(D,A)
        q=np.trace(S).real/4
        assert norm(S-q*np.eye(4))<1.e-10
        assert abs(q-(1+2*((1/(1+k-1j))**2-1/(1+k-1j)).real))<1.e-10
        print("Damping on spectator 1, active dephasing %.3f, score %.9f"%(k,max(0,q)))
    # Bare measurement on occupied dark branch vs geometric mixtures of starts.
    L=np.array([[0,0,0],[0,0,0],[0,0,0]],complex)
    L[:2,:2]=X/2
    A3=np.diag([1.,-1.,1.])
    S=check(generator(L,[]),A3)
    assert norm(S-np.diag([0.,0.,1.]))<1.e-10
    print("Inaccessible spectator sector score 1, reachable qubit score 0.")

def exact():
    # Complex arithmetic with rational components.
    def mult(z,w):
        x,y=z
        a,b=w
        return x*a-y*b,x*b+y*a
    def seq(n,m):
        z=(F(1),F(0))
        for j in range(n):
            z=mult(z,(F(m*m,m*m+1),F(m,m*m+1)))
        return z[0]
    assert 1+sum(w*seq(j,1) for (i,j),w in pairs.items())==0
    assert 2*seq(1,2)-seq(2,2)==F(28,25)
    assert sum(abs(w) for w in pairs.values())==24
    print("Qubit agreement after one / two bells at rate 1:",(1+seq(1,1))/2,(1+seq(2,1))/2)
    print("Qubit agreement after one / two bells at rate 2:",(1+seq(1,2))/2,(1+seq(2,2))/2)
    print("Three schedule test: classical bound 1, ideal score 28/25.")
    bound=exp(-24000*.02**2/2)
    assert bound<.01
    print("24000 independent schedule draws, one-sided conditional bound %.7f"%bound)
    gap=exp(-2*pi/30)/(3+2*sqrt(3))**2
    assert gap>.019
    print("Classical seven-setting lower bound after warm-up %.8f"%gap)


if __name__=="__main__":
    tests()
    exact()

"""Autonomous clock. Check two-time probabilities and the action of a hidden crossing."""
from fractions import Fraction as F
from math import cos, sin, sqrt, pi, comb, acos
import numpy as np

k=np.kron
I=np.eye(2)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])


def check(a,b,eps=2.e-10):
    assert np.max(np.abs(a-b))<eps


def path(n):
    x=np.arange(n)
    h=np.diag(np.sqrt((x+1)*(n-x)),1)
    return h+h.T


def evolution(h):
    d,u=np.linalg.eigh(h)
    return lambda t:(u*np.exp(-1j*d*t))@u.conj().T


def amplitudes(n,t):
    return np.array([sqrt(comb(n,j))*(-1j*sin(t))**j*cos(t)**(n-j)
                     for j in range(n+1)])


def bands():
    a=F(3,4)**512+F(2**512,3**385)
    c=2**391*F(17,32)**512
    assert 96000*(3*a+2*c)<F(22,10**19)
    # Independent binomial sums at worst allowed endpoints.
    b=sum(F(comb(512,j),2**512) for j in range(385,513))
    f=sum(F(comb(512,j)*15**j,16**512) for j in range(392))
    assert b+F(3,4)**512<=a and f<=c
    print(f"Handoff miss <= {float(a):.6g}, final miss before disturbance <= {float(c):.6g}.")
    print(f"Both checks over 19200 clocks, union failure <= {float(19200*(3*a+2*c)):.7g}.")
    # Smaller model permits numerical tests of disturbance before probabilities underflow.
    n=32
    u=evolution(path(n))
    for x in np.linspace(pi/6,pi/4,9):
        s=amplitudes(n,x)
        check(s,u(x)[:,0])
        left=s.copy()
        left[1:25]=0
        for y in np.linspace(1.28,1.78,13):
            un=u(y-x)@s
            check(un,amplitudes(n,y))
            good=u(y-x)@(s-left)
            loss=1-np.linalg.norm(good[29:])**2
            assert loss<=3*np.linalg.norm(left)**2+2*np.linalg.norm(un[:29])**2+1.e-10
    print("117 coarse handoff and final reads with projection disturbance checked.")
    n=512
    t=acos(2**(-.5/n))
    check(cos(t)**n,1/sqrt(2))
    print(f"Balanced calibration wait for n=512: {t:.10f} at unit rate.")


def contact():
    n=4
    size=(n+1)**2
    # Clock pair, then one left and one right qubit.
    Q=np.zeros((size,size))
    Q[0,0]=1
    bell=(np.eye(4)-1j*k(Y,X))/sqrt(2)
    D=np.eye(4*size)+k(Q,bell.conj().T-np.eye(4))
    c=path(n)
    h0=k(k(c,np.eye(n+1))+k(np.eye(n+1),c),np.eye(4))
    h=D@h0@D.conj().T
    J=h-h0
    check(np.linalg.norm(J,2),2*sin(pi/8)*sqrt(2*n))
    dims=(n+1,n+1,2,2)*2
    j=J.reshape(dims).transpose(0,2,4,6,1,3,5,7).reshape(4*size,4*size)
    rank=np.linalg.matrix_rank(j,1.e-9)
    assert rank==4
    print(f"Bell crossing. n={n}, operator rank {rank}, interaction norm {np.linalg.norm(J,2):.9f}.")
    u=evolution(h)
    v=evolution(h0)
    state=np.eye(4*size)[:,0]
    for t in [.1,.28,pi/6,1.,pi/2,pi]:
        check(u(t),D@v(t)@D.conj().T)
        s=u(t)@state
        expected=k(k(amplitudes(n,t),amplitudes(n,t)),bell[:,0])
        check(s,D@expected)
    rng=np.random.default_rng(362)
    # Start in a committed sector, allow arbitrary local coherent motion on F.
    def probe():
        w=rng.normal(size=(2*n,2*n))+1j*rng.normal(size=(2*n,2*n))
        a=np.eye(2*(n+1),dtype=complex)
        a[2:,2:]=np.linalg.qr(w)[0]
        a[:2,:2]*=np.exp(1j*rng.normal())
        return a
    branch=np.eye(4*size)[:,4*(n+2)]
    other=branch
    for _ in range(24):
        p=k(probe(),probe()).reshape(n+1,2,n+1,2,n+1,2,n+1,2)
        p=p.transpose(0,2,1,3,4,6,5,7).reshape(4*size,4*size)
        check(p@D,D@p)
        t=rng.uniform(.01,3)
        branch=p@u(t)@branch
        other=p@v(t)@other
        check(branch,D@other)
        check(np.linalg.norm(branch.reshape(size,4),axis=1),np.linalg.norm(other.reshape(size,4),axis=1))
    print("Six full propagators and 24 arbitrary wait/probe prefixes match the local prediction.")
    # At a double-zero launch the laboratories can still inspect just the exposed output.
    out=4*size-4
    p=abs((u(pi/2)@state)[out+3])**2
    r=abs((v(pi/2)@state)[out+3])**2
    check(p,.5)
    check(r,0)
    print("With a trusted blank launch the completed 11 outcome is 1/2 versus zero.")


if __name__=='__main__':
    bands()
    contact()

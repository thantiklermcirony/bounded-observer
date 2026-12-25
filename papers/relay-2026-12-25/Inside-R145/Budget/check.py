"""Finite checks for the two-leg budget and a correlated silent input."""
from math import acosh,sinh,log,exp,sqrt
import numpy as np
from scipy.linalg import eigh
from scipy.special import rel_entr
from numpy.polynomial.legendre import leggauss


def sector_test(d):
    # Ancilla + spin zero inside. The other spins make d exterior layers.
    n=2**(d+2)
    chain=np.arange(n)%(n//2)
    charge=np.array([i.bit_count() for i in range(n)])
    anc=np.arange(n)//(n//2)
    label=2*(charge-anc)+anc
    h=np.zeros((n,n))
    for j in range(d):
        mask=(1<<j)*3
        for i in range(n):
            if (i&mask) in (1<<j,2<<j):h[i,i^mask]=1.
    D=np.diag((chain%2)*1.)
    swap=np.eye(n)[[i^[0,3,3,0][i>>(d)]*(1<<d) for i in range(n)]]
    # Apply one lab pulse at the start. Thereafter the lab can read spin zero.
    E=np.diag(((chain>>d)-.5))
    state=(anc==1)&(charge==2)
    rho=state.astype(float)/sum(state)
    weight=np.exp(-.6*charge)
    weight/=weight.sum()
    cost=rel_entr(rho,weight).sum()
    def prop(H):
        e,V=eigh(H)
        return lambda t:(V*np.exp(-1j*t*e))@V.T
    U=prop(h);V=prop(h+D)
    def tail(x):
        # projection off first d layers (only last spin remains)
        a=x.reshape(n//2,2,n//2,2)
        r=weight[:2]/sum(weight[:2])
        return x-np.kron(np.einsum('ijlj,j->il',a,r),np.eye(2))
    def norm(x):return sqrt(np.sum(abs(x)**2*weight))
    def comm(a,b):return a@b-b@a
    def back(e,u):return u.conj().T@e@u
    assert np.allclose(comm(np.diag(weight),swap),0)
    assert np.allclose(comm(np.diag(rho),h),0)
    nodes,weights=leggauss(48)
    for x in (.22,.38,.57,.8,1.7,3.1):
        T=x*d/2
        C=back(E,U(T)@swap)-back(E,V(T)@swap)
        # A smaller test algebra of diagonal ancilla and chain charge also
        # works: all its elements commute with the pulled-back switch.
        c0=np.array([np.diag(C).real[label==a].mean() for a in label])
        p=rho@abs(c0);q=weight@abs(c0);c=abs(rho@np.diag(C))
        assert abs(rho@c0-rho@np.diag(C))<1e-12 and c<=p+1e-12
        z=acosh(1/x) if x<1 else .1
        b=2*T*exp(-2*d*z+4*T*sinh(z))
        assert q<=b+1e-11
        if q>0:
            assert rel_entr(p,q)+rel_entr(1-p,1-q)<=cost+1e-10
        if b<1:assert c*(-log(b))<=cost+log(2)+1e-11
        test=weight*np.sign(c0)
        integral=0j
        for node,w in zip(nodes,weights):
            t=(node+1)*T/2
            u=U(t)
            a=u@swap@u.conj().T
            y=tail(back(E,V(T-t)))
            assert norm(tail(a))<=exp(-z*d+4*t*sinh(z))+1e-11
            assert norm(y)<=.5*exp(-z*d+4*(T-t)*sinh(z))+1e-11
            orig=a.conj().T@comm(y,D)@a
            two=a.conj().T@y@comm(D,a)+comm(D,a.conj().T)@y@a
            term=test@np.diag(two)
            assert abs(test@np.diag(orig)-term)<1e-12
            assert abs(term)<=4*norm(tail(a))*norm(y)+1e-11
            integral+=w*term*T/2
        assert abs(abs(integral)-q)<2e-11
    print('d=%d last time contrast %.8f, test mass %.8f, cost %.6f nats'%(d,c,q,cost))


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for d in range(1,5):sector_test(d)
    print('24 sector examples, 1152 quadrature nodes. Synthetic, with nonuniform charge weights.')

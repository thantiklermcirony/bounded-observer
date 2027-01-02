"""One-port work test on a coherent, correlated remainder.
All matrices are in the laboratory computational basis except the passive tuples.
"""
from math import pi, sqrt, sin, cos, comb
from fractions import Fraction as F
import numpy as np


def tail(n,k,p):
    return sum(comb(n,r)*p**r*(1-p)**(n-r) for r in range(k,n+1))


def ordered(m,k):
    limits={0:(0,0)}
    for _ in range(k):
        updated={}
        for s,(lo,hi) in limits.items():
            for j,a,b in [(0,0,0),(1,m-1,m),(2,2*m-1,2*m-1)]:
                l,h=updated.get(s+j,(10**9,-10**9))
                updated[s+j]=min(l,lo+a),max(h,hi+b)
        limits=updated
    return all(limits[j][1]<=limits[j+1][0] for j in range(2*k))


def model():
    q=1/3
    I=np.eye(2)
    G=np.kron([[0.,0.],[1.,0.]],np.eye(4))
    P=G@G.T
    tau=np.diag([1-q,q])
    eta=np.diag([.8,.2])
    R=np.array([[cos(pi/6),-sin(pi/6)],[sin(pi/6),cos(pi/6)]])
    V=np.eye(4)[[0,1,3,2]]@np.kron(R,I)
    sigma=V@np.kron(tau,eta)@V.T
    B=np.trace(sigma.reshape(2,2,2,2),axis1=1,axis2=3)
    C=np.trace(sigma.reshape(2,2,2,2),axis1=0,axis2=2)
    corr=np.linalg.norm(sigma-np.kron(B,C))
    assert corr>.1 and abs(B[1,1]-C[1,1])>.01
    print('Hidden occupations %.9f %.9f, product residual %.9f'%(B[1,1],C[1,1],corr))
    rho=np.kron(tau,sigma)
    loaded=np.kron(np.diag([0.,1.]),sigma)
    plus=np.kron(np.ones((2,2))/2,sigma)
    N=np.diag([x.bit_count() for x in range(8)])
    J=np.kron(I,V)
    psi=np.array([0.,1.,-1.,0.])/sqrt(2)
    project=np.outer(psi,psi)+np.diag([0.,0.,0.,1.])
    x,w=np.polynomial.legendre.leggauss(128)
    for m in range(2,7):
        assert ordered(m,m) and not ordered(m,m+1)
        pair=m*np.diag([0.,1.,1.,2.])-project
        H=J@np.kron(pair,I)@J.T
        assert np.linalg.norm(H@rho-rho@H)<1e-12
        comm=np.linalg.norm(H@N-N@H)
        assert comm>1.
        e,u=np.linalg.eigh(H)
        def line_data(A):
            a=u.T@A@u
            lines=e[:,None]-e[None,:]
            return sorted(set(int(round(y)) for y in lines[abs(a)>1e-9]))
        raised,neutral=line_data(G),line_data(P)
        assert raised==[m-1,m] and neutral==[-1,0,1]
        def read(t):
            U=(u*np.exp(-1j*t*e))@u.T
            p=1-np.trace(P@U@loaded@U.conj().T).real
            f=2*np.trace(G.T@U@plus@U.conj().T)
            spec=np.trace(rho@U.conj().T@G.T@U@G)/(1-q)
            assert abs(p-(1-q)*sin(t/2)**2)<1e-11
            assert abs(f-spec)<1e-11
            assert abs(f-.5*(np.exp(-1j*(m-1)*t)+np.exp(-1j*m*t)))<1e-11
            assert 2*np.arcsin(np.sqrt(max(0,p)))<=t+1e-10
            return p,f
        p=read(2*pi/3)[0]
        L=16*pi
        contrast=0.
        for t0,weight in zip(x,w):
            t=.5*L*(1+t0)
            contrast+=weight*(1-t/L)*(np.exp(1j*t)*read(t)[1]).real
        hit=(1+contrast)/2
        assert abs(hit-(.75 if m==2 else .5))<1e-10 and abs(p-.5)<1e-10
        print('m=%d, count commutator %.7f, lowest raising %d, neutral max %d, loss %.3f, Ramsey hit %.3f'
              %(m,comm,raised[0],neutral[-1],p,hit))
    print('All five port passive depths, line sets, timings and responses matched')


def decision():
    p0=F(308659,10**6)
    p1=F(550661,10**6)
    assert sin(3*pi/16)**2<float(p0) and (1+1/pi**2)/2<float(p1)
    b=max(tail(155,62,p0),tail(136,89,p1))
    power=tail(155,62,F(1,2))*tail(136,89,F(3,4))
    assert b<F(9852,10**6) and power>F(99026,100000)
    print('291 trials. Null below %.9f, power %.9f'%(float(b)+1e-9,float(power)))


if __name__=='__main__':
    model()
    decision()

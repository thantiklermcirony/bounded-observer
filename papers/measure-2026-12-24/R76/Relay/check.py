"""Two auxiliary labels replacing the final exchange. Check the full model on small graphs."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm,eigh_tridiagonal
from math import sqrt,pi
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
A=np.kron(Y,I)
B=np.kron(I,Y)
M=(A+B)/2
q=4
def build(m=2,r=100,s=1.):
    # Low space in units g=1, plus a,b. Rank chain. No tilt.
    N=m*m
    d=N+1
    w=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/m
    w[-1]=0
    low=np.kron(np.diag(w,1)+np.diag(w,-1),np.eye(q))
    J=np.eye(q)+1j*s*M
    D=np.zeros((2*q,2*q),complex)
    D[:q,q:]=r*J
    D[q:,:q]=r*J.conj().T
    W=np.zeros((2*q,q*d))
    W[:q,-2*q:-q]=sqrt(r)*np.eye(q)
    W[q:,-q:]=-sqrt(r)*np.eye(q)
    H=np.block([[low,W.T],[W,D]])
    di=np.linalg.inv(D)
    H0=low-W.T@di@W
    K=np.linalg.inv(J)
    assert np.max(abs(H0[-q:,-2*q:-q]-K))<1e-14
    E=np.vstack([np.eye(q*d),-di@W-di@di@W@H0])
    rem=np.vstack([-W.T@di@di@W@H0,di@di@W@H0@H0])
    assert np.max(abs(H@E-E@H0-rem))<1e-11
    assert np.linalg.norm(E[q*d:,:q])==0
    return H,H0
def trial(m,r,t):
    H,H0=build(m,r)
    v=expm(-1j*t*H)[:,0]
    u=expm(-1j*t*H0)[:,0]
    err=np.linalg.norm(v[:len(u)]-u)
    assert err<=t/r*(1+2/sqrt(r))+1e-10
    # Completed means outside both intermediate labels.
    out=v[-3*q:-2*q]
    R=np.vdot(out,out).real
    p=abs(expm(-1j*t*build(m,r,0.)[0])[-3*q,0])**2
    x=np.vdot(out,np.kron(X,X)@out).real
    z=np.vdot(out,np.kron(Z,Z)@out).real
    assert abs(p-x-z)<5e-11 and abs(z-x)<5e-11
    return err,R,p
for r in (10,100,1000):
    rows=[trial(3,r,t) for t in (1,2,3,4,1.5*pi,5,7,9)]
    print('Gap ratio %4d, max low error %.8f, ready %.8f, reference %.8f at 3pi/2'%(r,max(x[0] for x in rows),*rows[4][1:]))
# Full normalized rank chain without the perturbing diagonal. Diagnostic only.
def endpoint(r,s):
    m=18
    N=m*m
    links=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))/m
    w=np.r_[links[:-1],sqrt(r),r*sqrt(1+s*s),sqrt(r)]
    val,V=eigh_tridiagonal(np.zeros(N+3),w)
    return abs((V[0]*V[-1])@np.exp(-1j*val*9*pi))**2
for r in (100,10000):
    p=endpoint(r,0)
    q1=endpoint(r,1)
    print('Ideal 327-rank diagnostic ratio',r, 'reference %.8f, paired %.8f, same-sign %.8f'%(p,(p+q1)/2,q1))

g=F(1,10**8)
D=F(1,10**4)
nu=F(1,10**13)
C=F(1,2048)-F(21,100000)-5*nu/4
assert F(3,2)*D+F(1,1000000)<C and g<C
delta=9*F(355,113)*(F(102,100)*g/D+4*nu/g)
assert delta<F(402,100000)
# The full state compared to the ideal on LOW projection only. Use amplitude errors.
# High probabilities follow from the conserved norm.
assert F(9093,10000)**2<F(82688960,10**8)<F(82688962,10**8)<F(9094,10000)**2
pmin=(1-delta)**2
qmin=(F(9093,10000)-delta)**2
qmax=(F(9094,10000)+delta)**2
print('Rigorous error < %.9f, reference > %.9f, slow sector %.9f to %.9f'%(float(delta),float(pmin),float(qmin),float(qmax)))
print('Joint readiness %.9f to %.9f. Fidelity > %.9f.'%(float((pmin+qmin)/2),float((1+qmax)/2),float(pmin/(pmin+qmax))))
assert pmin>F(9919,10000) and qmax<F(835,1000) and qmin>F(819,1000)

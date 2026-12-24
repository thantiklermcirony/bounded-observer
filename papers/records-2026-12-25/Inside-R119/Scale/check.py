"""Clock calibration in a reduced model. Units a = hbar = 1."""
import math
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(252634)
def d(p):
    return 1/(p+np.sqrt(p*p-1))
def inv(v):
    return (1+v*v)/(2*v)
def two_contact(rho,p,L,phase=0.):
    k=len(p)
    H=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2.),np.eye(k))
    T=np.diag(np.exp(1j*np.r_[p*L,np.sqrt(p*p-1)*L+phase]))
    U=H@T@H
    assert np.linalg.norm(U.conj().T@U-np.eye(2*k))<1e-12
    tau=U[:,:k]@rho@U[:,:k].conj().T
    return np.trace(tau[:k,:k]).real
L0=math.pi
for p in (1.25,5.):
    c=two_contact(np.eye(1),np.array([p]),L0)
    assert abs(inv(np.arccos(2*c-1)/L0)-p)<1e-12
    print('Sharp momentum %.2f   probability %.12f'%(p,c))
def recover(y):
    K=len(y)//2
    # T_j power coefficients, invert by lower triangular solve.
    A=np.polynomial.chebyshev.poly2cheb
    C=np.zeros((2*K,2*K))
    for j in range(2*K):
        z=A(np.eye(2*K)[j])
        C[j,:len(z)]=z
    moments=C@y
    G=moments[np.add.outer(np.arange(K),np.arange(K))]
    k=np.linalg.matrix_rank(G,tol=1.e-11)
    h=np.linalg.solve(G[:k,:k],-moments[k:k+k])
    x=np.sort(np.polynomial.polynomial.polyroots(np.r_[h,1.]))
    w=np.linalg.solve(np.vander(x,k,increasing=True).T,moments[:k])
    return inv(np.arccos(x)/L0),w

for k in range(1,6):
    x=np.linspace(-.84,.87,k)
    p=inv(np.arccos(x)/L0)
    w=np.arange(1,k+1,dtype=float)
    w/=sum(w)
    y=np.array([2*two_contact(np.diag(w),p,j*L0)-1 for j in range(12)])
    P,W=recover(y)
    assert max(abs(P-p))<1e-8 and max(abs(W-w))<1.e-8
    if k==3:print('Recovered momenta',*(f'{s:.8f}' for s in P),'and weights',*(f'{s:.8f}' for s in W))
for k in range(1,15):
    x=[F(2*i+1,2*k)-1 for i in range(2*k)]
    b=[1/math.prod(t-u for u in x if u!=t) for t in x]
    assert sum(t>0 for t in b)==sum(t<0 for t in b)==k
    a=[F(1)]*len(x)
    c=x[:]
    for j in range(2*k):
        gap=sum(t*u for t,u in zip(b,a))
        assert gap==(0 if j<2*k-1 else 2**(j-1))
        a,c=c,[2*z*t-u for z,t,u in zip(x,c,a)]
print('Five finite inversions, fourteen rational indistinguishable pairs through the next-to-last step.')

def trace_distance(rho,p,T):
    U=np.diag(np.exp(1j*T*p))
    return sum(abs(np.linalg.eigvalsh(rho-U@rho@U.conj().T)))/2
for _ in range(350):
    k=int(rng.integers(2,8))
    p=1.02+3*rng.random(k)
    M=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))
    rho=M@M.conj().T
    rho/=np.trace(rho)
    L=rng.uniform(.1,L0)
    T=rng.uniform(.5,3.)
    Z=np.diag(rho)@np.exp(1j*L*d(p))
    x,y=two_contact(rho,p,L),two_contact(rho,p,L,np.pi/2)
    assert abs(2*x-1-Z.real)<1.e-12 and abs(2*y-1-Z.imag)<1.e-12
    assert two_contact(rho,p,L0)<two_contact(rho,4*p,L0)
    D=trace_distance(rho,p,T)
    pairs=np.triu_indices(k,1)
    ratio=np.abs(np.sin(np.subtract.outer(p,p)[pairs]*T/2)/np.sin(np.subtract.outer(d(p),d(p))[pairs]*L/2))
    C=max(ratio)
    lower=(2*L/(np.pi*T)*(max(p)/np.sqrt(max(p)**2-1)-1))
    assert D*D<=C*C*(1-abs(Z)**2)+1.e-9 and C*lower<1+1.e-10
    i=int(np.argmax(ratio))
    u=p[[pairs[0][i],pairs[1][i]]]
    D2=trace_distance(np.ones((2,2))*.5,u,T)
    assert abs(D2-C*abs(np.sin((d(u[0])-d(u[1]))*L/2)))<1.e-12
print('350 mixed-state bounds, both quadratures, rescaling tests and 350 pure two-point equalities.')
for P in (2.,20.,200.):
    p=np.array([P,P+np.pi])
    tv=trace_distance(np.ones((2,2))*.5,p,1.)
    z=abs(np.exp(1j*d(p)*L0).mean())
    assert abs(tv-1)<1.e-12
    print('No cap: min p %6.1f   motion %.6f    visibility %.12f'%(P,tv,z))
p=np.array([1.25,1.25+1.e-12])
assert abs(d(p[1])-d(p[0]))<1e-11 and d(p[1])<d(p[0])
print('Exactly diagonal states can lose visibility with zero motion.')
assert trace_distance(np.eye(2)/2,np.array([1.25,5.]),L0)<1e-12

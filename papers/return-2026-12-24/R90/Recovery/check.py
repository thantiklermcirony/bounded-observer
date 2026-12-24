"""Exact algebra for the eight sample counterexample. Numerical channel checks."""
from fractions import Fraction as F
from math import comb
import numpy as np
h=16
N=h+1
b=np.array([comb(h,j)/2**h for j in range(N)])
k=np.arange(N)
Z=np.exp(2j*np.pi*k/N)

def words():
    T={0}
    for j in range(1,9):
        T.update([j,(-j)%N])
        assert len(T)==1+2*j
    assert len(T)==N
    # The degree-15 real polynomial missing the last conjugate pair
    # is (X^17-1)/(X^2-c X+1), c=2cos(16pi/17). Evaluate symbolically
    # in Q[u]/(1+u+...+u^16), c=u^8+u^9. Multiplication by power is cyclic.
    def reduce(v):
        return tuple(x-v[16] for x in v)
    def unit(i): return reduce([int(j==i%N) for j in range(N)])
    def timesc(p): return reduce([p[(j-8)%17]+p[(j-9)%17] for j in range(N)])
    def plus(v,w): return reduce([x+y for x,y in zip(v,w)])
    def minus(v,w): return reduce([x-y for x,y in zip(v,w)])
    zero=(0,)*N
    poly=[minus(zero,unit(0))]
    poly.append(timesc(poly[0]))
    for _ in range(2,16):
        poly.append(minus(timesc(poly[-1]),poly[-2]))
    assert poly[-1]==unit(0)
    assert minus(poly[-2],timesc(poly[-1]))==zero
    def evaluate(t):
        v=zero
        for i,w in enumerate(poly):
            v=plus(v,[w[(j-i*t)%17] for j in range(N)])
        return v
    assert [t for t in range(N) if evaluate(t)!=zero]==[8,9]
    print('Exact cyclotomic calculation: 15 zeros, only roots 8 and 9 expose this tag.')
    coeff=np.array([sum(np.array(c)*Z).real for c in poly]+[0.])
    d=coeff/b
    d/=max(abs(d))
    assert abs(d@b)<1e-14 and np.ptp(d)>1.12
    both=coeff+np.r_[0,coeff[:-1]]
    full=both/b
    full/=max(abs(full))
    assert full[0]==-1 and full[-1]==1
    return d,full

def channel(d):
    # Output space consists of two orthogonal tagged copies.
    V=[]
    w=np.sqrt(b)
    E=np.zeros((2*N,2*N),complex)
    for j,s in enumerate([1,-1]):
        op=np.zeros((2*N,N),complex)
        op[N*j:N*(j+1)]=np.diag(np.sqrt((1+s*d)/2))
        V.append(op)
        y=op@w
        E+=np.outer(y,y.conj())/(y.conj()@y)
    assert np.linalg.norm(E@E-E)<1e-13
    assert np.linalg.norm(sum(v.conj().T@v for v in V)-np.eye(N))<1e-13
    A=sum(v.conj().T@E@v for v in V)
    assert np.linalg.norm(A-np.outer(w,w)-np.outer(w*d,w*d))<1e-13
    extra=[abs((d*b)@(z**k))**2 for z in Z]
    assert max(extra[:8])<1e-22 and extra[8]>1e-9
    print('Ninth excess above ideal %.9f parts per million'%(1e6*extra[8]))
    a,c=np.argmax(d),np.argmin(d)
    v=np.eye(N)[:,a]
    u=np.eye(N)[:,c]
    signed=np.outer(v,u)+np.outer(u,v)
    dist=sum(abs(np.linalg.eigvalsh(sum(t@signed@t.conj().T for t in V))))/2
    pred=sum(np.sqrt((1+s*d[a])*(1+s*d[c]))/2 for s in (-1,1))
    assert abs(pred-dist)<1e-13 and dist<2/3
    if d[-1]==1:assert dist==0
    print('Trace distance on selected phase signs after the channel %.9f'%dist)

def rare():
    p=F(1,2**16)
    assert 4*p/(1-p)==F(4,65535)<F(62,10**6)
    Q=np.zeros((N,N))
    Q[0,0]=1
    Q[1:,1:]=np.outer(np.sqrt(b[1:]),np.sqrt(b[1:]))/(1-b[0])
    for t in np.linspace(0,np.pi,513):
        y=np.sqrt(b)*np.exp(1j*t*k)
        a=np.sqrt(b)@y
        v=np.vdot(y,Q@y)
        assert abs(v-abs(a)**2-float(p/(1-p))*abs(1-a)**2)<2e-14
    print('Rare-energy dephasing passes 62 ppm at every angle. An endpoint phase sign is lost.')

def isometry():
    # Orthogonal error images, then mix the Kraus basis so Gram has cross terms.
    rng=np.random.default_rng(1617)
    u,_=np.linalg.qr(rng.normal(size=(51,51))+1j*rng.normal(size=(51,51)))
    v,_=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
    p=np.array([.11,.36,.53])
    ops=[sum(v[i,j]*np.sqrt(p[j])*u[:,j*N:(j+1)*N] for j in range(3)) for i in range(3)]
    lambda0=np.array([[(a.conj().T@c)[0,0] for c in ops] for a in ops])
    for i,a in enumerate(ops):
        for j,c in enumerate(ops):
            assert np.linalg.norm(a.conj().T@c-lambda0[i,j]*np.eye(N))<1e-13
    E=u@np.kron(np.eye(3),np.outer(np.sqrt(b),np.sqrt(b)))@u.conj().T
    A=sum(a.conj().T@E@a for a in ops)
    assert np.linalg.norm(A-np.outer(np.sqrt(b),np.sqrt(b)))<1e-13
    # All matrix units (completely determines the map)
    blocks=[(u.conj().T@a).reshape(3,N,N) for a in ops]
    phi=sum(np.einsum('aij,akl->ikjl',z,z.conj()) for z in blocks)
    assert np.linalg.norm(phi.reshape(N*N,N*N)-np.eye(N*N))<1e-12
    print('All 289 matrix units restored for a noisy reversible channel with mixed Kraus basis.')

if __name__=='__main__':
    for leak in words(): channel(leak)
    rare()
    isometry()

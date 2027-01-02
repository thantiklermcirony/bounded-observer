"""Real overlap calibration, no hardware or external data. Python 3.11 + NumPy."""
import numpy as np
from itertools import product
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Use assertions.')
def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<2e-11,(a,b)
I=np.eye(4,dtype=int)
i=np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
j=np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
k=i@j
Q=np.array([I,i,j,k,-I,-i,-j,-k])
near(i@j,-j@i)
def score(W,p,g):
    # Independent U,V with the same law. Use Vg as a changed launch.
    ys=W@g
    A=ys@g
    M=ys.T@(p[:,None]*ys)
    B=np.einsum('ijk,jk->i',W,M)
    return (p@(A*A),p@(A*B))
def channel(W,p):
    D=sum(t*np.kron(x,x) for t,x in zip(p,W))
    near(D,D.T)
    eig=np.linalg.eigvalsh(D)
    assert eig[0]>-1e-10 and abs(eig[-1]-1)<1e-10
    return D,eig
rng=np.random.default_rng(578)
for r,f,W in [(2,1,np.array([s@np.diag([u,v]) for s in (np.eye(2),np.eye(2)[::-1]) for u,v in product([-1,1],repeat=2)])),(2,2,Q[[0,1,4,5],:2,:2]),(4,4,Q)]:
    p=np.ones(len(W))/len(W)
    D,eig=channel(W,p)
    near(sum(eig>1-1.e-8),f)
    for _ in range(24):
        g=rng.normal(size=r)
        g/=np.linalg.norm(g)
        near(score(W,p,g),(1/r,f/r**2))
    print('Real dimension %d, fixed algebra %d, p %.6f, q %.6f, q/p %.6f'%(r,f,1/r,f/r**2,f/r))
for _ in range(64):
    c=rng.normal(size=4)
    A=np.einsum('i,ijk->jk',c,Q[:4])
    near(A.T@A,(c@c)*I)
print('64 linear-combination gain tests passed.')
# Irreducible rank-eight family. One independent quaternion per block.
base=np.array([np.block([[a,0*I],[0*I,b]]) for a,b in product(Q,repeat=2)])
W=np.vstack([base,np.roll(base,4,axis=1)])
g=np.eye(8)[0]
def weights(e):
    return np.repeat([1-e,e],64)/64
for e in [F(1,2),F(1,10),F(1,100),F(1,1000),F(1,10000)]:
    n=20
    a=(1-2*e)**n
    pn=(1+a)/8
    qn=(1+a)**2/16
    assert qn/pn==(1+a)/2
    p=weights(float(e))
    D,eig=channel(W,p)
    near(eig[-8:],np.repeat([1-2*float(e),1.],4))
    near(eig[:-8],0.)
    pn_w=weights(float((1-a)/2))
    Dn,_=channel(W,pn_w)
    near(np.linalg.matrix_power(D,n),Dn)
    near(score(W,pn_w,g),(float(pn),float(qn)))
    print('swap %.4f, n=20, p %.8f, q %.8f, q/p %.8f, slow value %.4f'%(e,pn,qn,qn/pn,1-2*e))
# Stress-test nonuniform finite-time formula on 128 asymmetric random channels.
# Each channel has inverse-paired weights and a half chance of identity.
for _ in range(128):
    Z=W[rng.integers(len(W),size=7)]
    B=np.concatenate([np.eye(8)[None],Z,Z.transpose(0,2,1)])
    probs=rng.random(7)
    probs/=probs.sum()
    p=np.r_[.5,.25*probs,.25*probs]
    D,eig=channel(B,p)
    if sum(eig>1-1e-10)!=4:continue
    n=int(rng.integers(1,20))
    R=np.linalg.matrix_power(D,n)
    u=rng.normal(size=8)
    u/=np.linalg.norm(u)
    M=(R@np.outer(u,u).ravel()).reshape(8,8)
    P=u@M@u
    S=np.kron(np.outer(u,u),M)
    Qn=np.trace(R@S)
    ss,vec=np.linalg.eigh(D)
    cap=float(rng.uniform(.4,.99))
    projected=np.diag(vec.T@S@vec)
    wf=sum(projected[ss>1-1e-10])
    w=sum(projected[(ss>cap)&(ss<1-1e-10)])
    assert wf<=P/2+1e-10
    assert Qn<=P/2+(1-P/2)*cap**n+(1-cap**n)*w+1e-10
print('128 inverse-paired random channels sampled. Reducible channels excluded in the finite inequality.')

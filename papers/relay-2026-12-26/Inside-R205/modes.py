"""Finite checks of transport, mode removal and recovery. All models synthetic."""
from math import sqrt, log, exp
from fractions import Fraction as F
import numpy as np
from spin import nodes,sym

# Box packet bound and finite discrimination in Resolution.
assert sum(F(1,1)/int(np.prod(range(1,i+1),dtype=int)) for i in range(0,5)) + F(1,120)*F(6,5)<F(11,4)
assert F(67,64)<F(33,32)**2
gamma=F(4,11)*F(5,6)**3*F(32,33)
assert gamma>F(1,5) and gamma>4*F(1,25)
print('Rational common response lower bound %.9f'%gamma)
print('Required trials per part per entry at W=1, 95 percent, sampling error 0.02:',int(np.ceil(40000*log(320))))
rng=np.random.default_rng(205)
def near(x,y,eps=1e-10):assert np.max(np.abs(x-y))<eps
def boost(p):
    u=sqrt(1+sum(x*x for x in p))
    x,y,z=p
    M=np.array([[u+z,x-1j*y],[x+1j*y,u-z]])
    a=(M+np.eye(2))/sqrt(2*(1+u))
    near(a@a.conj().T,M)
    near(np.linalg.det(a),1)
    return a

# For each sampled input/output velocity pair form a genuine Lorentz transformation.
z,v,w=nodes(3)
K=sym(1,z,v)
N=7
B=[boost(rng.uniform(-1,1,3)) for _ in range(N)]
weight=rng.uniform(.1,1,N)
packet=rng.normal(size=N)+1j*rng.normal(size=N)
packet/=np.sqrt(np.vdot(packet,weight*packet).real)
def normalize(a):return a/np.linalg.norm(a)
v0=np.sqrt(weight)*packet
P=np.outer(v0,v0.conj())
near(P@P,P)
operators={}
for i,bi in enumerate(B):
    for j,bj in enumerate(B):
        g=bi@K@np.linalg.inv(bj)
        near(g@bj@bj.conj().T@g.conj().transpose(0,2,1),bi@bi.conj().T)
        k=np.linalg.inv(bi)@g@bj
        near(k,K)
        D=[sym(t,k[:,0,0],k[:,1,0]) for t in range(4)]
        for s in range(4):
            for t in range(4):
                op=operators.setdefault((s,t),np.zeros((N,t+1,N,t+1),complex))
                kernel=np.einsum('k,k,kij->ij',w,(s+1)*D[s][:,0,0].conj(),D[t])
                op[i,:,j,:]=P[i,j]*kernel
for (s,t),a in operators.items():
    op=a.reshape(N*(t+1),-1)
    near(op.conj().T,op)
    near(op@op,op)
    assert np.linalg.matrix_rank(op,tol=1e-8)==int(s==t)
    if s==t:
        near(a[:,0,:,0],P)
        for copies in (1,2,5):
            assert np.linalg.matrix_rank(np.kron(op,np.eye(copies)),tol=1e-8)==copies
print('49 velocity pairs and 196 rotations per pair. Four target spins by four incident spins.')
print('Projected ranks for equal spin: 1, 2, 5 for that many copies. Other spins: zero.')
# Same modes but unprojected orthogonal packets can have spurious rank 2.
x=rng.normal(size=N)+1j*rng.normal(size=N)
v1=normalize(x-P@x)
U=np.stack([v0,v1],axis=1)
near(U.conj().T@U,np.eye(2))
near(U.conj().T@P@U,np.diag([1,0]))
# Mixtures in a single unresolved band.
for n in range(1,9):
    for j in range(40):
        m=np.sort(rng.uniform(.8,1.2,n))
        if j%5==0:m.fill(1.)
        M=np.diag(m)
        X=np.eye(n)+.04*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        G=X.conj().T@X
        H=X.conj().T@M@X
        def roots(H,G):
            C=np.linalg.inv(np.linalg.cholesky(G))
            return np.linalg.eigvalsh(C@H@C.conj().T)
        near(roots(H,G),m)
        def perturb(A):
            x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            y=x+x.conj().T
            return A+.001*y/np.linalg.norm(y,2)
        GH,HH=perturb(G),perturb(H)
        c=np.linalg.eigvalsh(GH).min()
        assert c>.001
        near(roots(HH,GH),m,(.001+1.2*.001)/c+1e-12)
        L=np.linalg.inv(GH)
        cost=abs(L)@abs(G-GH)
        assert max(cost.sum(axis=1))<1
print('320 complex mass pencils including repeated masses and finite-error bounds.')
# Two masses seen from just one equal mixture give the mean, not a true particle mass.
assert F(1,2)*(F(4,5)+F(6,5))==1
print('Single-profile compression of 0.8 and 1.2 gives 1.0.')

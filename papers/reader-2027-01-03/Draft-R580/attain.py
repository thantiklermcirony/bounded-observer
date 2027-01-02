"""Build the maximizing eight-by-eight event, replay in the position basis."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from numpy.linalg import norm
from math import sqrt
N=8
sites=np.array(list(product(range(N),repeat=2)))
k=2*np.pi*sites/N
r=np.array(list(product([-1,0,1],repeat=2)))
U=np.exp(1j*k@sites.T)/N
E=np.exp(1j*k@r.T)/N
I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
def expi(t,A):
    return np.cos(t)[:,None,None]*I+1j*np.sin(t)[:,None,None]*A
def walk(v):
    return expi(v*k[:,0],Z)@expi(v*k[:,1],X)
def dag(A):return A.conj().swapaxes(-1,-2)
def realspace(M):
    return np.einsum('px,pij,py->xiyj',U.conj(),M,U,optimize=True).reshape(128,128)
W=walk(1);S=walk(2)
assert norm(realspace(W).conj().T@realspace(W)-np.eye(128))<1e-11
scores=[]
for i,j in sites:
    g=8*((sites[:,0]+i)%N)+(sites[:,1]+j)%N
    A=np.eye(36).reshape(9,2,2,36)
    K=np.einsum('pa,aijb->pijb',E,A)
    G=np.zeros((36,36),complex)
    for h in range(4):
        K=np.einsum('pmi,pijb,pjn->pmnb',dag(W[g]),K,S,optimize=True)
        B=np.einsum('pa,pijb->aijb',E.conj(),K).reshape(36,36)
        G+=dag(B)@B/4
    vals,vecs=np.linalg.eigh(G)
    scores.append(vals[-1])
    if abs(vals[-1]-43/128)<1e-11:
        best=(g.copy(),vecs[:,-1],int(i),int(j))
assert abs(max(scores)-43/128)<1e-11
g,v,i,j=best
K=np.einsum('pa,aij->pij',E,v.reshape(9,2,2))
K/=np.linalg.svd(K,compute_uv=False).max()
A=np.einsum('px,pij,py->xiyj',U[g].conj(),K,U,optimize=True).reshape(128,128)
assert abs(norm(A,2)-1)<1e-10
dif=(sites[:,None]-sites[None,:]+4)%8-4
ok=(abs(dif)<=1).all(axis=2).repeat(2,axis=0).repeat(2,axis=1)
w=realspace(W);s=realspace(S)
def check(A):
    rates=[];total=norm(A)**2
    for j in range(5):
        assert abs(norm(A)**2-total)<1e-10
        rates.append(norm(A[ok])**2/total)
        A=w.conj().T@A@s
    return rates,total/128
p,b=check(A)
assert p[0]>1-1.e-12 and abs(sum(p[1:])/4-43/128)<1e-11
print('Shift indices',i,j,'probability accepted %.8f'%b)
print('Accepted hits by delay',' '.join('%.8f'%v for v in p))
print('Mean on positive delays %.8f'%(sum(p[1:])/4))
# The best ratio does not require a uniform or deterministic success rate.
p,b=check(np.eye(128))
assert abs(b-1)<1.e-12 and sum(p[1:])<=4*43/128+1.e-11
print('Identity converter same input/output sites, unequal speeds',' '.join('%.8f'%v for v in p))
w=s
p,b=check(np.eye(128))
assert min(p)>1-1.e-12
print('Equal dynamics control: all five hit probabilities 1')
a=(1+sqrt(43/128))/2
assert F(43,128)**5<F(1,100)
assert F(43,128)<F(58,100)**2 and F(79,100)**20<F(1,100)
print('No-locality upper bound %.9f, 20 prespecified hits %.9f'%(a,a**20))

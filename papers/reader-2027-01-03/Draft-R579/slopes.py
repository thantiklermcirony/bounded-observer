"""Moving standard. Rank obstruction and arithmetic of the finite-level examples."""
from fractions import Fraction as F
from math import gcd
from itertools import product
import numpy as np
from numpy.linalg import matrix_rank,norm

if not __debug__:
    raise RuntimeError("Use assertions")
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
k=np.kron
def pair(H,K):
    return k(H,np.eye(len(K)))+k(np.eye(len(H)),K)
def check(A,B=0):
    assert norm(A-B)<1e-10
def nonadditive(T,n,d):
    r=T.reshape(n,d,n,d)
    return T-k(np.trace(r,axis1=1,axis2=3),np.eye(d)/d)-k(np.eye(n)/n,np.trace(r,axis1=0,axis2=2))+np.trace(T)*np.eye(n*d)/(n*d)
def included(H,K,delta):
    n,d=len(H),len(K)
    A=pair(H,K)
    A=A/norm(A,ord=2)
    terms=[]
    row=[]
    t=np.eye(n*d)
    for j in range(n*d):
        terms.append(nonadditive(t,n,d).ravel())
        row.append(np.trace(k(delta,np.eye(d)/d)@t))
        t=t@A
    G=np.stack(terms,axis=1)
    return matrix_rank(G,1e-10)==matrix_rank(np.vstack([G,row]),1e-10)

# Real noncommuting pencil. Swap second record spin with identical reference spin.
v=np.array([0,1,-1,0])/np.sqrt(2)
rho=np.outer(v,v)
sig=np.eye(4)/4
SWAP=np.eye(8).reshape(2,2,2,8).transpose(0,2,1,3).reshape(8,8)
out=SWAP@k(rho,I/2)@SWAP.T
check(np.trace(out.reshape(4,2,4,2),axis1=1,axis2=3),sig)
check(np.trace(out.reshape(4,2,4,2),axis1=0,axis2=2),I/2)
B=pair(Z,2*Z)
check(np.trace(rho@B@B),1.)
check(np.trace(sig@B@B),5.)
for s in np.linspace(-1.,1.,29):
    g=X+s*Z
    H=pair(g,2*g)
    check(SWAP@pair(H,2*g)@SWAP.T,pair(H,2*g))
    assert included(H,2*g,rho-sig)
    assert not included(H,.7*g,rho-sig)
print("29 settings, noncommuting pencil: resonant swap passes, changed reference fails at every setting.")
print("Record mean squared speed changes from 1 to 5.")

# Sharp denominator examples, using exact rational velocities.
cases=0
def move(k,r,m,x):
    step=m if x>0 else r-m
    return (k+step)%r, 1 if k+step>=r else -1
for r in range(3,18):
    for m in range(r//2+1,r):
        if gcd(m,r)!=1:continue
        cases+=1
        a=F(2*m-r,r)
        levels=[F(2*k-r+1,r) for k in range(r)]
        slow,fast={},{}
        for x in [-a,a]:
            outputs=[]
            for i in range(r):
                j,y=move(i,r,m,x)
                assert x+levels[i]==y+levels[j]
                slow[x,i]=(y,x,j)
                fast[y,x,j]=(x,i)
                outputs.append(j)
            assert sorted(outputs)==list(range(r))
            j=0
            visited=set()
            while j not in visited:
                visited.add(j)
                j=move(j,r,m,x)[0]
            assert len(visited)==r
        assert all(fast[image]==key for key,image in slow.items())
print(cases,"reduced fractions checked with exact switch permutations and full denominator cycles.")

for N in range(1,13):
    h=[]
    words=0
    for k0 in range(4):
        for signs in product([-1,1], repeat=N):
            i=k0
            outputs=[]
            for x in signs:
                j,y=move(i,4,3,x)
                assert j==(i-x)%4 and 2*y==x+i-j
                outputs.append(2*y)
                i=j
            assert sum(outputs)+i==k0+sum(signs)
            h.append(outputs)
            words+=1
    A=np.asarray(h,dtype=np.int64)
    assert (A.sum(axis=0)==0).all()
    Q=A.T@A
    for t in range(N):
        for u in range(t+1,N):
            target=-2 if u-t==1 else (-1)**(u-t)
            assert Q[t,u]==words*target
    twice=Q.sum()-np.trace(Q)
    assert twice==words*(-3*N+2+N%2)
    if N in [1,2,5,12]:
        print("N",N,"complete histories",words,"twice the covariance sum",twice//words)
print("All reference levels and input strings through length 12 passed.")

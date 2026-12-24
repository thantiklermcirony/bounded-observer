import numpy as np
from itertools import permutations
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
from math import prod
getcontext().prec=40
# Table I in Botermann et al., arXiv:1409.7951, MHz.
v1,v2,a,p=map(D,['546455143.0','546474960.7','384225534.98','777210326.98'])
R=(a*p/(v1*v2)).sqrt()
u=R*sum((D(s)/v)**2 for s,v in zip(['.43','.43','1.6','1.25'],[v1,v2,a,p])).sqrt()/2
print('Lithium product residual %.5f ppb, uncorrelated standard error %.5f ppb.'%((R-1)*10**9,u*10**9))
assert abs((R-1)*10**9-D('1.5'))<D('.1') and abs(u*10**9-D('2.3'))<D('.1')
rng=np.random.default_rng(103)
def near(a,b):assert np.allclose(a,b,rtol=1e-9,atol=1e-9)
for n in range(1,7):
    T=rng.normal(size=(n,n));g=T.T@T+np.eye(n)
    V=rng.normal(size=(20,n))
    V=V/np.sqrt(np.sum((V@g)*V,axis=1))[:,None]*rng.uniform(.01,.96,(20,1))
    V[0]=0
    H=1-np.sum((V@g)*V,axis=1)
    rate=np.exp(rng.normal(size=20))
    A=np.ones((20,20))
    for i,j in permutations(range(20),2):
        d=V[j]-V[i];l=d@g@d
        b=(-V[i]@g@d+np.sqrt((V[i]@g@d)**2+l*H[i]))/l
        A[i,j]=1-1/b
    Dp=A*rate[:,None]/rate[None,:]
    loop=Dp[0,:,None]*Dp*Dp[:,0][None,:]
    near(loop,loop.T);near(A[0]/A[:,0],H)
    K=np.cosh(-np.log(Dp*Dp.T)/2)
    near(K,(1-V@g@V.T)/np.sqrt(np.outer(H,H)))
    B=np.outer(K[0],K[0])-K
    assert np.linalg.eigvalsh(B).min()>-1e-9
    assert np.linalg.matrix_rank(B,tol=1e-8)==n
print('Loop calibration and rank recovered for 20 stations in each of 1 through 6 dimensions.')
for sizes in [[1,1,1],[2,5,7],[4,1,11]]:
    for r in [Q(2),Q(1001,1000)]:
        P=[]
        for row in [(r*r,r,1),(1,r*r,r),(r,1,r*r)]:
            P.append([Q(x)/sum(a*b for a,b in zip(row,sizes)) for x in row])
        A=lambda u,v:min(y/x for x,y in zip(P[u],P[v]))
        L=prod(A(i,(i+1)%3)/A((i+1)%3,i) for i in range(3))
        assert L==1/r**3
print('Three positive blocks give oriented ratio r^(-3) with equal and unequal multiplicities.')
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
A=[np.kron(Z,x) for x in [X,Y,Z]]
M=np.kron(X,I);J=-1j*A[0]@A[1]@A[2];f=np.eye(4)
near(J,np.kron(Z,I));near(J@M,-M@J)
rho=(f+J)/4
for x in A: near(rho@x,x@rho)
assert np.linalg.norm(rho@M-M@rho)>0
near(np.trace(rho@J),1);near(np.trace(J),0)
for n in range(100):
    p=rng.normal(size=3);m=rng.uniform(.01,9)
    H=m*M+sum(a*x for a,x in zip(A,p))
    near(H@H,(m*m+p@p)*f)
    bad=m*J+sum(a*x for a,x in zip(A,p))
    if np.linalg.norm(p)<m:assert min(abs(np.linalg.eigvalsh(bad)))<m
    t=rng.uniform(0,10)
    U=np.cos(m*t)*f-1j*np.sin(m*t)*M
    near(np.trace(J@U@rho@U.conj().T),np.cos(2*m*t))
    near(np.trace(J@U@J@U.conj().T)/4,np.cos(2*m*t))
for i,j,k in permutations([*A,M],3):near(np.trace(i@j@k),0)
for axes in (A,A+[M],A+[M,np.kron(Y,I)]):
    near(sum(np.linalg.norm(J@a-a@J)**2 for a in axes)/16,len(axes)-3)
print('Stationary commutator checks at 3,4,5 axes. 100 mass and time cases passed.')

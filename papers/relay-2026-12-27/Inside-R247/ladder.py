"""Conserving finite unitaries, the exact energy and momentum budget, and a dead end."""
from fractions import Fraction as Q
import math
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import expm
from itertools import product

# Restoration of motion can leave a charged output only when another system pays.
# Basis: fast body label, candidate slow mode, battery, donor.
labels=list(product(range(2),repeat=4))
pot=np.array([float([Q(5),Q(13,4)][i]+(11*n+3*(b+d))*Q(1,8)) for i,n,b,d in labels])
mom=np.array([float([Q(4),Q(5,4)][i]+11*n*Q(1,4)) for i,n,b,d in labels])
a,b,c=[labels.index(z) for z in [(0,0,0,1),(1,1,1,1),(0,0,1,0)]]
assert all(pot[j]==43/8 and mom[j]==4 for j in [a,b,c])
S=np.eye(len(labels));S[:,[a,b,c]]=S[:,[b,c,a]]
T=10.
V=(2j*math.pi/(3*math.sqrt(3)*T))*(S-S.T)
for z in [pot,mom]:
    assert np.allclose(V@np.diag(z),np.diag(z)@V)
assert np.allclose(expm(-1j*T*V),S)
assert abs(np.linalg.eigvalsh(np.diag(pot)+V)[0]-min(pot))<1e-12
for n,j in [(1,b),(2,c),(3,a)]:
    psi=expm(-1j*n*T*(np.diag(pot)+V))[:,a]
    assert abs(abs(psi[j])-1)<1e-12 and abs(psi.conj()@V@psi)<1e-12
    print("step",n,"label",labels[j],"E",pot[j],"P",mom[j])
print("Fast mass 3. Motion pays 7/4. Slow mode 11/8. Battery 3/8. Restoring motion and field consumes donor.")

# General finite ladder on ANY increasing-radius massive shell above its critical point.
# Rung energy after subtracting c*p is g(p). Its inverse on the rising half is elementary.
def inverse(m,c,y):
    return (c*y+math.sqrt(max(0,y*y-m*m*(1-c*c))))/(1-c*c)

def ladder(L,prob):
    m=3.;c=.5;w=.075
    tmp=m*math.sqrt(1-c*c)
    P=np.array([inverse(m,c,tmp+j*w) for j in range(L+1)])
    E=np.sqrt(m*m+P*P)
    k=np.diff(P)
    assert np.all(k>0) and np.max(abs(np.diff(E)-c*k-w))<1e-11
    # Full body x (blank or one of L distinct output packet labels).
    # Charged battery co-occurs with each of the L packet labels.
    d=L+1
    H=np.diag((E[:,None]+np.r_[0.,c*k+w][None,:]).ravel())
    J=np.diag((P[:,None]+np.r_[0.,k][None,:]).ravel())
    U=np.eye(d*d)
    for j in range(1,d):
        i=j*d;t=(j-1)*d+j
        U[i,i]=U[t,t]=math.sqrt(1-prob)
        U[t,i]=math.sqrt(prob);U[i,t]=-math.sqrt(prob)
    assert np.allclose(U.T@U,np.eye(d*d))
    assert max(np.linalg.norm(U@z-z@U) for z in (H,J))<1e-10
    out=U[:,d::d].reshape(d,d,L)
    red=np.einsum('abj,cbj->ac',out,out)/L
    change=.5*np.abs(np.linalg.eigvalsh(red-np.diag(np.r_[0.,np.ones(L)/L]))).sum()
    chance=np.sum(out[:,1:,:]**2)/L
    assert abs(change-prob/L)<1e-12 and abs(chance-prob)<1e-12
    assert abs(E[-1]-E[0]-c*(P[-1]-P[0])-L*w)<1e-12
    return change
for L in [1,2,3,5,8,12]:
    vals=[ladder(L,p) for p in [.25,.8,1.]]
    print("rungs",L,"trace distances",*(("%.7f"%a) for a in vals))

# Independent LP. A finite directed graph with arbitrary self-loop failures.
# Normalize the successful flow to 1. Enforce marginal TV by positive part.
def optimum(n,edges):
    m=len(edges)
    D=np.zeros((n,m))
    for t,(i,j) in enumerate(edges):D[i,t]=1;D[j,t]=-1
    sol=linprog(np.r_[np.zeros(m),np.ones(n)],A_ub=np.c_[D,-np.eye(n)],b_ub=np.zeros(n),
                A_eq=np.r_[np.ones(m),np.zeros(n)][None,:],b_eq=[1.],method='highs')
    assert sol.success
    return sol.fun

rng=np.random.default_rng(1247)
strict=0
for rep in range(120):
    n=6+rep%10
    E=np.sort(rng.uniform(0,17,n));P=rng.uniform(-3,3,(n,2))
    w=rng.uniform(.5,2)
    A=E[:,None]-E[None,:]-.5*np.linalg.norm(P[:,None]-P[None,:],axis=2)
    edges=list(zip(*np.where(A>=w)))
    assert edges
    path=np.zeros(n,dtype=int)
    for i,j in edges:path[i]=max(path[i],1+path[j])
    L=max(path)
    assert L<=int(A.max()/w)
    assert abs(optimum(n,edges)-1/L)<1e-8
    strict+=int(L<int(A.max()/w))
print("120 finite menus. Longest path and LP agree. Endpoint bound strictly loose on",strict)
# The same point sets after a linear change of coordinates.
S=np.array([[2.,1.],[0.,.5]])
for _ in range(60):
    P=rng.normal(size=(12,2));V=rng.normal(size=(9,2))
    assert np.allclose(P@V.T,P@S.T@np.linalg.inv(S.T)@V.T)
print("60 pairing changes passed.")

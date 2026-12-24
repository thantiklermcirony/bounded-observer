"""Synthetic checks for the return theorem and the parity counterexample."""
import numpy as np
from itertools import product
from math import sqrt
rng=np.random.default_rng(10003)
def adj(a):return a.conj().T
def check(x,y):assert np.allclose(x,y,atol=2e-10,rtol=2e-10),(x,y)
a=np.array([2.,1.])/sqrt(5)
b=a[::-1]
def trial(k):
    L=rng.integers(2,6)
    charge=np.arange(L)
    matrices=[]
    shifts=[-1,0,1,-2]
    for t in shifts:
        pair=[]
        for u in [t,t+1]:
            M=rng.normal(size=(L,L))+1j*rng.normal(size=(L,L))
            pair.append(M*(charge[:,None]-charge[None,:]==u))
        matrices.append(pair)
    R=np.array(matrices)
    scale=1+np.linalg.norm(R)
    R=R/scale
    K=np.einsum('ab,ibjk->aijk',[a,b],R)
    F=np.array([sum(np.kron(C.conj(),C) for C in op) for op in K])
    radii=np.max(abs(np.linalg.eigvals(F)),axis=1)
    assert max(radii)<=4*min(radii)+1e-11
    for n in range(1,5):
        pw=np.trace(np.linalg.matrix_power(F,n),axis1=1,axis2=2)
        check(pw.imag,0)
        assert max(pw.real)<=4**n*min(pw.real)+1e-11
        if k<5:
            sums=np.zeros(2)
            for word in product(range(4),repeat=n):
                M=np.stack([np.eye(L),np.eye(L)])
                for index in word:M=K[:,index]@M
                T=np.trace(M,axis1=1,axis2=2)
                j=-sum(shifts[x] for x in word)
                if j<0 or j>n:check(T,0)
                else:check(T[1],T[0]*2.**(2*j-n))
                sums+=abs(T)**2
            check(sums,pw)
    for op,r in zip(K,radii):
        Z=rng.normal(size=(L,L))+1j*rng.normal(size=(L,L))
        rho=Z@adj(Z)+np.eye(L)
        rho=rho/rho.trace()
        S=sum(A@rho@adj(A) for A in op)
        p=S.trace().real
        d,V=np.linalg.eigh(rho)
        inv=(V/np.sqrt(d))@adj(V)
        delta=np.linalg.norm(inv@(S-p*rho)@inv,2)
        assert abs(p-r)<=delta+1e-12
for k in range(100):trial(k)
print('100 random shifted instruments, power traces to order four, relative errors and radii passed.')
print('1700 Kraus words checked against the exact shift count formula.')
for _ in range(200):
    u,v=rng.dirichlet(np.ones(6),size=2)
    p=(4*u+v)/5;q=(u+4*v)/5
    check((4*p-q)/3,u);check((4*q-p)/3,v)
    assert np.all(p<=4*q) and np.all(q<=4*p)
print('200 exact-return charge readers reconstructed as classical channels.')
X=np.array([[0.,1.],[1.,0.]])
# Parity-preserving lift of an ordinary qubit unitary.
r=np.ones(2)/sqrt(2)
def lift(U):
    V=np.block([[U[i,j]*np.linalg.matrix_power(X,i^j) for j in [0,1]] for i in [0,1]])
    P=np.diag([0,1,1,0]);Q=np.diag([0,1,1,2])
    check(V@adj(V),np.eye(4))
    check(P@V,V@P)
    assert np.linalg.norm(Q@V-V@Q)>1e-4
    out=[]
    for psi in (a,b):
        z=V@np.kron(psi,r)
        check(z,np.kron(U@psi,r))
        out.append((U@psi)[0]**2)
    return np.array(out)
check(lift(np.array([[1,-2],[2,1]])/sqrt(5)),[0,9/25])
print('Modular charge: one event has probabilities 0 and 9/25, reference unchanged.')
win=0
for s in [-1,1]:
    p=lift(np.array([[3,s],[-s,3]])/sqrt(10))
    for t,j in [(1,0),(-1,1)]:
        win+=.5*(1+.6*t*s)/2*((1+.6*t)/2*p[j]+(1-.6*t)/2*(1-p[j]))
check(win,.7304)
print('Modular charge, reused standard, rational delayed success %.6f'%win)

"""Relativistic packet diagnostics and finite-register counter controls."""
import numpy as np
from math import sqrt,cos,pi
from itertools import combinations
rng=np.random.default_rng(207)
def near(a,b,t=2e-9):
    assert np.max(np.abs(np.asarray(a)-b))<t
def energies(p):return np.sqrt(1+np.sum(p*p,axis=1))
def kin(p):
    u=energies(p)
    P=p.sum(axis=0)
    E=u.sum()
    M2=E**2-P@P
    A=E*u-p@P
    return (A@A)/M2
def gradient(p):
    u=energies(p)
    P=p.sum(axis=0)
    E=u.sum()
    v=p/u[:,None]
    B=E*v-P
    A=E*u-p@P
    M2=E**2-P@P
    return 2*((A@u)*v-A@p+A[:,None]*B-kin(p)*B)/M2
def boost(p,b):
    g=1/sqrt(1-b@b)
    return p+np.outer((g*g/(1+g))*(p@b)+g*energies(p),b)
tests=0
for n in range(2,8):
    for i in range(160):
        p=rng.normal(size=(n,3))
        v=p/energies(p)[:,None]
        a=rng.normal(size=3)
        near(kin(p),kin(boost(p,.81*a/np.linalg.norm(a))))
        d=rng.normal(size=p.shape)
        u=gradient(p)
        near((kin(p+1e-5*d)-kin(p-1e-5*d))/2e-5,np.sum(d*u),2.e-6)
        if n==3:
            W=sqrt(energies(p).sum()**2-p.sum(axis=0)@p.sum(axis=0))
            x=boost(p,-p.sum(axis=0)/energies(p).sum())
            z=(2/3)*np.sum(((3*energies(x)-W)/(W-3))**2)
            near(z,(6*kin(p)-2*W**2)/(W-3)**2)
            assert 0<=z<1
        for l,j in combinations(range(n),2):
            # Closest approach of any two linearized packet centers at L=1.
            c,e=v[l]-v[j],u[l]-u[j]
            radius=np.linalg.norm(e-(c@e)/(c@c)*c)
            if n==2:
                assert radius<1.e-10
            else:
                assert radius>1.e-9
                tests+=1
print("960 boosts and gradients. Two-body transverse displacement vanished in 160 controls.")
print(tests,"nonzero closest approaches on generic three- to seven-body samples.")
print("160 Dalitz identities checked.")
# At rest verify shell inequalities on early and late slices.
for trial in range(1000):
    n=2+trial%5
    q=rng.uniform(.02,.8)
    a=rng.normal(size=3)
    Q=q*a/np.linalg.norm(a)
    p=rng.normal(size=(n,3))
    p+=(Q-p.sum(axis=0))/n
    E,e=energies(p).sum(),sqrt(1+q*q)
    w=sqrt(E**2-q*q)
    gam=E/w
    delta=q/w*(E/e-1)
    r=min(delta/20,gam/5)
    for t in (gam-r,gam+r):
        pos=Q/w+(t-gam)*p/energies(p)[:,None]
        for s in (gam-r,gam+r):
            assert s*q/e-np.max(np.linalg.norm(pos,axis=1))>abs(s-t)+delta/2
    if n==2 and E+e<sqrt(2*w*w+1):
        for i in range(n):
            wrong=(energies(p)[i]+e)**2-np.linalg.norm(p[i]-Q)**2
            assert wrong<((E+e)**2-1)/2
print("1000 independent cluster configurations passed both time slices and crossed shells.")

# Finite independent packet cells with occupations 0,1,2. A missing excitation
# can survive after the r intended annihilations if the energy band is too wide.
C=np.diag([1.,sqrt(2)],-1)
T=np.eye(3)
def op(i):
    a=1
    for j in range(3):a=np.kron(a,C if i==j else T)
    return a
N=[op(j)@op(j).T for j in range(3)]
X=[2*A@np.linalg.inv(np.eye(27)+A@A) for A in N]
vac=np.eye(27)[0]
A=op(0)@op(1)
pair=A@vac
spill=op(2)@pair
E=X[0]@X[1]
near(pair@E@pair,1)
near(spill@E@spill,1)
near(A.T@spill,op(2)@vac)
for psi in np.eye(27):
    cost=sum(psi@m@psi for m in N)
    if abs(cost-2)<1e-9:near(A.T@psi,(pair@psi)*vac)
    assert psi@E@psi<=4*np.linalg.norm(A.T@psi)**2+1.e-12
print("Coincidence on the two-excitation band selects the pair.")
print("A third unmonitored excitation fakes the coincidence when the band is widened.")

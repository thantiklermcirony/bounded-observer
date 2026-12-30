"""Check the two-interaction comparison in the full basis, with rational endpoint tests."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
import numpy as np

def occ(i,x):
    return (x>>i)&1

g=1/sqrt(12)
a=[None,1.,0.,.5]
pieces={p:np.zeros((32,32)) for p in [(1,2),(2,3),(1,3)]}
for x in range(32):
    for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
        if occ(0,x)==occ(i,x):continue
        y=x^1^(1<<i)^16
        pieces[tuple(sorted((i,j)))][y,x]+=g*(1-a[i])*occ(j,x)
        pieces[tuple(sorted((i,k)))][y,x]+=g*a[i]*(1-occ(k,x))
for mat in pieces.values():
    assert np.array_equal(mat,mat.T)
    assert np.linalg.norm(mat,2)<=2*g
H=sum(pieces.values())
assert np.all(pieces[1,2]==0) and (9/8+3*g)/4<1
assert all(np.linalg.norm(A,2)<=1.5*g for A in pieces.values())
t0=pi/(2*g)
start=np.array([x for x in range(16) if x&1])
K=np.array([x.bit_count()-1 for x in start])
dgrid=np.concatenate([np.linspace(d-.125,d+.125,33) for d in (0,1)])
u=np.linspace(4/5,16/15,101)
errors=[]
for d in dgrid:
    l,V=np.linalg.eigh(H+np.diag([d*occ(0,x) for x in range(32)]))
    # amplitudes by final state, launch, time
    amps=np.einsum('ij,kj,jt->ikt',V,V[start],np.exp(-1j*l[:,None]*t0*u))
    assert abs(amps[[i for i in range(32) if occ(4,i)==occ(0,i)]]).max()<1e-11
    transfer=(abs(amps[16:])**2).sum(axis=0)
    row=[]
    for p in (.25,.5):
        obs=(p**K*(1-p)**(3-K))@transfer
        def T(s):
            r=sqrt(s+3*d*d)
            return s/r**2*np.sin(pi*u*r/2)**2
        theory=3*p*(1-p)**2*T(1)+((1-p)**3+p*p*(1-p))*T(1.25)
        assert abs(obs-theory).max()<1.e-11
        row.append(max((1-obs) if d<=.125 else obs))
    errors.append(row)
print(len(errors)*len(u)*2,'probabilities compared against the five-qubit Hamiltonian')
print('Worst sampled errors %.8f %.8f'%tuple(np.max(errors,axis=0)))
data=[(F(1),F(20,100),F(92,1000),F(55,100)),(F(5,4),F(106,1000),F(215,1000),F(50,100))]
for s,l,r,b in data:
    for u,err in ((F(4,5),l),(F(16,15),r)):
        assert (1-err)**2<=u*u*s
        assert u*u*(s+F(3,64))<=(1+err)**2
        assert (2-b)**2<=u*u*(s+F(147,64))
        assert u*u*(s+F(243,64))<=(2+b)**2
for p,goal in [(F(1,4),F(206,1000)),(F(1,2),F(443,1000))]:
    w=(3*p*(1-p)**2,(1-p)**3+p*p*(1-p))
    low=max(1-sum(v*row[0]/(row[0]+F(3,64))*(1-(row[j]*F(11,7))**2)
                    for v,row in zip(w,data)) for j in (1,2))
    high=sum(v*s/(s+F(147,64))*(b*F(11,7))**2 for v,(s,l,r,b) in zip(w,data))
    print('p',p,'low error <=',low,'high error <=',high,'worst %.9f'%max(low,high))
    assert max(low,high)<goal

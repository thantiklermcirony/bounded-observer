"""Check the five-qubit comparison in the full basis, with rational endpoint tests."""
from fractions import Fraction as F
from itertools import product
from math import pi, sqrt
import numpy as np

def occ(i,x):
    return (x>>i)&1

g=1/sqrt(12)
a=[None,.5,.5+1/(2*sqrt(2)),.5-1/(2*sqrt(2))]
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
assert (9/8+6*g)/4<1
t0=pi/(2*g)
start=np.array([x for x in range(16) if x&1])
K=np.array([x.bit_count()-1 for x in start])
dgrid=np.concatenate([np.linspace(d-.125,d+.125,33) for d in (0,1)])
u=np.linspace(6/7,8/7,101)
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
        frac=(1-p)**3+3*p*(1-p)**2+p*p*(1-p)
        rho=sqrt(1+3*d*d)
        assert abs(obs-frac/rho**2*np.sin(pi*u*rho/2)**2).max()<1e-11
        row.append(max((1-obs) if d<=.125 else obs))
    errors.append(row)
print(len(errors)*len(u)*2,'probabilities compared against the five-qubit Hamiltonian')
print('Worst sampled errors %.8f %.8f'%tuple(np.max(errors,axis=0)))
for n,m,offset,rad in [(64,67,1,F(17,100)),(211,307,2,F(51,100))]:
    assert (offset-rad)**2<=F(n,64)*F(6,7)**2
    assert (offset+rad)**2>=F(m,64)*F(8,7)**2
for frac,goal in [(F(57,64),F(22,100)),(F(5,8),F(45,100))]:
    low=1-frac*F(64,67)*(1-(F(17,100)*F(11,7))**2)
    high=F(64,211)*(F(51,100)*F(11,7))**2
    assert max(low,high)<goal
    print('Coupled fraction',frac,'low error <=',low,'high error <=',high)

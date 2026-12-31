"""Direct tests of the hidden timing sources. All data are generated."""
import numpy as np
from itertools import product
from math import pi, sqrt

def check(a,b):
    np.testing.assert_allclose(a,b,atol=3e-12,rtol=0)

for B in range(1,65):
    n=B+1
    z=np.exp(2j*pi*np.arange(n)/n)
    v=z[:,None]**np.arange(n)[None,:]/sqrt(n)
    check(v@v.conj().T,np.eye(n))
    check(v.conj().T@v,np.eye(n))
    assert np.linalg.matrix_rank(v[:-1])==B
print("64 minimum difference grids and their one-row deletions checked.")

def mix(x):
    return x.T@x.conj()/len(x)

for L in [5,7,11,13]:
    t=2*pi*np.arange(L)/L
    amp=np.array([.5,1/sqrt(2),.5])
    energy=np.arange(3)
    states=np.exp(1j*t[:,None]*energy)*amp
    single=mix(states)
    check(single,np.diag(amp**2))
    independent=np.kron(np.kron(single,single),single)
    phase=np.arange(27).reshape(3,3,3)
    one=phase[1,0,1]
    two=phase[0,2,0]
    x=np.zeros((27,27))
    x[one,two]=x[two,one]=1
    total=np.array([sum(i) for i in product(range(3),repeat=3)])
    check(total[:,None]*x,x*total)
    yes=(np.eye(27)+x)/2
    check(np.trace(yes@independent),.5)
    compare=np.kron(single,single)
    e=np.add.outer(energy,energy).ravel()
    for offset in [False,True]:
        rows=[]
        for j in range(L):
            for f in range(L if offset else 1):
                a,b,c=[states[(i*j+f)%L] for i in (1,2,3)]
                rows.append(np.kron(np.kron(a,b),c))
        model=mix(np.array(rows))
        check(np.trace(model),1)
        check(np.trace(yes@model),17/32)
        for axis in range(3):
            pair=np.trace(model.reshape([3]*6),axis1=axis,axis2=axis+3).reshape(9,9)
            check(pair*(e[:,None]==e),compare)
            if offset:check(pair,compare)
        if offset:
            check(model,model*((total[:,None]-total)%L==0))
            projected=model*(total[:,None]==total)
            if L==5:
                assert np.linalg.norm(model-projected)>.01
                print("L = 5 permits a difference of five across the triple. Extra whole-system averaging retains the signal.")
            else:
                check(model,projected)
            check(np.trace(yes@projected),17/32)
    print("L =",L,"all pair sectors match. All full pairs match after extra offset. Triple yes 0.50000 vs 0.53125.")

# Repeat the invariant pair calculation on blocks with degeneracies and unknown gaps.
cases=0
for a,b in [(1,1),(1,3),(4,7),(10,13)]:
    for K in (1,2,3):
        E=np.array([a*x+b*y for x,y in product(range(K+1),repeat=2)])
        L=2*K*(a+b)+1
        phases=np.exp(2j*pi*np.arange(L)[:,None]*E/L)/sqrt(len(E))
        pair=mix(np.array([np.kron(phases[i],phases[(2*i)%L]) for i in range(L)]))
        tot=np.add.outer(E,E).ravel()
        check(pair*(tot[:,None]==tot),np.kron(mix(phases),mix(phases)))
        cases+=1
print(cases,"two-gap examples with a common timing origin match independent timing on every invariant pair effect.")

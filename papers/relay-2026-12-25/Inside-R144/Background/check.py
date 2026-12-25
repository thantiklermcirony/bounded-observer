"""Changing only the initial location of a coherent excitation. Exact integer moments."""
from math import factorial
import numpy as np
from scipy.linalg import expm

def evolve(d,s,x):
    return [ (x[i-1] if i>0 else 0)+(x[i+1] if i<d else s*x[i]) for i in range(d+1) ]

def first(d,m):
    r=d-m
    a=b=[int(i==r) for i in range(d+1)]
    for order in range(1,d+m+2):
        a=evolve(d,1,a)
        b=evolve(d,-1,b)
        assert a[0]-b[0]==(2 if order==d+m+1 else 0)
    return order

def brute(d,m):
    # Independently build the full qubit hopping Hamiltonian with an interaction
    # that acts only on multiple excitations. n_j is the occupied projector.
    I=np.eye(2);X=I[::-1];Z=np.diag([1.,-1.]);Y=1j*X@Z
    n=(I-Z)/2
    def op(j,g):
        return np.kron(np.kron(np.eye(2**j),g),np.eye(2**(d-j)))
    H=sum(.5*(op(j,X)@op(j+1,X)+op(j,Y)@op(j+1,Y))
          +.4*op(j,n)@op(j+1,n) for j in range(d))
    vacuum=np.eye(2**(d+1))[:,0]
    psi=(vacuum+op(d-m,X)@vacuum)/np.sqrt(2)
    for s in (-1,1):
        h=H+s*op(d,n)
        h1=np.diag(np.ones(d),1)+np.diag(np.ones(d),-1)
        h1[d,d]=s
        for t in (.13,.42,1.5,3.2):
            v=expm(-1j*t*h)@psi
            a=expm(-1j*t*h1)[0,d-m]
            for M,want in ((X,a.real),(Y,a.imag)):
                assert abs(np.vdot(v,op(0,M)@v)-want)<1e-11

cases=0
for d in range(1,41):
    for m in range(d+1):
        first(d,m)
        cases+=1
        if d<=5:brute(d,m)
print(cases,'exact first differences. 20 full qubit preparations and both signs at four times passed.')
print('d=6   m    first order  first probability coefficient magnitude')
for m in range(7):
    k=first(6,m)
    print('%7d %3d    %2d          1/%d'%(6,m,k,factorial(k)))

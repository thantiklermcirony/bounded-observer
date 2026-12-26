"""Finite tensor-product checks of the correlation error bound in Records.
Random unitary translations in finite dimensions have no propagation cone.
"""
from itertools import product
from fractions import Fraction as F
from math import comb
import numpy as np
rng=np.random.default_rng(64)

def probe():
    a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    b=a+a.conj().T
    return b/np.linalg.norm(b,ord=2)

def move(a,t):
    phase=np.exp(1j*t*np.array([0.,1.,2.**.5]))
    return (phase[:,None]*a)*phase.conj()

def word(terms):
    z=np.eye(9)
    for a in terms:
        z=z@a
    return z[0,0]

def compare(indices,delta,changed):
    ops=[]
    for i in indices:
        slow=np.kron(move(s[i],times[i]),np.eye(3))
        t=times[i]*(1.75 if changed else 1)
        fast=np.kron(np.eye(3),move(b[i],t))
        ops.append((slow+delta*fast)/(1+delta))
    return word(ops)

def exact(k,d):
    return 2*sum(comb(k,j)*d**j for j in range(2,k+1))
assert exact(4,F(1))==22
count=0
for d in (F(1),F(1,10),F(1,100),F(1,10000)):
    for k in range(1,5):
        assert exact(k,d)<=22*d*d
    peak=0
    for trial in range(4):
        s=[probe() for _ in range(3)]
        b=[probe() for _ in range(3)]
        times=rng.uniform(-20,20,3)
        for k in range(1,5):
            for idx in product(range(3),repeat=k):
                a,c=compare(idx,float(d),True),compare(idx,float(d),False)
                assert abs(a-c)<=float(exact(k,d))+5e-15
                peak=max(peak,abs(a-c))
                count+=1
    print('delta %.4g   worst observed %.5g   bound %.5g'%(d,peak,22*d*d))
assert count==1920
print(count,'finite product comparisons. No speed estimate uses these matrices.')

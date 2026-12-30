"""Synthetic checks of real and real-product readings."""
from itertools import product
import numpy as np

rng = np.random.default_rng(413)
b = np.sqrt(2)-1
for size in [1,2,3,8,20]:
    for _ in range(500):
        u,v = rng.uniform(-1,1,(2,size))
        d = abs(np.outer(u,u)-np.outer(v,v)).max()
        dist = min(abs(u-v).max(), abs(u+v).max())
        assert dist**2 <= (1+np.sqrt(2))*d+1e-12
        assert dist*max(abs(u).max(),abs(v).max()) <= 2*d+1e-12
print("2500 vector pairs passed the uniform and anchor bounds.")
for c in [1.,.5,.1,.01,.0001]:
    A = np.exp(1j*np.arcsin(c*np.array([[1.,-b],[b,1.]])))
    B = A.copy()
    B[:,0] = B[:,0].conj()
    u,v = A.mean(axis=1),B.mean(axis=1)
    d = abs(np.outer(u,u).real-np.outer(v,v).real).max()
    assert abs(d-b*c*c) < 1e-13
    assert abs(min(abs(u.imag-v.imag).max(),abs(u.imag+v.imag).max())-c)<1e-13
    for p,q in product(range(-8,9),repeat=2):
        x,y = ((M[0]**p*M[1]**q).mean() for M in [A,B])
        assert abs(x.real-y.real) < 1e-12
print("Two unitary trace commands attained the bound at five scales.")
# An allocation count for conjugate characters of the cyclic group of order 7.
m = [1,2,3]
z = np.exp(2j*np.pi*np.outer(np.arange(1,4),np.arange(7))/7)
def record(x):
    assert abs(x.imag).max() < 1e-10
    return tuple(np.round(x.real.flatten(),9))
singles, pairs, full = set(), set(), set()
for h in product(*(range(k+1) for k in m)):
    w = np.array(h)@z+(np.array(m)-h)@z.conj()
    singles.add(record(w.real))
    pairs.add(record(np.outer(w,w).real))
    full.add(record(w.imag))
assert (len(singles),len(pairs),len(full)) == (1,12,24)
print("24 allocations gave one real table, 12 real-product tables and 24 complex tables.")

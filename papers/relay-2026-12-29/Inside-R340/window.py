"""Finite support and time-window checks."""
from fractions import Fraction
from math import factorial, prod, pi, sqrt
import numpy as np
from scipy.linalg import expm

ts=[Fraction(i,5) for i in range(4,12)]
def test(times):
    N=len(times)
    weights=[prod(t/(t-u) for t in times if t!=u) for u in times]
    for k in range(N):
        assert sum(w*t**k for w,t in zip(weights,times))==int(k==0)
    A=sum(map(abs,weights))
    R=prod(times)*2**N/factorial(N)
    eta=max(0.,float((1-R)/A))
    e=eta*eta/(2*(1+sqrt(1-eta*eta)))
    if times==ts:
        print(f"Width 2. Eight positive nodes, sum of absolute weights {A}, remainder {R} ({float(R):.8f}).")
        print(f"Guaranteed maximum balanced error at least {e:.8g}.")
        assert R<1 and e>0
    delta=(1-abs(np.sin(np.array(times,float))))/2
    z=np.sqrt(4*delta*(1-delta))
    assert np.dot(np.abs(np.array(weights,float)),z)+float(R)>=1-1e-10
test(ts)
for a in range(1,11):
    for n in range(2,11):
        test([Fraction(a+i,7) for i in range(n)])
print("91 interpolation checks with exact rational weights and a controlled-flip example.")

X=np.array([[0.,1.],[1.,0.]])
for m in range(1,7):
    n=2**m
    G=sum(np.kron(np.kron(np.eye(2**j),X),np.eye(n//2**(j+1))) for j in range(m))
    v=np.eye(n)[:,0]
    end=expm(-.5j*pi*G)@v
    assert abs(end[-1]-(-1j)**m)<1e-11
    for t in (0.,.7,1.72):
        assert abs((expm(-1j*t*G)@v)[0]-np.cos(t)**m)<1e-11
    for j in range(m+1):
        assert abs(end[0]-(0 if j<m else factorial(m)*(-1)**m))<1e-9
        end=-1j*G@end
    assert m*pi>=factorial(m)**(1/m)
print("One through six new readers, one term per blank. First nonzero witness derivative at writing equals the number of new readers in order.")

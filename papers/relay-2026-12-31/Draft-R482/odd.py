"""Selected algebraic and numerical checks for Odd.md."""
from fractions import Fraction as F
from itertools import permutations
from math import prod
import numpy as np

for a,b,c in [(2,F(33,100),F(87,1600)),(50,F(24,5),F(3,5)),
              (F(80,3),F(9,2),F(3,4))]:
    # min_{t>=0} a*t**3 - b*t + c > 0
    assert 27*a*c**2>4*b**3
assert F(3,4)**3*F(2,25)**2 > F(11,30)**6
assert (18-13*F(3,4))**2>64*F(3,4)
assert 2-6*F(2,10)-4*F(3,100)==F(17,25)
assert 2-6*F(3,14)-4*F(3,196)==F(32,49)>F(13,20)
print('Rational bounds and all three cubic minima passed')

def near(a,b):
    assert abs(a-b)<1e-9
def data(B,C):
    n=len(B)
    x,y,z=B,B.conj().T@C,C.conj().T
    w=[np.trace(t)/n for t in (x,y,z)]
    u=sum(abs(q)**2 for q in w)
    v=prod(w).real
    delta=1-u+2*v
    J=1-np.trace(x@z@y).real/n
    W=2*v+J/n**2
    U=2*u/3+(1+np.cos(np.pi/n))*(1-u/3)/n**2
    lo=(3+9/n**2)/4
    assert u+2*delta>lo-1e-9
    assert -1e-9<=U-W<= (1+(1+np.cos(np.pi/n))/n**2)*(1-lo/3)+1e-9
    return u,delta,W,U
rng=np.random.default_rng(4820333)
for n in (3,5,7,9,11,13,21,31):
    def sphere():
        return np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
    for _ in range(120):
        data(sphere(),sphere())
        row=np.exp(2j*np.pi*rng.random((n,2)))
        u,d,*_=data(*map(np.diag,row.T))
        if n==3:
            m=np.column_stack([np.ones(n),row])
            per=sum(prod(m[i,k] for i,k in enumerate(p)) for p in permutations(range(n)))
            near(9*u+abs(np.linalg.det(m))**2/2,9+abs(per)**2/2)
    X=np.roll(np.eye(n),n//2,axis=0)
    Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    u,d,w,U=data(Z,X)
    near(w,U)
    B=np.diag(np.exp(1j*np.pi/3*np.array([1,-1]*(n//2)+[1])))
    u,d,w,U=data(B,B.conj().T)
    near(u,(3+9/n**2)/4)
    near(d,0)
    err=(1+(1+np.cos(np.pi/n))/n**2)/16
    near((U-w)/(12*(1-n**-2)),err)
    print('D',n,'error',format(err,'.10f'))
print('1920 additional random triples and 120 permanent identities passed')


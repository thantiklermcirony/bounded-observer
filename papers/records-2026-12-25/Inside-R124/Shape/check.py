"""Independent calibration columns, Fourier instruments and exact dual witnesses."""
from itertools import combinations,product
import numpy as np
import sympy as s
from math import sqrt,log,sin,asin,sinh,asinh
hub=np.array([[0,4,4,1],[4,0,4,1],[4,4,0,1]])
ring=np.array([[min(abs(2*i-j),6-abs(2*i-j))**2 for j in range(6)] for i in range(3)])
def efficient(A):
    columns=set(map(tuple,A.T))
    return sorted([x for x in columns if not any(all(a<=b for a,b in zip(y,x)) and y!=x for y in columns)])
for i,j in combinations(range(3),2):
    assert efficient(hub[[i,j]])==efficient(ring[[i,j]])==[(0,4),(1,1),(4,0)]
print('All three labeled pairs have identical nondominated columns.')
def direct(cost,P):
    n=3
    F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    A=np.sqrt(P)
    assert np.min(P)>=0 and np.max(abs(P.sum(axis=1)-1))<1e-12
    for j in range(n):
        joint=F.conj().T@(A*F[:,j,None])
        assert abs(np.linalg.norm(joint)-1)<1e-12
        assert abs(np.linalg.norm(joint[j])**2-.99)<1e-12
    return np.sum(P*cost)/n
def certificate(c,L,B,price):
    for v in c.T:
        bound=L/3*sum(1/(B+int(u)) for u in v)
        assert s.simplify(1-bound)>=0
    assert s.simplify(L*s.Rational(99,100)-B-price)==0
S=s.Rational(99,100)
L=s.Rational(9,5)
B=s.Rational(4,5)
price=L*S-B
certificate(hub,L,B,price)
alpha=float((1-S)/(1-s.Rational(32,57)))
ph=np.column_stack((alpha*(np.ones((3,3))+35*np.eye(3))/38,np.ones(3)*(1-alpha)))
assert abs(direct(hub,ph)-float(price))<1e-13
print('Hub   perfect',s.Rational(1),'  at 99 percent',float(price))
a=(s.sqrt(S)+s.sqrt(2*(1-S)))/s.sqrt(3)
b=(s.sqrt(S)-s.sqrt((1-S)/2))/s.sqrt(3)
B=4*b/(a-b)
L=3*B*a/(a+2*b)
price=8*b**2
certificate(ring,L,B,price)
assert s.simplify(L*(2/(1+B)+1/(9+B))/3)<s.Rational(972,1000)
pr=np.zeros((3,6))
pr[:,::2]=float(b*b)+np.eye(3)*float(a*a-b*b)
assert abs(direct(ring,pr)-float(price))<1e-13
print('Ring  perfect',s.Rational(8,3),' at 99 percent %.10f'%float(price))
print('Ring tangent %.8f %.8f'%(float(L),float(B)))
allow=(9+float(L))*sqrt(log(200)/200000)
assert allow<.15
print('One-inequality sampling allowance %.7f'%allow)
for c in [hub,ring]:
    d=np.zeros((3,3))
    for i,j in product(range(3),repeat=2):d[i,j]=2*min(c[i]+c[j])
    assert np.array_equal(d,4*(1-np.eye(3)))
    f=d.sum()/18
    print('Three-arm perfect price minus quadratic prediction %.8f'%(min(c.mean(axis=0))-f))
for r in [.3,.1,.03,.01]:
    def estimate(f,g):return 12*(r*r-(2*g(sqrt(3)/2*f(r)))**2/3)/r**4
    sphere=estimate(sin,asin)
    hyper=estimate(sinh,asinh)
    print('radius %.3f  curvature diagnostic %.7f  %.7f'%(r,sphere,hyper))
    assert abs(sphere-1)<r*r and abs(hyper+1)<r*r
# Finite grid check of the variable-tag construction. All inputs have empty tags.
U=np.arange(5)
tags=[set(t) for j in range(5) for t in combinations(U,j)]
n=0
for k in range(1,6):
    for labels in combinations(U,k):
        for w in product([1,2,3],repeat=k):
            # A nonempty tag always attains its best base cost at the mean.
            # Empty tags can help at most one input, dominated by a singleton tag.
            penalty=min(sum(b for a,b in zip(labels,w) if a not in S) for S in tags)
            assert penalty==(0 if k<5 else min(w))
            n+=1
print(n,'weighted missing-tag checks')

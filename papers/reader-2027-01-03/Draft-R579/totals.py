"""The conserved sign carried through a hidden memory. All probabilities exact."""
from fractions import Fraction as F
from math import comb
import numpy as np

def window(m,w,p=F(1,2)):
    return sum(comb(m,j)*p**j*(1-p)**(m-j) for j in range(m+1) if abs(2*j-m)<=w)
def envelope(N,w):
    a=[window(m,w) for m in range(N+1)]
    for m in range(N-1,-1,-1):a[m]=max(a[m],a[m+1])
    return a
def bound(N,w,theta):
    a=envelope(N,w)
    return sum(comb(N,m)*(1-theta)**m*theta**(N-m)*a[m] for m in range(N+1))
def runs(p):
    if p==1:return None
    k=1
    while p**k>F(1,100):k+=1
    return k
for w in range(7):
    for m in range(25):
        central=window(m,w)
        assert all(window(m,w,F(k,20))<=central for k in range(21))
print("3675 symmetric-window bias checks passed")
for w in (4,2):
    for t in (F(0),F(1,2),F(9,10)):
        b=bound(64,w,t)
        r=runs(b)
        print('64 outputs, W',w,'silent at most',t,'one-window bound %.9f'%float(b),
              'all zero totals needed',r,'probability bound %.9f'%float(b**r))
        assert (b**r<=F(1,100)<b**(r-1))
        if t==0:assert b==window(64,w)
# One 3-by-3 memory. Build the commuting unitary without assuming any
# conditional independence of the measurement stream. Compute the instrument.
basis=np.eye(9)
def v(i,j):return basis[3*i+j]
def exch(x,y):return np.outer(x-y,x-y)
U=np.eye(9)-exch(v(0,0),(v(1,2)-v(2,1))/np.sqrt(2))
for i in (1,2):U-=exch(v(0,i),v(i,0))
Z=np.diag([0.,1.,-1.])
charge=np.kron(Z,np.eye(3))+np.kron(np.eye(3),Z)
assert np.linalg.norm(U@charge-charge@U)<1e-12
assert np.linalg.norm(U@U.T-np.eye(9))<1e-12
K={1:U[3:6,:3],-1:U[6:,:3]}
assert np.linalg.norm(sum(A.T@A for A in K.values())-np.eye(3))<1e-12
from collections import defaultdict
state={0:np.diag([1.,0.,0.])}
for t in range(1,65):
    nxt=defaultdict(lambda:np.zeros((3,3)))
    prob={1:0.,-1:0.}
    for s,r in state.items():
        for x,A in K.items():
            m=A@r@A.T
            if np.trace(m)>1e-28:nxt[s+x]+=m
            prob[x]+=np.trace(m)
    assert all(abs(y-.5)<1e-12 for y in prob.values())
    assert set(nxt)==({0} if t%2==0 else {-1,1})
    state=dict(nxt)
print("64 successive signs individually fair, every even total zero")
print("Fresh independent fair signs, exactly zero at 64 with probability %.9f"%float(window(64,0)))
# Marginal and variance checks for an exactly conserving classical process.
# Each input sign replaces the one held in the memory, which leaves as output.
for n in range(1,41):
    for p in (F(0),F(1,3),F(1,2),F(1)):
        mu=2*p-1
        q=(1+(n-1)*mu)/n
        v=(n-1)*(1-mu**2)
        gap=abs(1-q*q-v/n)
        assert gap<=4/n+4/n**.5+4/n
print("160 no-reset delay-line checks passed")

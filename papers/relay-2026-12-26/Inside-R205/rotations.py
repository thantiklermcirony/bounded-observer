"""Six rotations, central sign and weighted spin filters. Synthetic matrices only."""
from fractions import Fraction as F
from math import sqrt
from spin import sym
import numpy as np

# Integer polynomial rows in ascending power order.
def lin(a,b,r=1,s=1):
    return [r*(a[i] if i<len(a) else 0)+s*(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]
W=[[1],[0,1],[-6,0,1]]
P=[[2],[0,1]]
for n in range(2,51):
    P.append(lin([0]+P[-1],P[-2],1,-5))
    if n>=3:W.append(lin([0]+W[-1],W[-2],1,-5))
for n in range(1,51):
    row=W[n]
    for j in range(n-2,-1,-2):row=lin(row,W[j],1,-4)
    assert row==P[n] and sum(x*6**i for i,x in enumerate(row))==5**n+1
    cost=F(7*5**(n-1)-1,5**n+1)
    assert cost<F(7,5)
    if n in (1,4,8,12,16,20):
        print('length %2d walk %.10f signed %.10f absolute cost %.8f'%(
            n,(sqrt(5)/3)**n,2*5**(n/2)/(5**n+1),float(cost)))
print('Word formulas matched at lengths 1 through 50.')

z=np.array([1+2j,1-2j,1,1,1,1])/sqrt(5)
v=np.array([0,0,2,-2,2j,-2j])/sqrt(5)
S=[sym(n,z,v) for n in range(15)]
for n,g in enumerate(S):
    assert np.max(abs(g.conj().transpose(0,2,1)@g-np.eye(n+1)))<2e-11
    if n and not n%2:assert max(abs(np.linalg.eigvalsh(g.sum(axis=0))))<=2*sqrt(5)+1e-11

tests=0
for s in range(5):
    for t in range(11):
        # Labels are twice the spin. The center kills the odd parity tensor.
        A=sum(np.kron(a.conj(),b) for a,b in zip(S[s],S[t]))
        I=np.eye(len(A))
        a,b=2*I,A
        for n in range(1,13):
            D=b/(5**n+1) if (s+t)%2==0 else 0*I
            C=(s+1)*D[:t+1,:t+1]
            target=np.zeros_like(C)
            if s==t:target[0,0]=1
            beta=2*5**(n/2)/(5**n+1)
            assert np.linalg.norm(C-target,2)<=(s+1)*beta+1e-10
            tests+=1
            a,b=b,A@b-5*a
print('Component estimates verified on',tests,'finite tensor products and lengths.')

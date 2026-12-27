"""Exact energy and directional stress checks at the zero crossing."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb
from sympy import Matrix, symbols, diff, simplify
K=F(3,8)
def read(r,w,l,show=False):
    assert sum(w)==1 and len(r)==len(w)==len(l)
    D=[K/(1-t*t) for t in r]
    x=[1/(1+t) for t in r]
    m=sum(a*d*(1-t) for a,d,t in zip(w,D,r))/K
    E=sum(a*d*(1/t-1) for a,d,t in zip(w,D,r))/K
    y=sum(a*d*(1-t) for a,d,t in zip(l,D,r))/K
    J=(1-m)*((1-m)*E-m*m)
    assert J==sum(a*(1+1/t)*(b-m)**2 for a,b,t in zip(w,x,r))
    assert J>=0 and (J==0)==(len(set(D))==1)
    if J==0:
        assert K*m*m/(2*m-1)==D[0]
        assert y/m==sum(l)
    assert 2*(y-sum(l)*m)**2<=J
    for h in [F(1,16),F(1,8),F(1,4)]:
        assert 2*h*h*sum(a for a,v in zip(w,x) if abs(v-m)>=h)<=J
    if show:print("D",*[str(d) for d in D],"  m E y J",m,E,y,J)
    return m,E,y,J
read([F(1,2)],[F(1)],[F(1,2)],True)
read([F(1,4),F(3,4)],[F(1,2)]*2,[F(1,4)]*2,True)
N=0
for r in combinations_with_replacement([F(j,10) for j in range(1,10)],4):
    w=[F(1,10),F(2,10),F(3,10),F(4,10)]
    read(r,w,[v*F(j,4) for j,v in enumerate(w)])
    N+=1
assert N==comb(12,4)
print(N,"weighted tests passed (algebraic identities independent of rod tension).")
r=[F(i,8) for i in [1,2,4,6]]
mat=Matrix([[1]*4,[1/(1+t) for t in r],[1/(t*(1+t)) for t in r]])
vector=[F(str(v)) for v in mat.nullspace()[0]]
assert all(vector)
def rival(s):
    w=[F(1,4)+s*v/(8*max(map(abs,vector))) for v in vector]
    assert min(w)>0 and sum(u*K/(1-t*t)/2 for u,t in zip(w,r))<=F(1,2)
    print("Weights",*[str(a) for a in w])
    return read(r,w,[a/2 for a in w])
u=rival(-1)
assert u==rival(1)
print("Matched m E y J",*[str(a) for a in u])
a,v,w=symbols('a v w',real=True)
P=Matrix.diag(a*a,0)
Q=P-Matrix([v,w])*Matrix([[v,w]])
f=sum(i*i for i in P*Q-Q*P)
assert simplify(f-2*a**4*v*v*w*w)==0
assert diff(f,v,2).subs(v,0)==4*a**4*w*w
print("Hidden invariant and cross-polarization response confirmed.")

"""R175 metric curvature test. Three independent contractions, no PDE solver."""
from fractions import Fraction as Q
from itertools import product,combinations
from random import Random
rng=Random(175)
A=range(3)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))
def sample():
    return Q(rng.randrange(-8,9),rng.randrange(1,7))
def mat():
    return [[sample() for i in A] for j in A]
def vector():
    return [sample() for i in A]
def unit(n):
    return [int(n==i) for i in A]
def add(a,b,c=1):
    return [x+c*y for x,y in zip(a,b,strict=True)]
def form(p,q,x):
    return dot(x,x)*dot(p,q)-dot(p,x)*dot(q,x)
def curve(i,j):
    # h_ii = 1 - (x^j)^2. Return d_a Gamma^d_bc in normal coordinates.
    def dd(a,b,c,d):
        return -2*int(a==b==j and c==d==i)
    def dG(a,b,c,d):
        return Q(dd(a,b,c,d)+dd(a,c,b,d)-dd(a,d,b,c),2)
    return dG
def trial():
    # Any sum of squares of translational and rotational Killing fields
    # in the gradient variable solves the leading symmetrized test.
    L=mat()
    L=[[L[i][j]-L[j][i] for j in A] for i in A]
    a,p,x=vector(),vector(),vector()
    def X(k):
        return add(a,[dot(row,k) for row in L])
    def B(k,i,j):
        return X(k)[i]*X(k)[j]+dot(k,k)*int(i==j)-k[i]*k[j]
    def Y(k,p):
        return sum(p[i]*p[j]*B(k,i,j) for i,j in product(A,repeat=2))
    C={(i,j,l):Q(B(add(x,unit(l)),i,j)-B(add(x,unit(l),-1),i,j),2)
       for i,j,l in product(A,repeat=3)}
    assert all(v+C[j,l,i]+C[l,i,j]==0 for (i,j,l),v in C.items())
    t=sample()
    y=vector()
    def shifted(n):
        l=add(y,p,-t*n)
        return Y(add(x,y,Q(1,n)),l)
    assert 3*shifted(1)-3*shifted(2)+shifted(3)==Y(add(x,p,t),y)
    diffs=[]
    for i,j in combinations(A,2):
        dG=curve(i,j)
        # Keep third partial derivatives of the scalar fixed. Contract
        # covariant third derivatives computed directly from Christoffel data.
        direct=-sum(c*dG(s,r,l,d)*x[d] for (r,s,l),c in C.items() for d in A)
        comm=sum(c*(dG(l,s,r,d)-dG(s,l,r,d))*x[d] for (r,s,l),c in C.items() for d in A)/3
        target=(C[i,i,j]*x[j]+C[j,j,i]*x[i])/2
        assert direct==comm==target
        diffs.append(target)
    return diffs
trials=[trial() for _ in range(160)]
print('160 polynomial identities from three nearby lines. 480 plane contractions matched.')
print('Nonconstant plane triples in this sample:',sum(len(set(row))>1 for row in trials))
# One false correction and its relative sign under a fixed scalar curvature swap.
p=[0,0,1]
assert form(unit(2),unit(2),p)==0 and form(unit(0),unit(0),p)==1
row=[p[i]**2+p[j]**2 for i,j in combinations(A,2)]
assert row==[0,1,1]
print('B=|k|^2 I-kk^T at k=e3. Plane coefficients: 0 1 1. Swap 12 for 13 at fixed R: +1.')
print('PASS')

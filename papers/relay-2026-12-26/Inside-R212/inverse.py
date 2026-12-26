"""Synthetic five-field inverse problem. Rational arithmetic throughout."""
import sympy as s
import itertools as it
W=s.eye(5)
basis=[W[:,i] for i in range(5)]
zero=s.zeros(5,1)
B=s.Matrix([[1,1,0,0,1],[0,2,-1,0,0],[0,0,2,1,0],[0,0,0,1,1],[0,0,0,0,2]])
H=B.T*B+s.eye(5)
f=s.Rational(-7,3)
# A connection symmetric in its two inputs can be prescribed at this
# point by suitable first derivatives of the metric, via compatibility.
def gamma(a,b):
    return s.Matrix([a[i]*b[i]+a[(i+1)%5]*b[(i+2)%5]+b[(i+1)%5]*a[(i+2)%5] for i in range(5)])
def coeffs(args):
    return s.Matrix([s.Matrix.hstack(w,*args).det() for w in basis])
def even(g,args):
    a,b,c,d=args
    return -g(a,a)+g(b,b)+g(c,c)+g(d,d)
h=s.Matrix([1,0,3,1,-4])
def physical(*args):
    return h+even(gamma,args)+H.inv()*f*coeffs(args)
observed={}
def read(*args):
    key=tuple(map(tuple,args))
    if key not in observed:observed[key]=physical(*args)
    return observed[key]
force=read(zero,zero,zero,zero)
diag=[force-read(a,zero,zero,zero) for a in basis]
matrices=[s.diag(*[v[i] for v in diag]) for i in range(5)]
for i,j in it.combinations(range(5),2):
    pair=force-read(basis[i]+basis[j],zero,zero,zero)
    cross=(pair-diag[i]-diag[j])/2
    for k,r in enumerate(cross):matrices[k][i,j]=matrices[k][j,i]=r
def inferred(a,b):
    return s.Matrix([(a.T*m*b)[0] for m in matrices])
M=s.zeros(5)
for j in range(5):
    a=basis[:j]+basis[j+1:]
    M[:,j]=(-1)**j*(read(*a)-force-even(inferred,a))
assert len(observed)==21
assert M==M.T and (-M).is_positive_definite and H*M==f*W
rec=M.inv()/M.inv()[0,0]
assert rec==H/H[0,0]
print('21 vector settings. Signed matrix determinant', M.det())
print('Recovered H/H11',rec.tolist())
import random
rng=random.Random(212)
checks=set()
while len(checks)<32:
    a=[s.Matrix([rng.randrange(-6,7) for i in range(5)]) for j in range(4)]
    if s.Matrix.hstack(*a).rank()<4:continue
    checks.add(tuple(map(tuple,a)))
    assert force+even(inferred,a)+M*coeffs(a)==physical(*a)
    assert (physical(*a)-physical(-a[0],*a[1:]))/2==M*coeffs(a)
bad=M.copy()
bad[0,3]+=s.Rational(1,1000)
assert bad!=bad.T
print('32 distinct rank-four checks including time reversal. A 1/1000 entry change fails symmetry.')

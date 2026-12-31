"""R552 calibrated-reference and finite disjoint-slot checks, exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import prod,sqrt

# A loop is a pair of exponents of the order-four generator and the sign marker.
labels=list(product(range(4),range(2)))
def star(a): return (-a[0]%4,a[1])
def mul(a,b): return ((a[0]+b[0])%4,a[1]^b[1])
def bar(A): return tuple(map(star,A))
def value(A,branch):
    # normalized trace product, real part
    if branch and any(a%2 for a,b in A): return 0
    return [1,0,-1,0][sum(a+2*b for a,b in A)%4]
def r(A): return F(value(A,0)+value(A,1),2)
def V(A): return (r(A+A)+r(A+bar(A)))/2-r(A)**2
def cov(X,Y): return (r(X+Y)+r(X+bar(Y)))/2-r(X)*r(Y)

def direct(X,Y,m):
    bags=[X,bar(X),Y,bar(Y)]
    count=m*sum(map(len,bags))
    histories=[]
    offset=0
    for A in bags:
        for _ in range(m):
            histories.append(((0,0),)*offset+A+((0,0),)*(count-offset-len(A)))
            offset+=len(A)
    histories.append(((0,0),)*count)
    assert offset==count
    weights=[]
    for i,a in enumerate(histories):
        row=[]
        for j,b in enumerate(histories):
            # idle slots already have normalized trace one
            z=r(tuple(mul(star(s),t) for s,t in zip(a,b)))
            A=bags[i//m] if i<4*m else ()
            B=bags[j//m] if j<4*m else ()
            assert z==(r(bar(A)+B) if i!=j else F(1))
            row.append(z)
        weights.append(row)
    c=[F(1,2*m)]*(2*m)+[0]*(2*m)+[-r(X)]
    d=[0]*(2*m)+[F(1,2*m)]*(2*m)+[-r(Y)]
    def gram(v,w):
        return sum(v[i]*z*w[j] for i,row in enumerate(weights) for j,z in enumerate(row))
    assert gram(c,d)==cov(X,Y)
    for A,z in [(X,c),(Y,d)]:
        assert gram(z,z)==V(A)+(1-r(A+bar(A)))/(2*m)
    assert gram(c,d)**2<=gram(c,c)*gram(d,d)

A=((1,0),)
g=((0,1),)
bags=[()]+[(a,) for a in labels]+list(product(labels,repeat=2))
assert all(r(B+g)==-r(B) and r(bar(B))==r(B) for B in bags)
assert all(V((a,))==0 for a in labels)
assert V(A+A)==F(1,4)
assert all(cov(X,Y)**2<=V(X)*V(Y) for X in bags for Y in bags)
print(len(bags),"marker checks,",len(bags)**2,"covariance checks, pair gap",V(A+A))
cases=0
for X in [A,A+A,A+bar(A)]:
    for Y in [A,A+A,bar(A+A),g+A]:
        for m in (1,2,5):
            direct(X,Y,m)
            cases+=1
print("Explicit slot comparisons:",cases)
b=F(1,256)+8*F(1,2)**12
assert b*(1+b)<F(77,1000)**2
print("m=256 n=12 absolute upper bound %.8f"%sqrt(b*(1+b)))

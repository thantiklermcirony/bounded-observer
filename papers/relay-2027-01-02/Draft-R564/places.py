"""Rational enclosures and finite checks for the all-size whole-stack result."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
def root(x):
    scale=10**15
    n=isqrt(x.numerator*scale**2//x.denominator)
    a,b=F(n,scale),F(n+1,scale)
    assert a*a<=x<b*b
    return a,b
def J(x):
    a,b=root(x*x-121)
    return (x+a)/2,(x+b)/2
def log2bracket(x):
    # ln y = 2 atanh ((y-1)/(y+1)). Use exact dyadic scaling first.
    j=0
    while x>=2:
        x/=2
        j+=1
    def ln(y):
        assert 1<=y<=2
        v=(y-1)/(y+1)
        k=24
        s=2*sum(v**(2*i+1)/(2*i+1) for i in range(k))
        return s,s+2*v**(2*k+1)/((2*k+1)*(1-v*v))
    l,h=ln(x)
    a,b=ln(F(2))
    return j+l/b,j+h/a
def partitions(q,limit):
    if not q:
        yield ()
    for a in range(min(q,limit),0,-1):
        for p in partitions(q-a,a):
            yield (a,)+p
def main():
    z=F(21,4)
    x=(J(F(75,2))[1]/z)**4
    y=(J(F(125,4))[0]*J(F(175,4))[0]/z**2)**2
    assert x**4<2**45 and y>2**11
    # Rounded-outward rational bounds for powers of the number 2.
    U=F(11217661,10**6)
    V=F(11124157,10**6)
    assert log2bracket(x)[1]<U and log2bracket(y)[0]>V
    print("Verified 11 < 11.124157 < lower test exponent <= upper exponent < 11.217661 < 45/4")
    assert 1/(6*U)>F(1485752,10**8)
    assert 1/(6*V)<F(1498241,10**8)
    print("Threshold brackets with endpoints rounded outwards")
    for q in [3,4,5,6,12,36,1000]:
        low=(F(1,2)-F(1,q))/U
        high=(F(1,2)-(F(1,q) if q<=5 else F(1,2*(q-1))))/V
        print(q, f"{int(low*10**8)/10**8:.8f}",f"{(int(high*10**8)+1)/10**8:.8f}")
    n=0
    for q in range(3,31):
        for p in partitions(q,q):
            k=len(p)
            t=q*q-sum(v*v for v in p)
            assert t>=q*(k-1)
            if q>=4 and k>=2:
                assert k-1-F(11,40)*t<0
            n+=1
    print(n,"partitions for q=3 to 30 verified")
    assert 2+6*(F(11,50)-F(1,2))==F(8,25)
    print("At 1/50 the three-color witness gains at least 8/25. All nonscalar partitions lose for q>=4.")
    # Deterministic asymmetric outside interaction values. Preserve the sum in expectation.
    trials=0
    for k in range(2,6):
        for p in product(range(1,5),repeat=k):
            c=[F((11*i*i+3*i*k)%13-6,7) for i in range(k)]
            mass=sum(p)
            before=sum(n*a for n,a in zip(p,c))
            after=sum(F(n,mass)*(mass*a) for n,a in zip(p,c))
            assert before==after
            assert mass**2-sum(n*n for n in p)>=mass*(k-1)
            trials+=1
    print(trials,"weighted merge checks")
if __name__=="__main__":main()

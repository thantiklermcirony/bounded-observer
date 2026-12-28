"""Rational tests of a clock with one and two microscopic ticks."""
from fractions import Fraction as F
from math import isqrt


def param(q,c):
    # Real part and squared modulus of the observed complex multiplier.
    a=(1-q)*c+q*(2*c*c-1)
    mu=1-2*q*(1-q)*(1-c)
    assert mu-a*a==(1-q+2*q*c)**2*(1-c*c)
    return a,mu


def A(q):
    return (1+3*q)/(q*(1-q))


def B(q):
    return 1/(q*(1-q)**2)


def value(q,mu):
    return A(q)-(1-mu)*B(q)


def cosine(q,mu):
    return 1-(1-mu)/(2*q*(1-q))


def observe(q,c,p):
    # Return probabilities for two distinct phases with weights p,1-p.
    a,mu=param(q,c)
    r=[F(1),a]
    for _ in range(3):r.append(2*a*r[-1]-mu*r[-2])
    return [1-2*p*(1-p)*(1-t) for t in r]


def recover(s):
    a,b,c,d=[y-x for x,y in zip(s,s[1:])]
    if a==0:
        assert b==c==d==0
        return None
    det=a*c-b*b
    if not det:
        u=b/a
        assert c==b*u and d==c*u
        return u,u*u
    # c = 2u b - mu a, d = 2u c - mu b
    return (a*d-b*c)/(2*det),(b*d-c*c)/det


def fit(a,mu):
    if mu==1:return F(0),F(0)
    val=(2-2*a)/(1-mu)
    low,high=F(0),F(1,3)
    for _ in range(48):
        mid=(low+high)/2
        if value(mid,mu)>val:low=mid
        else:high=mid
    return low,high


def two(a,b):
    # Recover unordered candidates from the intercept and slope.
    u,mu=a
    v,nu=b
    s=((2-2*u)/(1-mu)-(2-2*v)/(1-nu))/(mu-nu)
    t=(2-2*u)/(1-mu)+(1-mu)*s
    D=4-12*(t/s-1)
    sqrtD=F(isqrt(D.numerator),isqrt(D.denominator))
    assert sqrtD**2==D
    return {q for q in ((2+sqrtD)/6,(2-sqrtD)/6) if 0<q<1 and B(q)==s}


def equiv(x,y):
    d=(A(x)-A(y))/(B(x)-B(y))
    mu=1-d
    u,v=cosine(x,mu),cosine(y,mu)
    assert -1<u<1 and -1<v<1 and u!=v
    assert param(x,u)==param(y,v)
    assert param(x,u)[0]**2<mu
    assert observe(x,u,F(1,3))==observe(y,v,F(1,3))
    # Real parts and squared moduli agree. Choose positive imaginary
    # parts for the two outputs. All four channel blocks then agree.
    return u,v,mu


if __name__=='__main__':
    N=0
    for j in range(13):
        q=F(j,36)
        for k in range(-8,9):
            c=F(k,8)
            for p in (F(1,2),F(1,7)):
                r=recover(observe(q,c,p))
                if c==1:
                    assert r is None
                    continue
                assert r==param(q,c)
                low,high=fit(*r)
                assert low<=q<=high and high-low<=F(1,2**48)
                if q:assert cosine(q,r[1])==c
                N+=1
    print(N,'two-phase data sets bracketed the right q within 2^-48')
    s=observe(F(1,4),F(3,5),F(1,2))
    print('Input, including launch:',*s)
    print('Recovered real part and squared modulus:',*recover(s))
    for j in range(1,100):
        q=F(j,100)
        assert two(param(q,F(1,5)),param(q,F(-3,5)))=={q}
    print('Two squared moduli identified all 99 interior percentages.')
    u,v,mu=equiv(F(3,10),F(3,8))
    print('Collision at 3/10 and 3/8. Cosines and squared modulus:',u,v,mu)
    for k in range(2,59):
        y=F(1,3)+F(1,10**k)
        x0=(1-y)/2
        x=x0-F(1,10**(3*k))
        u,v,mu=equiv(x,y)
        assert (1-2*x)**2<mu<1
        assert value(x,(1-2*x)**2)-value(y,(1-2*x)**2)==(1-y-2*x)**2*(y-x)/(x*y*(1-y)**2)
    print('57 distinct ambiguous pairs with y - 1/3 from 10^-2 through 10^-58.')

"""Positive power bounds using synthetic times. Rational arithmetic."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
if not __debug__: raise RuntimeError('Enable assertions')
S=10**12
N=8192
def root(n,d=1):
    j=isqrt(d*S*S//n)
    return F(j,S),F(j+1,S)
@lru_cache(None)
def ramp(v):
    c,d=v.numerator,v.denominator
    s=0
    for i in range(N+1):
        q=N+7*i
        p=8*i
        num=(q-p)**3*(q*q+3*p*q+6*p*p)
        den=d*q**5
        j=isqrt(S*S*den//(den+c*num))
        s+=j*(1 if i in (0,N) else 2)
    # c/d <=1/3, derivative bounds 7/9 and 40/9 from the ramp proof
    m=F(7*s,2*N*S)
    pad=F(3*7**3,12*N*N)
    return m-pad,m+F(7,S)+pad
assert F(3,4)*F(7,9)**2+F(20,9)<3

def reading(n,h):
    s=(1+n*h)/(5*(n+1))
    assert 0<s<=F(1,3)
    f=root(s.numerator+s.denominator,s.denominator)
    r=ramp(s)
    v=root(1+n)
    # Enclose OFF minus ON, allow measurement and inference errors
    lo=v[0]*(2-(f[1]+r[1])/4)
    hi=v[1]*(2-(f[0]+r[0])/4)
    pad=F(4,100000)
    return lo-pad,hi+pad

@lru_cache(None)
def power(x,k):
    # Return certified bounds for x^(k/10), 0 < x < 4.
    assert 0<x<4
    d=10**8
    a,b=0,100*d
    z=(d**10*x.numerator**k)//x.denominator**k
    while b-a>1:
        m=(a+b)//2
        if m**10<=z:a=m
        else:b=m
    assert a**10<=z<b**10
    return F(a,d),F(b,d)

def test(m,k=21,sub=128):
    # 2m equal intervals in [0,2]. h=1 is included.
    H=[F(i,m) for i in range(2*m+1)]
    A,a=reading(0,F(0))
    B=[reading(1,h) for h in H]
    C=[reading(2,h) for h in H]
    b=B[m][1]
    upper=power(b/A,19)[1]+power(b/C[m][0],19)[1]
    assert upper<2
    minimum=100
    for i,h in enumerate(H[:-1]):
        # Only used for candidate 0<r<=10/k<1.
        pad=C[i+1][1]/(m*(1+2*h))**2
        for j in range(sub):
            # Use the rising B chord at the left, C chord at right.
            lo=(B[i][0]*(sub-j)+B[i+1][0]*j)/sub
            hi=(C[i][1]*(sub-1-j)+C[i+1][1]*(j+1))/sub+pad
            assert B[i][0]<=B[i+1][0] and C[i][1]<=C[i+1][1]
            lower=power(lo/a,k)[0]+power(lo/hi,k)[0]
            minimum=min(minimum,lower)
    print('Grid',2*m+1,'p',k,'/ 10 lower',f'{float(minimum):.8f}',
          'p 19 / 10 upper at unity',f'{float(upper):.8f}')
    return minimum>2
results=[test(m) for m in (2,4,8,16,32)]
assert results==[False,False,False,False,True]
label_count=4+65*2
tests=label_count*46*2
assert 200000*F('.0135')**2/2>18 and 2*tests*1000 < F('2.7')**18
print('r bracket 10/21 to 10/19, 134 configurations, at most',tests*200000,'binary trials')

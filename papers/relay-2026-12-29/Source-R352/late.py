"""Exact arithmetic for the source test, including a finite preparation budget."""
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import Counter
if not __debug__:raise RuntimeError('Run with assertions.')

def tail(p,N,m):
    # Evaluate the shorter integer sum when useful.
    a=p.numerator
    b=p.denominator-a
    terms=range(m,N+1) if 2*m>N else range(m)
    t=sum(comb(N,j)*a**j*b**(N-j) for j in terms)
    y=F(t,p.denominator**N)
    return y if 2*m>N else 1-y

def score(params,cutoff):
    s=[F(1)]
    for p in params:
        s=[(1-p)*x+p*y for x,y in zip(s+[0],[0]+s)]
    return sum(s[cutoff:])

def spectrum(n,d,c,N,h):
    p,q=(1+c)/(2*n),(1-c)/(2*n)
    n0=d-2*n
    t=Counter()
    for a in range(N+1):
        for b in range(N-a+1):
            ways=comb(N,a)*comb(N-a,b)*n**(a+b)*n0**(N-a-b)
            if ways:t[score([p]*a+[q]*b,h)]+=ways
    assert sum(t.values())==d**N
    return t

def top(t,D,K):
    used=0
    y=F(0)
    for v in sorted(t,reverse=True):
        take=min(K*t[v],D-used)
        used+=take
        y+=take*v
    assert used==D
    return y/D

def main():
    N=2400
    cut=530
    for c in (F(0),F(1,2),F(3,5),F(1)):
        print('c = %s | largest pass probability %.10g'%(c,tail((1+c)/8,N,cut)))
    assert tail(F(1,5),N,cut)<F(1,100)
    assert tail(F(1,4),N,cut)>F(99,100)
    count=0
    for n,d in ((1,2),(1,3),(2,4),(2,5)):
        for c in (F(0),F(3,5),F(1)):
            for r in range(1,5):
                h=r//2+1
                rates=[(1+c)/(2*n)]*n+[(1-c)/(2*n)]*n+[F(0)]*(d-2*n)
                a=spectrum(n,d,c,r,h)
                b=Counter(score(row,h) for row in product(rates,repeat=r))
                assert a==b
                assert top(a,d**r,1)==tail(F(1,d),r,h)
                assert top(a,d**r,d**r)==tail(max(rates),r,h)
                count+=1
    print(count,'exact spectral distributions matched direct enumeration.')
    n,d,c,N,h=2,4,F(3,5),8,3
    a=spectrum(n,d,c,N,h)
    for K in (1,2,6,26,256):
        p=top(a,d**N,K)
        print('8 attempts, 3 or more hits, K=%3d: %.8f'%(K,p))
main()

# Propagate the earlier 110 private questions through late selection.
from math import sqrt
def floor(err,null):
    t=sqrt(err)
    de=2*t;al=sqrt(2)*de;a=1-3*de
    r=sqrt(.47)-sqrt(2)*t
    gap=(sqrt(2-2*de)-2*sqrt(1-2*r*r/(1+de))-al*sqrt(2/(1-de)))*sqrt((1-de)/(1+de))
    assert gap>0 and a>0 and r>0
    beta=al*(4/gap+2)
    z=al*(1+2/sqrt(a))*(6/gap+1)
    overlap=max(0,8*(float(null)-t)/(1+3*de)-1)
    assert overlap<=1
    extra=sqrt((1-overlap**2)*(1+3*de))
    return overlap, max(0,1-(z+extra)**2-3*(beta+de)**2/a)
for error in [1e-5,1e-6,1e-7,1e-8]:
    overlap,p=floor(error,F(1,5))
    print('private error %g | span overlap %.8f | transfer floor %.8f'%(error,overlap,p))

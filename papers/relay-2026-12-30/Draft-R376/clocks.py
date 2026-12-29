"""Exact arithmetic for the R376 clock comparison. Python 3, no packages."""
from fractions import Fraction as F
from math import factorial as fact
from itertools import product
from random import Random

assert __debug__

# Complex pairs over the rationals
def mul(z, w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c

def power(z,n):
    y=(F(1),F(0))
    for _ in range(n):
        y=mul(y,z)
    return y

def mean(terms):
    pairs=list(terms)
    return tuple(sum(p*z[j] for p,z in pairs) for j in (0,1))

def exp_cf(r,w):
    return r*r/(r*r+w*w),r*w/(r*r+w*w)

def mode(law,w,m):
    return mean((prob,exp_cf(rate,w)) for rate,prob in total_rate(law,m))

def total_rate(law,m):
    z={F(0):F(1)}
    for _ in range(m):
        tmp={}
        for v,b in z.items():
            for r,p in law:
                tmp[v+r]=tmp.get(v+r,F(0))+p*b
        z=tmp
    return z.items()

def polyprod(u,v):
    z=[F(0)]*(len(u)+len(v)-1)
    for i,a in enumerate(u):
        for j,b in enumerate(v):
            z[i+j]+=a*b
    return z

# Survival of a mixture of k-stage Erlang waits is exp(-r t) times
# the weighted Taylor polynomials of exp(r t) up to degree k-1.
# Multiply survivals to race, then use the integral of the survival.
def erlang_race(r,weights,m):
    p=[sum(weights[j:])*r**j/fact(j) for j in range(len(weights))]
    h=[F(1)]
    for _ in range(m):
        h=polyprod(h,p)
    z=exp_cf(r*m,F(1))
    inv=(z[0]/(r*m),z[1]/(r*m))
    re,im=mean((c*fact(k),power(inv,k+1)) for k,c in enumerate(h))
    return 1-im,re

def counterfeit():
    r=F(3,2)
    weights=[F(17,24),F(1,9),F(13,72)]
    assert sum(weights)==1 and all(v>0 for v in weights)
    ideal=exp_cf(F(1),F(1))
    single=mean((p,power(exp_cf(r,F(1)),k)) for k,p in enumerate(weights,1))
    assert single==erlang_race(r,weights,1)==ideal
    print('One clock: both transforms (real,imag)',*[str(x) for x in single])
    for j in range(1,101):
        assert power(single,j)==power(ideal,j)
    print('Ordinary waits, all powers j=1..100 identical')
    for m in [2,3]:
        z=erlang_race(r,weights,m)
        for j in [1,2]:
            p=(1+power(exp_cf(F(m),F(1)),j)[0])/2
            g=(1+power(z,j)[0])/2
            print('race',m,'rounds',j,'same sign ideal',p,'rival',g,
                  'gap',format(float(p-g),'.9f'))
    assert erlang_race(r,weights,2)[0] != F(4,5)

def spectrum():
    rng=Random(1742)
    def draw(n,zero):
        a=[rng.randint(1,15) for _ in range(n)]
        return [(F(rng.randint(0 if zero else 1,13),rng.randint(1,9)),
                 F(t,sum(a))) for t in a]
    runs=0
    for _ in range(60):
        law=draw(3,False)
        spec=draw(2,True)
        def data(m,j):
            return sum(p*power(mode(law,w,m),j)[0] for w,p in spec)
        a,b=data(1,1),data(1,2)
        gap=2+4*(b-a)
        spread=sum(p*q*((r-s)/(r+s))**2 for r,p in law for s,q in law)
        scale=sum(p*t*(r-w)**2/(r*r+w*w) for r,p in law for w,t in spec)
        rem=F(0)
        for w,t in spec:
            x=sum(p*(r*r-w*w)/(r*r+w*w) for r,p in law)
            rem+=t*x*x
            for (r,p),(s,q) in product(law,repeat=2):
                rem+=t*p*q*4*r*s*(r*s-w*w)**2/((r+s)**2*(r*r+w*w)*(s*s+w*w))
        assert gap==spread+rem and gap>=scale and gap>=(2*a-1)**2
        for m in [1,2,3]:
            for j in [1,2,4]:
                target=power(exp_cf(F(m),F(1)),j)[0]
                error=abs(data(m,j)-target)
                assert error**2<=F(j*j*m*m,1+m*m)*gap
                assert error<=j*F(m,1+m*m)*abs(2*a-1)+(F(5*j,2)+F(j*(j-1),2))*gap
                runs+=1
    print('60 exact rational spectra, 540 race predictions, both bounds passed:',runs)

def discrete():
    q=F(1,2)
    def flip(p):
        return (1-p)/(1+p)
    def compare(q,h):
        r,s=flip(q),flip(h)
        c=r*s
        x=(r-c)/(s-r)
        tie=(1-2*q+h)/(1-h)
        t=(1-tie)/(1+tie)
        assert h==x*t and q==t*(1+x)/(1+t)
        print('q',q,'joint failure',h,'r,s,c',r,s,c,'apparent',x,'tie',tie)
    compare(q,q*q)
    compare(q,F(1,5))
    compare(q,F(1,3))
    for p,k in product([F(1,3),F(1,2),F(3,4)],[F(1,4),F(2,3)]):
        for m in range(1,26):
            z=p**m
            h=k*z/(1-(1-k)*z)
            assert flip(h)==(1-z)/(1-z*(1-2*k))
    print('150 exact comparisons of the hidden shared-failure construction passed')

if __name__=='__main__':
    counterfeit()
    spectrum()
    discrete()

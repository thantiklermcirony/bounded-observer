"""Fixed-horizon analytic design for the noisy ring. No simulation."""
from fractions import Fraction as F
from math import exp
from functools import lru_cache

scale=10**24


def ceildiv(a,b):
    return -(-a//b)


@lru_cache(maxsize=None)
def exp_upper(z):
    """Integer upper bound for scale*exp(z), via -log(1-x) >= x."""
    assert isinstance(z,F) and z<16384
    y=(1-z/16384)**(-16384)
    return ceildiv(scale*y.numerator,y.denominator)


def design(n,s,t):
    # Under any reversible reference, use tilt s/(1+s).
    log_null=-n*s*s/(2*(1+s))
    null=F(exp_upper(log_null),scale)
    # Stationary first post-mark site, and honest/wrong sign from it.
    row={}
    for x in range(4):
        for i in range(2):
            row[x,-1,i]=scale*(9 if i==x//2 else 1)//40
    assert sum(row.values())==scale
    # Integer transfer on (site, penultimate bit, last bit). Every term
    # has denominator 100*scale. Round each aggregated state upward.
    def edges(x,h,i):
        q=F(1,2) if h<0 else F(881 if h==0 else 369,1250)
        for y in ((x+1)%4,(x-1)%4):
            for j in range(2):
                a=9 if y==(x+1)%4 else 1
                b=9 if j==y//2 else 1
                score=int(i!=j)-2*(q-j)**2
                yield (y,i,j), a*b*exp_upper(t*(s-score))
    table={(x,h,i):list(edges(x,h,i)) for x in range(4)
           for h in (-1,0,1) for i in range(2)}
    for _ in range(n):
        z={}
        for state,p in row.items():
            for dst,rat in table[state]:
                z[dst]=z.get(dst,0)+p*rat
        row={k:ceildiv(v,100*scale) for k,v in z.items()}
    miss=F(sum(row.values()),scale)
    assert float(null)>=exp(float(log_null)) or float(log_null)<-100
    return null,miss


if __name__=="__main__":
    assert __debug__
    for n,s,t in [(2000,F(3,50),F(1,16)),(4000,F(1,20),F(1,12)),
                  (8000,F(1,20),F(1,12)),(8000,F(3,100),F(1,10))]:
        null,miss=design(n,s,t)
        print("n=%d  s=%s  tilt=%s"%(n,s,t))
        print("  upper numerators / 10^24, false positive and miss:",
              int(null*scale),int(miss*scale))
        print("  decimal display %.8g %.8g"%(float(null),float(miss)))
        if n==8000 and s==F(1,20):
            assert null<F(1,1000)
    print("Upper bounds computed with integer and rational arithmetic.")
    print("Alternative is the specified noisy four-site model only.")

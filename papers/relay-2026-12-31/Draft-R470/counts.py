"""Exact binomial comparison using conservative null probabilities."""
from fractions import Fraction as F
from math import comb
def accept(n,p):
    return sum(comb(n,j)*(1-p)**j*p**(n-j) for j in range(4))
for name,n,N,d,c,p0,e in [
 ("three",600,6,1,F(94281,100000),F(98103,100000),F(1,1000)),
 ("four",4000,27,2,F(92388,100000),F(99719,100000),F(2,10000))]:
    if name=="three":
        assert c*c>F(8,9)
    else:
        assert 4*c*c-2>0 and (4*c*c-2)**2>2
    cap=(1-(1-c)/(N*d))**2
    assert cap<p0
    false=accept(n,p0+e)
    power=accept(n,1-e)
    assert false<F(1,100) and power>F(99,100)
    print("%s  %d launches, allow 3 misses"%(name,n))
    print("conservative cap %.5f  response error %.4f"%(float(p0),float(e)))
    print("false acceptance <= %.10f  power >= %.10f"%(float(false)+1e-10,float(power)-1e-10))
    print("exact comparisons with 0.01 and 0.99 passed")

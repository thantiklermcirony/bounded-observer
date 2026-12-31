"""Probability guarantees and fixed count tails. Synthetic hypotheses only."""
from fractions import Fraction as F
from math import exp,log10
from scipy.stats import binom

target,boxes=33792,196608
ideal=F(77,160)
bias=F(1,1000)
mid=(ideal+F(1,2))/2
limit=int(mid*target)
assert mid*target!=limit
gap=(1-2*ideal)/4-bias
bound=exp(-2*target*float(gap)**2)
low=F(7,32)-bias
shortlog=-2*boxes*float(low-F(target,boxes))**2*log10(exp(1))
print('accepted trials',target,'boxes',boxes,'reject if matches <=',limit)
print('gap after bias',gap,'Hoeffding upper',round(bound,9))
print('shortage log10 upper',round(shortlog,5))
assert bound+10**shortlog<0.01
for desc,p in [('null',F(1,2)),('null - bias',F(1,2)-bias),
               ('alternative',ideal),('alternative + bias',ideal+bias)]:
    fn=binom.cdf if desc.startswith('null') else binom.sf
    print(desc,'conditional error',format(fn(limit,target,float(p)),'.9g'))
# One-sided score test, conditioned on a fresh triple from the 303 example
n=9000000
print('ternary triples',n,'two ideal one-sided bounds',
      format(exp(-2*n*(1/606)**2/1.5**2),'.8g'))
assert exp(-2*n*(1/606)**2/1.5**2)<0.01

# All six recorded. A fixed count comparison requiring no selection.
positive=1-F(15*3**6+5**6,16*4**6)
two=F(15*(15*3**4+5**4),16*4**6)
mu=two-F(2,5)*positive
print('all-six P(nonzero)',positive,'P(two)',two,'mean',mu,'= %.9f'%float(mu))
n=300
cut=F(9,100)
for desc,distance in [('null',cut-bias),('alternative',mu-cut-bias)]:
    err=exp(-2*n*float(distance)**2)
    assert distance>0 and err<.01
    print('300 boxes',desc,'bound %.8f'%err)

# Exact tail under the proposed alternative and selected fixed biases under the null.
from math import comb
from collections import defaultdict
def count(n,A,B):
    # integer weights for 0, two, and other positive counts
    D=A.denominator*B.denominator
    ai,bi=int(A*D),int(B*D)
    w={0:D-ai-bi,3:ai,-2:bi}
    law={0:1}
    for j in range(n):
        nxt=defaultdict(int)
        for s,v in law.items():
            for k,c in w.items():
                nxt[s+k]+=v*c
        law=nxt
    assert sum(law.values())==D**n
    return F(sum(v for s,v in law.items() if s>=135),D**n)
alt=1-count(n,two,positive-two)
print('ideal alternative miss %.9g'%float(alt))
for p in [F(1,10),F(1,4),F(1,3),F(1,2)]:
    two=comb(6,2)*p**2*(1-p)**4
    plus=1-(1-p)**6
    error=count(n,two,plus-two)
    print('fixed p',p,'exact false alarm rounded %.9g'%float(error))

"""Binomial cutoffs via exact integer probabilities. No fitted data."""
from math import comb, log, ceil
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions.")
def cdf(n,k,p):
    a,b=p.numerator,p.denominator
    return Q(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k+1)),b**n)

def cutoff(n,p0,p1):
    a,b=p0.numerator,p0.denominator
    prob,total,bound=(b-a)**n,0,b**n
    k=-1
    while 20*(total+prob)<=bound:
        k+=1
        total+=prob
        prob=prob*(n-k)*a//((k+1)*(b-a))
    alpha=cdf(n,k,p0)
    miss=1-cdf(n,k,p1)
    assert alpha==Q(total,bound) and alpha<=Q(1,20)<cdf(n,k+1,p0)
    assert miss<=Q(1,20)
    print(n,k,round(float(alpha),8),round(float(miss),8))
print("Trials, reject at or below, null risk, miss at stated alternative")
cutoff(17,Q(1,6),Q(0))
cutoff(1600,Q(13,24),Q(1,2))
cutoff(1000,Q(9,16),Q(65,128))
# One optional, simultaneous fixed-context characterization.
# All self trials plus. Four one-sided and seven two-sided tails.
nself=ceil(log(.05/18)/log(.999))
npair=ceil(2*log(18/.05)/.005**2)
ntri=ceil(2*log(18/.05)/.010**2)
assert .999**nself<=.05/18
print("Simultaneous self/pair/triple budgets",nself,npair,ntri)
print("Total trials",4*nself+6*npair+ntri)

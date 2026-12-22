"""A finite violation of the product-operation bound, assuming the specified apparatus."""
from math import comb,sqrt
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Enable assertions')

def peak(n):
    k=(n+1)//3
    return F(comb(n,k)*2**(n-k),3**n)
def fail(n,p):
    assert n>0 and n%2
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range((n+1)//2,n+1))
def bounds(n,err):
    miss=peak(n)
    dist2=1-(1-miss)**2
    x=dist2+err
    y=8/9-sqrt(dist2)-float(err)
    return float(x),y
# The stationary cut permits separate operations, private workspaces, common classical
# randomness and a constant channel. An eleven-use binary link replaces the one message.
e=fail(11,F(1,10))
assert e==F(29570608,10**11)
print('11 independent binary uses   majority error',e,'= %.11f'%e)
for n in [1000,5000,10000,30000,50000]:
    x,y=bounds(n,e)
    print('spares',n,'reference loss <= %.7f   shifted loss >= %.7f   difference y-34x >= %.7f'%(x,y,y-34*x))
m=peak(30000)
assert m<F(1,200)
assert e<F(3,10000)
assert (1-(1-m)**2)<F(1,100)
assert F(8,9)-F(1,10)-e>F(78,100)>F(103,10000)*34
# Optional statistical decision. Both arms have the same number of independent runs.
# The null obeys y <= 34*x. Split at x0 to give a uniform one-sided error bound.
from scipy.stats import binom
N=4000
a,b=60,2800
x0=.019
# Reject if X <= 60 and Y >= 2800. Exact tails up to floating arithmetic.
fpa=binom.cdf(a,N,x0)
fpb=binom.sf(b-1,N,34*x0)
miss=binom.sf(a,N,.0103)+binom.cdf(b-1,N,.78)
print('independent trials per arm',N,'flag if reference failures <=',a,'and shifted failures >=',b)
print('split null at',x0,'tails %.6g %.6g  worst <= %.6g'%(fpa,fpb,max(fpa,fpb)))
print('specified link miss upper bound %.6g'%miss)
assert max(fpa,fpb)<.05 and miss<.01
print('All finite comparisons passed. These are model probabilities.')

"""Exact discrete design, a conservative calibration check and a matrix control."""
from fractions import Fraction as F
from math import comb,log,sqrt,ceil
from decimal import Decimal,getcontext
import numpy as np
from scipy.stats import binom
getcontext().prec=50

def chance(n):
    return F(1,n*n)
def tail(lo,hi,N,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(N,k)*a**k*(b-a)**(N-k) for k in range(lo,hi+1)),b**N)

# Find the first feasible N on these simple count thresholds. Validate
# the selected design by exact tails. No optimality inference is required.
for N in range(2,1801):
    high=int(binom.ppf(.975,N,1/9))+1
    low=int(binom.ppf(.025,N,1/9))-1
    if binom.cdf(high-1,N,.25)<.05 and binom.sf(low,N,1/16)<.05:
        break
errors=[tail(0,high-1,N,chance(2)),
        tail(0,low,N,chance(3))+tail(high,N,N,chance(3)),
        tail(low+1,N,N,chance(4))]
assert max(errors)<F(1,20)
print('Ideal three-way count design. N=%d, choose 2 at >=%d, 4 at <=%d, otherwise 3.'%(N,high,low))
for n,x in enumerate(errors,2):
    print('n=%d  wrong %.9f (exact rational check)'%(n,float(x)))

# C, Y, F are independent trials at a common fixed setting. Each input
# may move its actual mean by d. Familywise error uses three intervals.
d=F(1,1000)
contrast=F(4,5)
sep=chance(3)-chance(4)
limit=contrast*sep/4-d
M=ceil(log(120)/(2*float(limit)**2))+1
t=Decimal(limit.numerator)/Decimal(limit.denominator)
assert Decimal(6)*(-Decimal(2)*M*t*t).exp()<Decimal('.05')
print('robust launches per setting',M,'total',3*M)
e=sqrt(log(120)/(2*M))
print('epsilon %.9f  delta %.9f  two-sided separation %.9f'%(e,float(d),4*(e+float(d))))
for f,y,c in [(0.03,.83,.119),(.03,.83,.15),(.03,.83,.23),(.03,.83,.18)]:
    feasible=[n for n in (2,3,4) if abs(c-(f+(y-f)/n**2))<=2*(e+float(d))]
    print('illustrative rates %.3f %.3f %.3f candidates'%(f,y,c),feasible)

# Two physically different ways to measure a pair. B includes arbitrary
# external correlations. Test the projected state, not only its probability.
rng=np.random.default_rng(21865)
for n in (2,3,4,6):
    a=np.eye(n)/np.sqrt(n)
    B=rng.normal(size=(n,7,3))+1j*rng.normal(size=(n,7,3))
    B/=np.linalg.norm(B)
    C=np.einsum('izx,jk->ijkzx',B,a)
    Y=np.einsum('ij,ijkzx->kzx',a.conj(),C)
    np.testing.assert_allclose(Y,B/n,atol=1e-14)
    orig=np.einsum('ij,ij->',a.conj(),a)
    np.testing.assert_allclose([abs(orig)**2,np.linalg.norm(Y)**2],[1.,1/n**2])
    print('n=%d original %.8f crossed %.8f'%(n,abs(orig)**2,np.linalg.norm(Y)**2))

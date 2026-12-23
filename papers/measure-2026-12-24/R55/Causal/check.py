"""Short-gate signalling test and a schedule with room for a causal exchange."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError('Enable assertions')
# From Arrival/check.py: increment 2/(2n+1), p/Rc, exponent bound 21.
# Repeat the disk and Cauchy bounds with a narrower read-out cube.
n=10000
p=64
R=400000
M=10**13
d=Q(39,2000000)
a=Q(17,10**6)
L=Q(1,5)
rho=Q(32,M)*(Q(7,4)*(n*p+p+1)+R)
u=Q(32*R,M)
assert u*u/(1-u*u)<rho/100
assert Q(32*R,3)*Q(101,100)*rho < 21
f=(Q(2,2*n+1)+Q(p,R))/(6*a/L)
tail2=3*(2*n*p+1)*(3**21*f**p)**2
eps=Q(4,10**6)
assert tail2<eps**2
# max d(conformal)/dz = 1/9 for v>=1.
time=Q(1,900000)
gap=d-a-time/2
assert gap>time
assert 3*a*a < (Q(5,10**5)-d-time/2)**2
print('Tail norm, upper',float(eps))
print('Light reach at most, nearest final cube point at least',float(time),float(gap))
# Bound for the direct spatial SWAP alone. Unsuccessful effects include misses.
# The measurement in the receiver region is a binary effect with a random fallback.
# More conservatively count every miss as failure.
err=Q(22,7)*eps
assert (eps+err)**2 < Q(3,10**10)
print('Direct gate failure below',float((eps+err)**2))
# Two-slot model with loading, the field starts in the reference vacuum.
# Load field 5*142*r, gate-drive price 4pi*W*D/sqrtA. Other quadratic terms
# bounded by the corresponding complete-budget entries. All coherent amplitudes zero.
extra=Q(5*142,10**12)+4*Q(22,7)*Q(59,4000)*6*10**9/10**30+Q(1,10**14)
assert extra<Q(1,10**9)
assert (eps+err+extra)**2<Q(3,10**10)
print('Coupled failure below',float((eps+err+extra)**2))
# Longer gate. Both start and end relative to nominal passage, in conformal time.
half=Q(7,10000)
rad=Q(1,1600)
wide=Q(6,10000)
assert 2*half<Q(1,400)
assert 2*half>2*rad
assert Q(25,32)*half+Q(434,10**7)<wide<rad
assert half*Q(95,100)>rad
assert 2*half*9>Q(1,10**5)
# Time to the allowed window boundaries from Arrival/results.txt, even on the longest leg.
for early,late in [('.006082365','.04079263'),('.00161661','.0362802')]:
    assert min(Q(early),Q(late)-Q('.03465'))>half
print('Extended schedule, comoving reach',float(2*half),'maximal port diameter',float(2*rad))
print('Longer masks cover nominal packets at every gate time.')

# A midpoint test of any claimed microscopic law on the longer schedule.
# For 1<=v<13 the conformal rate is >=1/225, so w_z<=225*2*half.
short=225*2*half/200/9
x=Q(4,10000)
assert x-Q(1,40000)-short/2>short
assert x+Q('0.0000434')+short/2<wide
s=Q(199,400)
assert 140*(s*(1-s))**3>2
# The area fraction is >1/100. sin(pi*x/2)>=x on 0..1.
tail=Q('8e-17')
error=tail*Q(22,7)+extra
bias=Q(1,10000)*(1-tail**2)-2*error
assert bias>Q('0.00009999')
print('Central subinterval light reach at most',float(short))
print('Partial-transfer probability difference above 0.00009999')

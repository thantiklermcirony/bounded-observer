"""A hidden stride on the 121-tick cycle. Exact integer and rational checks."""
from math import factorial,gcd,isqrt
from fractions import Fraction as R
if not __debug__:raise RuntimeError("Assertions needed.")
n=60
M=2*n+1
for s in range(M):
    if gcd(s,M)==1:
        bins=[s*k%M for k in range(-n,n+1)]
        assert len(set(bins))==M
        assert -2*bins[-1]%M==s
        assert 2*bins[-1]%M==s*2*n%M
    else:
        assert all(gcd(s*k%M,M)!=1 for k in range(-n,n+1))
print("All 121 strides checked. 110 permutations and 11 shorter cycles.")
# Bias and fluctuation budgets for the orientation stage.
s=R(".004")
other=R(".0009")
assert s+other<R(".00515445")
assert R(".018")+s+other<R(".04")<R(".06425870")-s-other
v=R(".21")
assert R(".20191930")+other<v
trials=450000
power=trials*s*s/(2*v+4*s/3)
assert power>16
def exp_lower(n):
    return sum(R(n**j,factorial(j)) for j in range(65))
a=480/exp_lower(16)
b=12/exp_lower(8)
assert a<R(".000055") and a+b<R(".004081")
print("450000 extra branch trials. Orientation error probability below 0.000055.")
print("3250000 trials including the decision. Combined bound below 0.004081.")
print("Conditional on the grid, preparation, reader and systematic error assumptions.")
# Verify positivity of the hybrid construction without trigonometric rounding.
terms=[(1,-6204620,1704797),(2,-5928668,2032663),
       (58,-2470368,-4242370),(60,145215322,30792316)]
d=R(188280799,10**9)
amplitudes=[R(1+isqrt(a*a+b*b),10**9) for _,a,b in terms]
W=sum(amplitudes)
extra=sum(amplitudes[:-1])
assert d-W-extra>R(".004") and 1-d-3*(W+extra)>R(".26")
print("Both hybrid marker weights positive. Conditional source models only.")

"""R343. A four-launch experiment to localize the entanglement witness.
Standard library only. Run python -B locate.py with assertions enabled.
"""
from fractions import Fraction as R
from math import comb
if not __debug__:raise RuntimeError("Assertions required.")
# Outward limits from depth.py, verified separately from the R341 rows.
t=R(".06541990")
b=R(".20191930")/2
assert 0<b/2<t<b
low=R(".001264")
high=R(".004279")
assert (b-t)**2<low<high<t*t
print("PPT preparation requires P above 0.004279.")
print("PPT yes effect requires P below 0.001264.")

def below(n,k,p):
    a,d=p.numerator,p.denominator
    return R(sum(comb(n,i)*a**i*(d-a)**(n-i) for i in range(k)),d**n)

n,k=12000,30
bias=R(".0002")
err_low=1-below(n,k,low+bias)
err_high=below(n,k,high-bias)
assert 0<err_low<R(".004268")
assert 0<err_high<R(".001428")
print("12000 independent identical groups, four fresh launches per group.")
print("Under PPT yes effect, chance of at least 30 successes below 0.004268.")
print("Under PPT preparation, chance of fewer than 30 below 0.001428.")
print("Conditional design only. Maximum group-rate bias 0.0002. No new trials.")

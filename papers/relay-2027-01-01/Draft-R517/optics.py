"""Arithmetic recheck of the optical comparison discussed in Sources.md.
Source: Rodari et al., https://arxiv.org/pdf/2410.15883#page=17 Table S6.
Values are rounded central values, not independent data for this protocol.
"""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Assertions required.")
# p_B minus p_FB, in thousandths, computed from each row in printed order.
diff=[889-154,883-174,845-191,831-218,812-206,819-213,839-198,869-166,894-157]
values=[1-F(3*d,2000) for d in diff]
assert sum(z<0 for z in values)==4 and min(values)==-F(211,2000)
assert min(values)>-F(1,8)
print("Ideal conversion of nine published rows:", *[f"{float(z):+.4f}" for z in values])
w=F(264+277+315,1000)-2*values[0]
assert w==F(1061,1000)
print("First-row combination with separate pair estimates: w =",w)
print("Implied antisymmetric weight",(1-w)/6,"is negative. Do not treat the central values as one exact table.")

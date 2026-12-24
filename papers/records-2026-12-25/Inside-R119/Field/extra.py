"""A further binary digit. Exact integer certificates for 90 percent."""
from math import log2
from fractions import Fraction as F
assert 2*F(4,5)**2-1==F(7,25)
assert 1-F(7,25)**2==F(24,25)**2
for m,D in ((4,9),(8,71),(12,565),(16,4518)):
    # m*(log2 5 - 448/285) + log2 50 - 49/50*log2 49.
    t=2850
    A=5**(m*t)*50**t
    B=2**(448*m*(t//285))*49**(49*(t//50))
    assert B*(D-1)**t<A<B*D**t
    bits=m*(log2(5)-448/285)+log2(50)-49/50*log2(49)
    print('90 percent, %2d settings, %.8f bits, at least %d levels'%(m,bits,D))
print('Each rounding checked by exact integer comparison.')

"""Rational bounds for Echo.md. No imported measurement data."""
from fractions import Fraction as Q
from math import factorial

pi_hi = Q(22,7)
L = 1000
b = Q(1,10000)
sigma = Q(1,10**7)
assert 173**2 < 30000 < 174**2 and 30000*b == 3
assert 105*2**4 < 42**2
r = Q(1,2)
q = 1 - 2*r/(1+r*r)
assert q == Q(1,5)
assert Q('0.0894')**2 < q**3
pulse = pi_hi*(3*42*b/8+Q(1,L))
packet = 3*pi_hi*(174+sigma)*sigma+3*L*pi_hi*sigma**2/2
assert pulse < Q('0.0081') and packet < Q('0.00017')
assert Q('0.0894')-pulse-packet > Q('0.08')
print("Trial probability",q**3)
print("Pulse error < 0.0081, packet amplitude error < 0.00017")
print("Certified central margins, joint > 0.0813 amplitude, free = 0")
n = 900
for error in [Q(0),Q(1,1000)]:
    free = Q('0.00017')+error
    joint = Q('0.08')-error
    x = n*joint**2
    miss = 1/sum(x**k/factorial(k) for k in range(25))
    false = n*free**2
    if not error:
        assert false < Q('0.000027') and miss < Q('0.0032')
    else:
        assert false < Q('0.0013') and miss < Q('0.0037')
    print("Additional norm allowance %s, %d uses" % (error,n))
    print("  union and Taylor bounds (rounded): %.9f, %.9f" % (false,miss))
print("PASS. Independent resets and stated controls assumed.")

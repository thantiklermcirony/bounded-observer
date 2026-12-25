"""Check the arithmetic of Meter.md with rational overestimates."""
from fractions import Fraction as Q

a, sig, r = Q(1,10**45), Q(1,10**15), Q(89,100)
n = 1025
sq3low, sq3high, piup = Q(1732,1000), Q(1733,1000), Q(22,7)
assert sq3low**2 < 3 < sq3high**2
first, second = piup/(sq3low*sig), piup**2/(sq3low*sig**2)
assert 10*31*16*sq3high+12 < 9000
assert Q(31,33)**2 < r
leak = Q(1,10**19)
assert (3*10*Q(2*31*2050,4))**2*r**n < leak**2
assert 10*r**n/(1-r) < leak**2
eps = Q(4,10**11)
assert 2*a*first+3*a*second/2+4*(sig+a)*9000+2*leak < eps
end = 10*(2*2048+1)
ceiling = 1400000
assert 33*end+18 < ceiling
tail = 10*r**n*((4*n+1)/(1-r)+4*r/(1-r)**2+end/(1-r))
sys = Q(4,10**6)
assert 2*end*eps+ceiling*eps**2+tail < sys
std = 2*10**15
assert first/(1-a*first)+2*ceiling < std
stat = Q(1,10**5)
risk = 3*std**2/(10**43*stat**2)
assert risk == Q(12,1000)
floor = Q(5,10000)
assert (sys+stat)/(floor-sys-stat) < Q(3,100)
# Lower bound the three ideal finite mean debits with sqrt(9/8) < 1.061
# and sqrt(33) < 5.745. The plateau duration is 1/10.
for q in (Q(1,32),Q(257,64),Q(8)):
    low = Q(0)
    for b,k,d in [(Q(1,8),2,Q(1061,1000)),(Q(32),1,Q(5745,1000))]:
        assert d**2 > 1+b
        low += k**3/((1+b)*d*(q+1/b)**2)
    assert low*Q(74,75)*(q-1)**2/400 > Q(1,1000) > floor+stat+sys
print("Uniform state error < 4e-11. Track debit error < 4e-6.")
print("At 1e43 trials per setting, joint error probability <= 0.012.")
print("All three example means above 0.001. Abstain below or at 0.0005.")
print("PASS. Rational resource bounds. No actual trials.")

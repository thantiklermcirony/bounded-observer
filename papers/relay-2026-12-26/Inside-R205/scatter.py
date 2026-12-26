"""Finite scattering bounds and normalized rapidity contrast. No hardware data."""
from fractions import Fraction as F
from math import cosh
import numpy as np

# Certified endpoints by rational lower and geometric upper bounds on cosh.
def cosh_interval(x):
    u = F(1)
    s = u
    for k in range(1, 10):
        u *= x*x/((2*k-1)*(2*k))
        s += u
    r = x*x/(19*20)
    return s, s + u*r/(1-r)

assert 2/cosh_interval(F(4,5))[1] > F(149,100)
assert 2/cosh_interval(F(2,5))[0] < F(186,100)
print("Factorizing model, rigorous contrast between 1.49 and 1.86 per unit norm.")
print("Analytic endpoints %.8f %.8f" % (2/cosh(.8), 2/cosh(.4)))

# The supports are disjoint, so one ordered patch computes the symmetric
# normalized expectation exactly after the two exchanged terms are combined.
def example(n):
    a = ((np.arange(n) + .5) * 2 / n) - 1
    rapidity = .3 + .1*a
    weight = np.exp(-2/(1-a*a))
    weight /= weight.sum()
    pair = np.outer(weight,weight)
    diff = rapidity[:,None] + rapidity[None,:]
    p = np.sinh(diff)
    phase = (p-1j)/(p+1j)
    assert np.max(np.abs((abs(phase)**2-1)*pair)) < 2.e-15
    assert np.max(np.abs(abs(phase-1)-2/np.cosh(diff))) < 2.e-15
    direct = np.sum(abs(phase-1)**2 * pair)
    overlap = np.sum(phase*pair)
    assert abs(direct-(2-2*overlap.real)) < 1.e-13
    return np.sqrt(direct)

a,b = (example(n) for n in (256,512))
assert abs(a-b) < 1.e-12 and 2/cosh(.8) < b < 2/cosh(.4)
print("Normalized contrast with smooth packets %.8f, free 0." % b)
print("Both asymptotic momentum distributions unchanged.")

# Dimension-independent upper powers for d=1,2,3, after nine integrations.
for d in (1,2,3):
    assert d-9 <= -6 and F(d,2)-9 <= -6
assert -6+F(3,2)==-F(9,2)
assert 2/(F(9,2)-1)==F(4,7)
assert -6+2*F(3,2)==-3

# Illustrative positive error budgets. These are not estimates of a field model.
count = 0
for Kd,Ke,Kg,L0,eta in [(7,2,1,2,1),(28,100,20,7,3),(3,0,2,1,0)]:
    B = F(4,7)*Kd+Ke+Kg
    C = 4*(B/L0)**2+eta
    alpha = F(1,100)
    T0 = 1
    while C/T0**5/(1-F(1,32)) > alpha:
        T0 *= 2
    acc = F(0)
    for j in range(18):
        T = T0 * 2**j
        n = T**7
        L = L0*T**3
        beta = B/T**3
        bias = F(eta,T**12)
        q = (2*beta/L)**2+bias
        assert n*q == C/T**5
        acc += n*q
        assert acc <= C/T0**5/(1-F(1,32)) <= alpha
        for D in (F(1,10), F(1,2), F(3,2)):
            if 2*beta<=D/2 and bias<=D**2/(8*L**2):
                assert n*((D-2*beta)**2/L**2-bias) >= D**2*T/(8*L0**2)
                count += 1
    print("Synthetic dyadic start %d, total false-positive bound %.8f" %
          (T0, float(C/T0**5/(1-F(1,32)))))
print("Verified %d admissible signal bounds with exact rational arithmetic." % count)

"""Exact Gaussian integer operations at quarter periods, using binary64 complex
arithmetic only on small integers. No trigonometric evaluation is used."""
from itertools import product
from collections import Counter
from fractions import Fraction
import numpy as np

bits = list(product(range(2), repeat=2))
eye = np.eye(4, dtype=complex)
swap = np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
walsh = np.array([[(-1)**(a*c+b*d) for c,d in bits] for a,b in bits])
def freq(vary):
    return [[b+(c+a*d if vary else a+c*d) for c,d in bits] for a,b in bits]

def signs(vary,t):
    m = freq(vary)
    w = (walsh * np.array([[1j ** ((z*t)%4) for z in row] for row in m])) @ walsh.T
    assert np.array_equal(w @ w.conj().T, 16*eye)
    a = np.kron(w,w.conj().T) @ swap
    assert np.array_equal(a@a, 256*np.eye(16))
    assert np.array_equal(a,a.conj().T)
    return a

def prob(a,b):
    # a,b have denominator 16. Independent check sums all sign histories.
    m = (a@b@a@b).trace()
    assert m.imag==0 and m.real.is_integer()
    overlap = Fraction(int(m.real),16**5)
    totals = {1:0,-1:0}
    for word in product([-1,1],repeat=4):
        state = np.eye(16)
        for s,M in zip(word,[a,b,a,b]):
            state = (16*np.eye(16)+s*M) @ state
        # Each product has norm at most 32^4. Total squared norm
        # over all histories <= 16 * 32^8 = 2^44 exactly.
        v = np.vdot(state,state)
        assert v.imag==0 and v.real.is_integer()
        totals[np.prod(word)] += int(v.real)
    assert sum(totals.values()) == 16*32**8
    p = Fraction(totals[-1],16*32**8)
    assert p == (1-overlap)/4
    totals3 = {1:0,-1:0}
    for u,v,w in product([-1,1],repeat=3):
        state = (16*np.eye(16)+w*a)@(16*np.eye(16)+v*b)@(16*np.eye(16)+u*a)
        val = np.vdot(state,state)
        assert val.imag==0 and val.real.is_integer()
        totals3[u*w] += int(val.real)
    assert sum(totals3.values()) == 16*32**6
    assert Fraction(totals3[-1],16*32**6) == p
    return p

hist = [Counter(q for row in freq(v) for q in row) for v in (False,True)]
assert hist[0]==hist[1]
print("Common frequency multiplicities", sorted(hist[0].items()))
for v in (False,True):
    ans = [prob(signs(v,s),signs(v,s+2)) for s in [0,1]]
    print("varying" if v else "fixed", "P(outer mismatch) = P(negative four-sign product), start 0 and pi/2", *ans)
    assert ans == [Fraction(1,4),0 if v else Fraction(1,4)]
for t,s in product(range(4),repeat=2):
    assert (signs(0,t)@signs(0,s)).trace() == (signs(1,t)@signs(1,s)).trace()
print("Checked all 8 and 16 histories per setting and all quarter-period pairs.")

# Counterexample to selection of the spectrum by replay alone.
def half_period(spectrum):
    return Fraction(sum((-1)**e for e in spectrum)**2,16)
a,b=half_period((0,1,2,3)),half_period((0,1,2,4))
assert (a,b)==(0,Fraction(1,4))
print("Two fixed replayable laws, half-period sign correlations",a,b)

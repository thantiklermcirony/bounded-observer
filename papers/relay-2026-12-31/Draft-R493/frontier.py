"""Exact rational checks of the score and inverse cost, plus both gap envelopes."""
from fractions import Fraction as F
from math import sqrt
from device import cut,optimal
def peak(k,t):
    v=2*t-t*t
    if t>=1 or v>=k/2:return k/4
    return v*(1-v/k)
def inverse(score):
    # For D=2score-1 the smaller root obeys 1-2h=sqrt(3/5+(2/5)sqrt(1-5D²)).
    D=2*score-1
    if D>Dmax+1e-14:raise ValueError('unattainable')
    if score==.5+Dmax/2:return cut
    return (1-sqrt(.6+.4*sqrt(max(0,1-5*D*D))))/2
Dmax=1/sqrt(5)
p=(5-sqrt(5))/10
q=1-p
for j in range(10001):
    t=F(j,5000)
    best=peak(F(4,5),t)
    alternate=F(9,16)*peak(F(1),t*F(4,3))
    assert alternate<=best<=F(1,5)
    assert abs((2*optimal(float(t)/2)-1)**2-float(best))<2.e-14
    for weight in (p,q):
        u=min(float(t)/weight,1-1/sqrt(2))
        v=2*u-u*u
        assert weight**2*v*(1-v)<=float(alternate)+2.e-14
    score=.5+Dmax*j/20000
    assert abs(optimal(inverse(score))-score)<1e-10
print("10001 rational budget comparisons and 10001 score inversions passed.")
print("accuracy     least average return distance")
for score in [.50,.51,.55,.60,.65,.7,.72,.5+Dmax/2,.75]:
    try: print("%.9f   %.9f"%(score,inverse(score)))
    except ValueError: print("%.9f   impossible with one qubit"%score)

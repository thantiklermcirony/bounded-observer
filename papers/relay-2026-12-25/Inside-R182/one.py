"""Exact bounds for One.md in the stated oscillator model."""
from fractions import Fraction as Q
from math import factorial

pi = Q(22,7)   # strict upper bound
def qlow(x):
    r = Q("0.4472")-pi*(Q(42,80000)+x/2)
    assert r > 0
    return r*r

assert Q("0.4472")**2 < Q(1,5)
for x,bound in [(Q(1,8),"0.06"),(Q("0.004"),"0.19"),(Q(0),"0.198")]:
    assert qlow(x) > Q(bound)
    print("x <=",x,"excitation probability >",bound)
assert Q("0.198")**2*Q("0.19") > Q("0.0074") > Q("0.086")**2
assert Q("0.325")**2 > Q(27,256)
assert (Q("0.325")+Q(3,8)*Q(5,4))*4 < Q("3.2")
s = Q(1,10**7)
packet = 3*Q("3.15")*(174+s)*s + 3*10000*s*s/2
assert packet < Q("0.00017")
err = Q("0.0013")
assert Q("1.6")*Q("0.0005")+Q("0.325")*Q("0.001")+packet < err
assert (Q("0.086")-err)**2 > Q("0.0071")
assert 900*err**2 < Q("0.0016")
x = 900*Q("0.0071")
assert 1/sum(x**i/factorial(i) for i in range(25)) < Q("0.0017")
print("900 trials: false alarm < 0.0016, miss < 0.0017")
z1,z2,z3 = Q(1,2),Q(1,4),Q(3,4)
def probs(points):
    w=Q(1,100*len(points))
    assert sum(w/(Q("0.19")*z) for z in points) < 1
    a,c,d = sum(w for z in points),sum(w*4*(1-z) for z in points),sum(w*(3-4*z)**2 for z in points)
    mean = sum(points)/len(points)
    var = sum((z-mean)**2 for z in points)/len(points)
    assert a*d-(c-a)**2 == 16*a*a*var
    print("Signals",a,c,d,"gap",a*d-(c-a)**2)
    return a,c,d
assert probs([z1])==(Q(1,100),Q(2,100),Q(1,100))
assert probs([z2,z3])==(Q(1,100),Q(2,100),Q(2,100))
assert (Q("0.1")+err)**2 < Q("0.0103")
assert Q("0.1414")**2 < Q("0.02") and (Q("0.1414")-err)**2 > Q("0.0196")
print("Third-wait ceilings and floors checked. Model only.")

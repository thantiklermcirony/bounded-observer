"""R466. Rational proof of the two-setting binomial design, no random draws."""
from fractions import Fraction as Q
from math import factorial, comb
from decimal import Decimal, getcontext

def atan_inv(n,k):
    return sum(Q((-1)**j,n**(2*j+1)*(2*j+1)) for j in range(k))

# Machin identity, alternating arctangent series.
pl=16*atan_inv(5,8)-4*atan_inv(239,5)
pu=16*atan_inv(5,9)-4*atan_inv(239,4)
assert Q(314159,100000)<pl<pu<Q(314160,100000)
hl,hu=3*pl/16,3*pu/16
def f(x,terms):
    # sin^2(sqrt(x)) by the cosine series. Even truncations are lower bounds.
    assert 0<=x<=1
    return sum((-1)**(j+1)*4**j*x**j/(2*factorial(2*j)) for j in range(1,terms+1))

upper=f(Q(9,10)*hu**2,7)
lower_m=Q(4,5)*f(hl**2/4,6)+f(hl**2,6)
lower=f(lower_m,6)
q0,q1=Q(2812,10000),Q(3312,10000)
assert upper<q0<q1<lower
def tail(p,n=1024,k=314):
    a,b=p.numerator,p.denominator
    return Q(sum(comb(n,j)*a**j*(b-a)**(n-j) for j in range(k,n+1)),b**n)

x,y=tail(q0),tail(q1)
assert x<Q(388,10000) and y>Q(9564,10000)
getcontext().prec=12
def show(t):
    return str(Decimal(t.numerator)/Decimal(t.denominator))

print("Independent fair settings per launch, h = 3 pi / 16, cap 9/5, threshold 314 of 1024")
print("Null upper and specific alternative lower by rational enclosures",show(upper),show(lower))
print("Conservative probabilities",q0,q1)
print("Binomial upper on false alarms",show(x))
print("Binomial lower on detection",show(y))
print("Passed exact rational comparisons against 0.0388 and 0.9564.")

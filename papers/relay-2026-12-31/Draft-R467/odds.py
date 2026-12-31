"""R467. One-sided exact bounds with conservative calibration margins."""
from fractions import Fraction as F
from math import factorial,comb

def tail(n,k,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))

# Alternating terms decrease starting at the first term of sin(2).
s=sum(F((-1)**j*2**(2*j+1),factorial(2*j+1)) for j in range(10))
assert 0<s<1
lo=s*s
assert lo>F(8268,10000)
assert tail(4,1,lo)>F(9991,10000)
assert tail(6,2,F(1,25))<F(216,10000)
assert tail(6,2,lo)>F(9992,10000)
print("Exact comparisons, independent ideal example")
print("4 trials, 1 hit required, power above 99.91%")
print("6 trials, 2 hits required, at q >= .99 null below 2.16%, alternative above 99.92%")
# Permit an additional 0.01 error in the probability of an observed hit on each trial.
p=F(1,25)+F(1,100)
q=lo-F(1,100)
for n in range(1,60):
    ok=False
    for k in range(1,n+1):
        if tail(n,k,p)<=F(1,100) and tail(n,k,q)>=F(99,100):
            print("First fixed-count threshold with both errors <= 1%,")
            print("given 0.01 additive uncertainty in each probability:")
            print(n,"shots,",k,"or more hits. False alarm at most %.9f, power at least %.9f"%
                  (float(tail(n,k,p)),float(tail(n,k,q))))
            ok=True
            break
    if ok:break
assert ok

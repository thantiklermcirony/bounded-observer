"""Exact predeclared decision calculation. No observed results."""
from fractions import Fraction as F
from math import comb, log2
from itertools import product
n,k=60,57
def tail(p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
def dynamic(p):
    # Extremal adapted recursion. More previous successes never hurt.
    f=[F(j>=k) for j in range(n+1)]
    for _ in range(n):
        assert all(a<=b for a,b in zip(f,f[1:]))
        f=[(1-p)*a+p*b for a,b in zip(f,f[1:])]
    return f[0]
p0=F(2,3)
bounds=[F(99990,100000),F(99932,100000),F(99869,100000)]
p1=sum(bounds)/3
print("60 fresh uniform labels, at least 57 correct, no discarded answers.")
for label,p in [('dimension two',p0),('5% full leaks',F(7,10)),
                ('98% illustration',F(49,50)),('weakest window',min(bounds)),
                ('uniform lower bound',p1)]:
    assert dynamic(p)==tail(p)
    print("%-21s per trial %.12f  tail %.12g"%(label,float(p),float(tail(p))))
assert tail(p0)<F(13,10**8) and tail(min(bounds))>F(999998,10**6)
# Exhaust the deterministic two-symbol strategies. A fair hidden shared
# relabeling of them does not exceed the same bound.
good=max(sum(dec[code[i]]==i for i in range(3))
         for code in product(range(2),repeat=3) for dec in product(range(3),repeat=2))
assert good==2
# Timing side channel can defeat the witness with a trivial payload.
assert all((0,i)[1]==i for i in range(3))
p=float(1-p1)
bits=log2(3)+p*log2(p)+(1-p)*log2(1-p)-p
assert bits>1.57
print("Uniform-label information floor %.7f bits. Classical two-symbol maximum 2/3."%bits)

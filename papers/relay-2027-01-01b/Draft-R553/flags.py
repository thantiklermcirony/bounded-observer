"""R553 exact flag checks. Run with assertions enabled, Python 3.11+."""
from fractions import Fraction as F
from itertools import product


def q(p, rho):
    x, y = p
    return x*x + y*y + 2*rho*x*y


def odds(p, u, rho):
    a, b = q(p, rho), q(u, rho)
    keep = q(tuple(x+y for x,y in zip(p,u)),rho)/2
    reject = a+b-keep
    assert 2*reject == q(tuple(x-y for x,y in zip(p,u)),rho)
    assert a+b == keep+reject
    return a, b, keep, reject


n=0
for rho in (F(-1),F(-1,2),F(0),F(1,2),F(1)):
    for a,b,c,d in product(map(F,range(6)),repeat=4):
        s,t,yes,no=odds((a,b),(c,d),rho)
        assert min(s,t,yes,no)>=0
        p=1/(1+s+t)
        assert (1+yes+no)*p==1
        assert (1+s+t)*p==1
        if (a,b)==(c,d):
            assert no==0
        n+=1
print(n,'exact nonnegative flag checks')
for i,j in [(1,1),(2,0),(2,1),(2,2)]:
    print('split',i,j, 'readings', *odds((F(i),F(j)),(F(2-i),F(2-j)),F(0)))
a,b,yes,no = odds((F(1),F(0)),(F(0),F(1)),F(3,2))
assert no == -F(1,2)
print('impossible cross score 3/2 gives rejection',no)
# A small ratio error on an identical-input control can mask this failure.
assert (a+b)/yes == F(4,5)
print('at most', (a+b)/yes, 'of that accepted score is affordable')

"""Model design thresholds. No experimental counts. Standard library, exact tails."""
from math import comb, cos, pi, sqrt
from fractions import Fraction as F

def lower(n, k, a, b):
    """Exact probability Bin(n,a/b) <= k. Use successive integer numerators."""
    num = term = (b-a)**n
    for j in range(k):
        term, rem = divmod(term*(n-j)*a, (j+1)*(b-a))
        assert rem == 0
        num += term
    assert term == comb(n,k)*a**k*(b-a)**(n-k)
    return F(num, b**n)

def upper(n, k, a, b):
    return lower(n,n-k,b-a,b)

assert lower(6, 2, 1, 2) == F(11,32)
assert upper(6, 3, 1, 2) == F(21,32)
# sinc >= 1 - x^2/6 at x <= 2/120, use 3 < pi < 22/7.
qmin2 = F(21,2)*F(7,22)*(1-F(1,6*60**2))**12
qmax2 = F(21,2)*F(1,3)
assert qmin2 > F(9,5)**2 and qmax2 < F(19,10)**2
assert 2*F(22,7)/10000 < F(1,1000)
assert cos(1) > 0.5
d = F(9,5)*F(2,5) - F(2,50)
assert d == F(17,25) and 2 + sqrt(5) < 4.25
p = (d/F(17,4))**2/4
assert p == F(4,625) and p-F(1,2000)==F(59,10000)
print('DESIGN ONLY. Independent resets, stated biases, spherical charge q0=1.')
print('Band norm bounds %.7f .. %.7f' % (sqrt(qmin2),sqrt(qmax2)))
print('Active alternative: mean separation >= %.4f, dark >= %.4f' % (d,p))
print('Pass gate iff live >= 922/2048 AND dark <= 7/4096.')
inactive = upper(2048,922,41,100)
active = lower(4096,7,59,10000)
low_live = lower(2048,921,49,100)
excess_dark = upper(4096,8,5,10000)
for name, x in [('False pass, low activity',inactive),
                ('False pass, high activity',active),
                ('Benchmark misses live gate',low_live),
                ('Benchmark misses dark gate',excess_dark),
                ('Worst false pass bound',max(inactive,active)),
                ('False rejection union bound',low_live+excess_dark)]:
    print('%-34s %.10f' % (name, x))
assert max(inactive, active) < F(3,1000) and low_live+excess_dark < F(3,1000)

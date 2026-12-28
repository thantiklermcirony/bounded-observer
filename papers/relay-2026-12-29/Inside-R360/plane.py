"""Exact scalar checks for Plane.md. Python standard library."""
from fractions import Fraction as F
from math import comb

g, q = F(7, 30), F(7, 10)
assert 3*g == q and F(30,37)*(1+g) == 1
assert 4*q*q > 9*(1-g)**2*(g/2)*(2-g/2)
l, m, r = F(115,1000), F(23,100), F(35,100)
assert l < g/2 < m < r and g/2 < r*r


def multiply(a, b):
    ans = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            ans[i+j] += x*y
    return ans


p, h = [g,2,-2], [0,2,-1]
f = [q*q*x-9*(1-g)**2*y for x, y in
     zip(multiply(p,p)+[0,0], multiply([g,0,-1],multiply(h,h)))]
for a,b in [(l,m),(m,r)]:
    # Power coefficients of f(a + (b-a)u).
    v = [sum(f[i]*comb(i,j)*a**(i-j)*(b-a)**j for i in range(j,7))
         for j in range(7)]
    # u^j = sum_{k>=j} binom(k,j)/binom(6,j) B_{k,6}(u).
    coeff = [sum(v[j]*F(comb(k,j),comb(6,j)) for j in range(k+1))
             for k in range(7)]
    assert min(coeff) > F(1,200)
    print('Interval', a, b, 'smallest Bernstein coefficient', min(coeff))
print('Excluded action through arccos(sqrt(30/37)).')

eps, delta = F(2,1000), F(1,1000)
D = 2*g*delta+(1+g)*delta**2
x0 = F(35,100)
assert 1-(1-g)*(1-x0)**2+D < q-eps
assert 3*eps+3*D < F(1,120)
assert g < F(1,4) and 2*q-3*(1-g) == -F(9,10)
assert q*x0-F(9,10)*(g/2)*(2-g/2) > F(1,120)
assert q*(g+2*r-2*r*r)+3*(1-g)*r*(2-r)/2 < F(6,5)
assert F(1,200)/(F(6,5)/2) == F(1,120)
print("Exclusion tolerates raw-product errors 0.002 and bias 0.001")

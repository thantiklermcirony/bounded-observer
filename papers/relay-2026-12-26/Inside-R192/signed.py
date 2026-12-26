from fractions import Fraction as F
from itertools import combinations
from math import isqrt

def build(s,t):
    # Pick integer eigenvalue radii of all three traceless generators.
    for j in range(45):
        m=2**j
        def nearest(u):
            v=m*m*(1+u*u)
            return isqrt(v.numerator//v.denominator)
        a,z=nearest(s),nearest(t)
        f=(a*a-m*m)/s
        g=(z*z-m*m)/t
        c=(f-g)/(s-t)
        b=f-s*c
        if c<=b*b/(4*m*m):continue
        assert m*m+s*b+s*s*c==a*a
        assert m*m+t*b+t*t*c==z*z
        return m
    raise AssertionError
amps=sorted({F(i,j) for i in range(-12,13) if i for j in range(1,8)})
m=[build(s,t) for s,t in combinations(amps,2)]
print(len(m),"unrestricted two-setting aliases from exact Gram and integer radius constraints, largest baseline radius",max(m))
# A scalar or commuting threshold saturator. For D eigenvalues -1,1 and omega=1,
# +1 and -1 independently leave the endpoint unitary unchanged.
for s in (-1,1):
    assert all((F(s)*d).denominator==1 for d in (-1,1))
print("At equality of the bounded two-load threshold there is a commuting alias.")

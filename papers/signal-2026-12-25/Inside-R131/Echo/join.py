"""Arithmetic bounds plus independent discrete junction checks."""
from fractions import Fraction as Q
from math import comb, pi, sqrt, sin, cos
from cmath import exp
if not __debug__:
    raise RuntimeError('Enable assertions')
W=2**20
P=W**4
B=80*Q(22,7)
b=((Q(1415,1000)*B+B**2/(4*P))/1024)**10
e=2*b**2+Q(3,2)*(B**2+50*B+625+600)/(4*P)
assert 1-b*b>Q('.99') and e<Q('2e-9')
assert Q(comb(40,20),2**40)>Q(1,10)
assert 2*Q(22,7)**4<200
rho=Q(1,10000*W)
d2=1024**2*Q((17*W)**2,2)*200*rho**5
budget=32*d2/Q('.99')**2
assert budget<Q('1e-22')
print('Split short trip bound',f'{float(e):.6g}')
print('Join complex error bound',f'{sqrt(float(budget)):.6g}')
# Exact-domain sharp junction tested on a small discrete analogue.
# Constant hopping, Dirichlet boundaries. All clock roots included.
def test(n,T):
    x=[(j+1)/(n+1) for j in range(n)]
    I=[complex(1/n**.5)*exp(2j*pi*u) if u<.5 else 0 for u in x]
    O=[complex(1/n**.5)*exp(-2j*pi*u) if u>.5 else 0 for u in x]
    def inner(a,b):return sum(complex(l).conjugate()*r for l,r in zip(a,b))
    def mul(a,b):return [i*j for i,j in zip(a,b)]
    def conj(a):return [complex(j).conjugate() for j in a]
    signal=0j
    observed=0j
    for k in range(1,n+1):
        E=2*cos(pi*k/(n+1))
        q=-E
        row=[sqrt(2/(n+1))*sin(k*pi*u) for u in x]
        V=[exp(1j*q*T*(u>.5)) for u in x]
        new=mul(row,V)
        H=mul(new,conj(V))
        moved=mul([0]+H[:-1],V)
        back=mul(H[1:]+[0],V)
        assert max(abs(y+z-E*l) for y,z,l in zip(moved,back,new))<1e-12
        signal+=inner(O,row)*inner(row,I)*exp(1j*q*T)
        observed+=inner(O,new)*inner(new,I)
    assert abs(observed-signal)<1e-12
for n in (4,8,20,40):
    for j in range(25): test(n,j/3)
print('100 finite Dirichlet marker comparisons passed')

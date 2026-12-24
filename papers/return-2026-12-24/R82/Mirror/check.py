"""Two random choices and the calibration from pair exchange rates."""
from itertools import product
from fractions import Fraction as Q
import sympy as s
x,y,z=s.symbols("x y z",real=True)
I=s.eye(3)
a,b=I[:,0]-I[:,1],I[:,1]-I[:,2]
c=a+b
def F(x,v):
    return (x-s.I)*I+s.I*v*v.T
A,B,C=F(x,a),F(y,b),F(z,c)
D=(1+x*x)*(1+y*y)*(1+z*z)
P=0
for source,U in product([a,b],[B*C*A,A*C*B]):
    amplitude=(c.T*U*source)[0]/2
    P+=s.expand(amplitude*amplitude.conjugate())/4
assert s.expand(8*P-2*D-3*((z-x-y)**2+z**2*(x-y)**2))==0
print('PASS independent sum of four spin probabilities')
X,Y,Z=s.symbols('X Y Z',positive=True)
for sx,sy,sz in product([1,-1],repeat=3):
    sub={x:sx*X,y:sy*Y,z:sz*Z}
    gap=8*P-2*D-3*z**2*(X-Y)**2-3*((z-x-y)**2+2*z**2*(X*Y-x*y))
    assert s.expand(gap.subs(sub))==0
print('PASS all eight correlated sign choices')
# Monte Carlo is unnecessary for the packet bound. Use exact rational tags.
def prob(t):
    return 1/(1+t*t)
def rates(x,y,z):
    den=(1+x*x)*(1+y*y)*(1+z*z)
    penalty=3*z*z*(abs(x)-abs(y))**2/(8*den)
    mean=Q(1,4)+3*((z-x-y)**2+z*z*(x-y)**2)/(8*den)
    corrected=mean-Q(1,4)-penalty
    err2=3*(z-x-y)**2/den
    assert 0<=err2<=8*corrected
    assert 0<=penalty<=Q(3,8)*(abs(x)-abs(y))**2
    assert (corrected==0)==(z==x+y and (z==0 or x*y>=0))
    return penalty,corrected
assert rates(Q(1),Q(-1),Q(0))==(0,0)
tot=0
for i,j,l in product(range(-2,3),repeat=3):
    x,y=Q(3,2)+Q(i-j,200),Q(3,2)+Q(j-l,200)
    z=x+y
    for sx,sy,sz in product([1,-1],repeat=3):
        penalty,ex=rates(x*sx,y*sy,z*sz)
        assert penalty<=Q(6,10000)
        assert (ex==0)==(sx==sy==sz)
        tot+=1
print('PASS',tot,'tagged finite-band tests, baseline <= 0.0006 above 1/4')
# An endpoint warning. Equal ordering plus doubling does not force linear x(u).
# A positive, log-periodic slope passes all dyadic checks.
from math import cos,log2,pi
f=lambda u:u*(1+0.1*cos(2*pi*log2(u)))
for n in range(1,129):
    assert abs(f(n/16)*2-f(n/8))<1e-12
assert abs(f(3)-f(1)-f(2))>0.5
print('Doubling-only rival at u=1,2 gives additive error %.6f'%abs(f(3)-f(1)-f(2)))

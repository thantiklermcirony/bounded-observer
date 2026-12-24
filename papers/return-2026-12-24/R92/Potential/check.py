"""Check the complete homogeneous potential reconstruction and canonical expanding cases."""
from fractions import Fraction as Q
from math import pi,sqrt,sin,cos,cosh,sinh
def verify(A,B,k,q,v,lam):
    D=1-k*(A+B)/2
    E=v*v+D*q*q
    V=(3*E-lam)/k+A*q*q
    w=-D*q
    assert 3*(q*w-v*v)==-lam-k*V+k*A*q*q
    assert 2*q*q-w*q+3*v*v==lam+k*V+k*B*q*q
    assert E-D*q*q==v*v
    return D
n=0
for A,B in [(Q(1),Q(1)),(Q(2,9),Q(2,3))]:
    for k in [Q(1,4),Q(1),Q(9,4),Q(7)]:
        for q in [Q(1,23),Q(2),Q(3,2)]:
            for v in [Q(0),Q(-1),Q(-4,3)]:
                for lam in [Q(3,7),Q(-1,4)]:
                    D=verify(A,B,k,q,v,lam)
                    assert D<1
                    n+=1
print(n,'exact Einstein checks, both R91 prices')
for D in (0.8,0,-0.4):
    x=sqrt(abs(D))
    if D>0:q=lambda t:cos(x*t)-sin(x*t)/x
    elif D==0:q=lambda t:1-t
    else:q=lambda t:cosh(x*t)-sinh(x*t)/x
    assert max(abs(q(t+pi)**2-q(t)**2) for t in [0,.2,.4,.6])>.1
    print('D=%+.1f phase continuation fails periodicity'%D)
print('Numerical phase checks illustrate the analytic obstruction.')

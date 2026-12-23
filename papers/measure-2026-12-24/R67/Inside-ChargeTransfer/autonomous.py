"""Autonomous exchange. Outward bounds plus independent finite-dimensional checks."""
from flint import arb as A, ctx
from math import pi,cos,sin
from scipy.integrate import quad
ctx.prec=192
n=8192
h=A(1)/8
a=A('0.194196295451')
g2=A(35)/256
slope=5*A.pi()**2/4
w=A(2)/25
ratio=1-w**2*slope/(2*g2)
lam=A.pi()/(2*g2)
margin=(ratio*A.pi()/2).sin()**2
assert margin>A('.80')
print('Normalized contact integral lower bound',ratio.str(11),'ideal transfer lower bound',margin.str(11))
eta=A('1.32e-11')
m=[(lam+A(6)/8)*(8*A.pi())**i for i in range(1,4)]
t=A('0.58')
d1=3*A.pi()/w+m[0]*t
d2=d1**2+m[1]*t
d3=d1**3+3*d1*m[1]*t+m[2]*t
print('Transported derivative ceilings',d1.str(10),d2.str(10),d3.str(10))
for power in (38,40,42,44,46):
    k=h*A(2)**power
    delta=(3*d2+8*h*h+(d3+8*h*h*d1)/k)/k
    failed=(A(n).sqrt()*9*delta+eta)**2
    transfer=(margin.sqrt()-18*delta)**2
    print('P=2^%d, per-site residual'%power,delta.str(9),'decision loss ceiling',failed.str(9),
          'pair transfer floor',transfer.str(9))
    if power==42:
        assert failed<A('0.00001') and transfer>A('0.80')
# Translate each pair of clock envelopes through its overlap window.
def g(t):
    return cos(2*pi*t)**4 if abs(t)<.25 else 0.
for d in (0,.02,.04,.06,.08):
    v=quad(lambda t:g(t)*g(t+d),-.25,.25-d,epsabs=1.e-14)[0]
    u=sin((128*pi/35)*v)**2
    assert u>.80
    print('Offset %.2f, translated-packet transfer %.8f'%(d,u))
print('This tests the integral and operator estimates. It does not simulate the many-body evolution.')

"""Three-level clock and light distance. Dimensionless, synthetic examples."""
import math as m
from scipy.integrate import quad
def exponential(s,t):
    return m.expm1(s*t)/s if s else t
def bend(u,beta):
    # V=e^u, D=e^(beta*u), mass step and C equal one, a=0.
    # Rationalize twice to avoid subtracting nearly equal roots.
    r=m.exp((1-2*beta)*u)
    x,y,z=1,m.sqrt(1+2*r),m.sqrt(1+4*r)
    return 8*m.exp((2-3*beta)*u)/((x+y)*(y+z)*(x+z))
for b in [.5,.6,2/3,.7,.75,1.,1.1]:
    vals=[]
    for t in (12,48,96):
        I=exponential(2-3*b,t)
        B=quad(lambda u:bend(u,b),0,t,epsabs=1e-11,epsrel=2e-12)[0]
        assert I/5**1.5*(1-1e-12)<=B<=I
        vals.append(B)
    print('beta %.7f   accumulated bend at u=12,48,96   %.8g %.8g %.8g'%((b,)+tuple(vals)))
assert abs(bend(120,2/3)-1)<1e-12
assert abs(bend(0,.75)-(2*m.sqrt(3)-1-m.sqrt(5)))<1e-14
for d in (2,3,4):
    for b in (.55,.63,.69,.71,.79):
        t=24
        dist=quad(lambda u:m.exp((1-1/d-b)*u),0,t)[0]
        assert abs(dist/exponential(1-1/d-b,t)-1)<1e-12
    print('d %d   light threshold %.6f   phase threshold %.6f'%(d,1-1/d,2/3))
for t in (3,99,9999):
    cost=quad(lambda u:(1+u)**(-1.5),0,t)[0]
    light=quad(lambda u:(1+u)**(-.5),0,t)[0]
    assert abs(cost-2*(1-1/m.sqrt(1+t)))<1e-9
    assert abs(light-2*(m.sqrt(1+t)-1))<1e-9
    print('log-corrected   u %4d   clock cost %.4f   light %.4f'%(t,cost,light))

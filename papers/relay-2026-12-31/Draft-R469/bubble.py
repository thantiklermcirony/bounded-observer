"""Check the one-change integral, first variation and endpoint moments."""
from math import pi,exp,inf,atan,sqrt,sin
from scipy.integrate import quad
def integ(f,r=inf):
    return quad(f,0,r,epsabs=1e-11,epsrel=1e-11,limit=200)[0]
def test(name,v,w):
    assert abs(v-w)<2e-10*max(1,abs(w)),(name,v,w)
    print(name,"%.10f"%v)
rad=lambda f: integ(lambda r:4*pi*r*r*f(r))
prob=lambda f:rad(lambda r:f(r)*4/pi**2/(1+r*r)**3)
test("physical-space energy",rad(lambda r:96/(1+r*r)**4),12*pi*pi)
test("frequency energy",integ(lambda s:8*pi*pi*s**3*exp(-2*s)*(1+(1+1/s)**2)),12*pi*pi)
test("normalized",12*pi*pi/(2*pi)**3,3/(2*pi))
test("first correction per trace",rad(lambda r:-64*r*r/(1+r*r)**4)/(2*pi)**3,-1/pi)
test("identity mass",prob(lambda r:1),1.)
test("second radial moment",prob(lambda r:r*r),3.)
test("first spatial moment",prob(lambda r:2*r*r/(1+r*r)/3),1/3)
test("residual",prob(lambda r:r*r*(1-8/(3*(1+r*r)))**2/3),5/9)
for r in (1,3,24):
    test("mass at %d"%r,integ(lambda x:16/pi*x*x/(1+x*x)**3,r),2/pi*(atan(r)-r*(1-r*r)/(1+r*r)**2))
for w in (1,2,5):
    x=quad(lambda r:16/pi*r/(w*(1+r*r)**3),0,inf,weight="sin",wvar=w,epsabs=1e-12)[0]
    test("average multiplier %d"%w,x,(1+w)*exp(-w))
# Spatial slope of the limiting vector average and scalar scale slope at its zero.
test("translation slope",prob(lambda r:2/(1+r*r)-4*r*r/(3*(1+r*r)**2)),.75)
test("scale slope",prob(lambda r:4*r*r/(1+r*r)**2),.75)
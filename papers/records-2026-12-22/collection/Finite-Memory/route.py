"""Timelike antipodal path across the flat-connection plateau, neglect probe stress."""
from math import sqrt,pi
from scipy.integrate import quad
from cycle import optimize,measures
print('hold  Q*     R/L limit    Rmin     Llimit   E0/m    E1/m  (R/L=90% of limit)')
for d in (.25,1.,2.,5.):
    Q,lam,b,t,end,y=optimize(d=d)
    y1,y2,slope=measures(t)
    maxrho=2*d/sqrt(y1*y2)
    assert maxrho<4*d
    rho=.9*maxrho
    r=lambda s:rho*(y1+s*slope)
    H=d/(r(0)*r(d))
    assert abs(H-quad(lambda s:1/r(s)**2,0,d)[0])<1.e-10
    p=.5/H
    beta=sqrt(1-r(0)*r(d)/(4*d*d))
    tprime=lambda s:beta**2+(p/r(s))**2
    assert abs(quad(lambda s:p/r(s)**2,0,d)[0]-.5)<1.e-10
    assert abs(quad(tprime,0,d)[0]-d)<1.e-10
    assert abs(beta**2-.19)<1.e-9
    Rmin=pi/2/Q
    E=lambda s:(1+tprime(s))/(2*beta)
    print('%4.2f %.6f %.7f %.7f %.7f %.5f %.5f'%(d,Q,maxrho,Rmin,Rmin/maxrho,E(0),E(d)))

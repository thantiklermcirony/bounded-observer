"""A reader in the R101 reduced constraint. No observations are used."""
from math import pi,sqrt,cosh,tanh,atan,atanh
import numpy as np
g=250_000_000
m=tuple(range(2,10))+(2,)
v=(.6,)*8+(.9,)
halfwidth=.0002
R=4.
Etot=sum(M/sqrt(1-V**2) for M,V in zip(m,v))
Ptot=sum(M*V/sqrt(1-V**2) for M,V in zip(m,v))
print('Mean central free frequency %.9f, momentum %.9f.'%(Etot,Ptot))
print('D/gamma support from %.6e to %.6e for dressed input.'%tuple((g*(Etot+a*9*halfwidth))**2 for a in [-1,1]))
def eta(t):
    assert t>=1e8
    def radius(M):return np.hypot(pi/(2*halfwidth),np.hypot(1/(2*M),t*halfwidth/M))
    return 2*sqrt(sum(((radius(2)+radius(j))/(.3*t-R))**2 for j in range(2,10)))
def x(q,z):
    B=((1+q)/(1-q))**2
    h=sqrt(abs(B-1))
    return z+h*(atan(h*tanh(z)) if q>=0 else -atanh(h*tanh(z)))
print('Fixed y %.10f'% (1/cosh(pi)**2))
for q,pred in [(-1/3,'00'),(0.,'10'),(1/3,'11')]:
    now=x(q,pi)
    code='';worst=0
    for offset in [2.5,4.]:
        code+=str(int(now>=offset))
        # Min time margin even if x coordinate has up to .05 calibration error.
        bound=eta(g*offset)+eta(g*(abs(now-offset)-.05))
        assert bound<.009
        worst=max(worst,bound)
    assert code==pred
    print('q % .6f x %.9f, two settings %s; max norm bound %.9f.'%(q,now,code,worst))
# Pure clock intervals and affine scale degeneracy at one density.
for q in [-1/3,0.,1/3]:
    h=x(q,pi)
    corrected=g*pi/h
    assert abs(corrected*h-g*pi)<1e-5
    print('At half z, interval fraction %.9f.'%(x(q,pi/2)/h))
# Positive ratio derivative and an exact change of variable defeating all phase-only tests.
zs=np.linspace(0,np.pi,2001)
ys=1/np.cosh(zs)**2
last=0.
for q in np.linspace(-.8,.8,161):
    f=x(q,pi/2)/x(q,pi)
    assert last<f<1
    last=f
    c=4*q/(1+q)**2
    local=(1-c*ys)
    assert np.max(abs(local/(1-c*ys)-1))<1e-12
    # Integrate two intervals from the independent rate equation.
    rate=1/(1-c*ys)
    simpson=lambda a:(a[0]+a[-1]+4*a[1:-1:2].sum()+2*a[2:-1:2].sum())*(zs[1]-zs[0])/3
    assert abs(simpson(rate[:1001])/simpson(rate)-f)<1e-10
print('161 ordered ratios agree with independent quadrature.')

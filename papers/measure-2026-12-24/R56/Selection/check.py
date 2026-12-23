"""R56. Rational enclosures for the two-region mixed response."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Enable assertions')
def root(x):
    assert x>=0
    n=10**40
    k=isqrt(x.numerator*n*n//x.denominator)
    assert k*k*x.denominator<=x.numerator*n*n<(k+1)**2*x.denominator
    return Q(k,n),Q(k+1,n)
def mixed(x,y,p,method):
    lo=hi=Q(0)
    for a,b,sign in [(x,y,1),(x,0,-1),(0,y,-1),(0,0,1)]:
        m=p*a+(1-p)*b
        if method=='local':
            l,u=root(1+a*Q(1))
            h,v=root(1+b*Q(1))
            l,u=p*l+(1-p)*h,p*u+(1-p)*v
        else:
            z=m if method=='mean' else m-p*(1-p)*(a-b)**2/4
            l,u=root(1+z)
        lo+=2*(l if sign==1 else -u)
        hi+=2*(u if sign==1 else -l)
    return lo,hi
x,y,p=Q(5,4),Q(24,25),Q(1,2)
rx,ry=Q(3,2),Q(7,5)
assert 1+x==rx**2 and 1+y==ry**2
for a,b in [(rx,ry),(rx,1),(1,ry),(1,1)]:
    z=p*(a*a-1)+(1-p)*(b*b-1)-p*(1-p)*(a-b)**2
    assert (p*a+(1-p)*b)**2==1+z
for name in ['mean','quadratic','local']:
    lo,hi=mixed(x,y,p,name)
    print(name,'mixed response rounded',float((lo+hi)/2),'radius <=',float(hi-lo))
    if name=='mean':assert hi<0
    if name=='quadratic':assert lo>0
    if name=='local':assert lo<=0<=hi
limit=p*(1-p)*x*y*(x+y)/8
for s in [10,100,1000,10**5]:
    lo,hi=mixed(x/s,y/s,p,'quadratic')
    assert 0<lo<hi and abs(hi*s**3-limit)<1/Q(s)
    print('Scale 1/'+str(s),'mixed times scale denominator cubed',float(lo*s**3))
print('Predicted cubic coefficient',limit,float(limit))
# Expanding rate h^2=1+E+E^2/4. At E=0 it agrees in value and slope.
for E in [Q(0),Q(1)]:
    h=1+E/2
    assert h*h==1+E+E**2/4
    c=(1+E/2)/(2*h**3)
    r=-c+1/(2*h**3)
    assert r==-E/(4*h**3)
    print('E',E,'alternative h',h,'matched C',c,'residual if scale-free C used',r)
assert r==-Q(2,27)
print('All rational bounds passed.')

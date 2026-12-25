"""Synthetic threshold comparisons. Values printed as decimal approximations."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, hypot
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(r,x):return tuple(r*a for a in x)
def box(x):return sum(abs(t) for t in x)
def K(c,x,y):return (c(x)+c(y))**2-c(add(x,y))**2
x=(1,1)
y=(-2,0)
assert K(box,x,y)==12
h=Q(1,3)
z=K(box,mul(1+h,x),mul(1-h,y))
assert z==Q(128,9)
print('L1 squared gap',12,'to',z,'at h=1/3')
print('L1 energy surplus at M=1 after threshold scaling %.12f'%
     (4/sqrt(12)-sqrt(1+Q(16,9)/12)))
def metric(x):
    a,b,c=x
    return (a+b)**2+(2*b-c)**2+(c+a/2)**2
# positive definite since all three linear coordinates vanish only at zero
def tilt(x):return (x[0]+x[1])/3
def norm(x):return sqrt(float(metric(x)))
def light(x):return tilt(x)+norm(x)
def floor(x):return tilt(x)+sqrt(4+float(metric(x)))
n=0
grid=[tuple(map(Q,u)) for u in product(range(-1,2),repeat=3) if any(u)]
for x,y in product(grid,repeat=2):
    assert metric(add(x,y))+metric(add(x,mul(-1,y)))==2*(metric(x)+metric(y))
    assert light(x)>0
    S=K(norm,x,y)
    if S<1e-9:continue
    u,v=mul(2/sqrt(S),x),mul(2/sqrt(S),y)
    assert abs(floor(add(u,v))-light(u)-light(v))<2e-12
    for i in range(-4,5):
        h=i/12
        a,b=mul(1+h,u),mul(1-h,v)
        assert light(a)+light(b)<=floor(add(a,b))+2e-12
        assert abs(K(norm,a,b)-4*(1-h*h))<2e-10
        n+=1
print('Tilted 3D exchange checks',n)
def H(x):return x+x*x/4+3
for d in [3,7,12,79]:
    for i in range(d):
        x=Q(i,d)
        y=Q(i+1,d)
        u,b=H(x),H(y)
        v=x/u
        t=y/b
        e=max(0,u*(u+(y-x)*v-b),b*(b+(x-y)*t-u))
        assert abs((b*b-y*y)-(u*u-x*x))<= (y-x)**2-(b-u)**2+2*e
print('Finite sensitivity checks passed')
# Two opposite changes to the energy at fixed velocity.
def state(v,eta):
    r=sqrt((1-v)*(1+v))
    return v/r+eta*v*(1-2*v*v),1/r+eta*v*v*(1-3*v*v)/2
def at(k,eta):
    lo,hi=-1.,1.
    for i in range(58):
        mid=(lo+hi)/2
        if state(mid,eta)[0]<k:lo=mid
        else:hi=mid
    return state((lo+hi)/2,eta)[1]
def crossed(P,eta):
    return 2*(at(P/2,eta)+at(P/2,-eta)-hypot(2,P))
print('eta     P     p_A - P/2     total edge    crossed excess')
for eta in [0.,1/6]:
    for P in [0.,.5,1.,1.5,2.,3.]:
        F=hypot(2,P)
        a,u=state(P/F,eta)
        b,v=state(P/F,-eta)
        assert abs(a+b-P)+abs(u+v-F)<1e-12
        assert abs(at(a,eta)+at(b,-eta)-F)<1e-12
        # alternate P against -P; the two direct runs each have zero momentum.
        W=crossed(P,eta)
        assert W>=-1e-12 and (abs(W)<1e-12)==(eta==0 or P in [0,2])
        for j in range(-10,11):
            x=P/2+j/10
            cost=sum(at(y,eta)+at(-y,-eta) for y in [x,x-P])
            assert cost>=W+2*F-2e-12
        print('%5.3f  %4.1f   % .9f   %.9f   %.9f'%(eta,P,a-P/2,F,W))
print('PASS')

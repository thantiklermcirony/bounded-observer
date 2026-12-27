"""Synthetic echo comparisons. These values are not measured data."""
from fractions import Fraction as F
from math import sqrt
from random import Random

def add(x,y,a=1):return tuple(t+a*s for t,s in zip(x,y))
def mul(y,a):return tuple(a*s for s in y)
def dot(x,y):return sum(t*s for t,s in zip(x,y))
def ball(x):return sqrt(dot(x,x))
def hidden(x):return sqrt(x[0]**2+sqrt(x[1]**4+x[2]**4))
def stretched(x):return sqrt(x[0]**2+x[1]**2+4*x[2]**2)
def travel(N,v,x):
    b=N(v)
    assert b<1
    t=N(x)
    for _ in range(40):t=N(add(x,v,t))
    assert abs(N(add(x,v,t))-t)<1e-11
    return t
def diff(N,v,x,y):
    t=lambda z:travel(N,v,z)
    return sum(t(z)-t(mul(z,-1)) for z in [x,y,mul(add(x,y),-1)])
def mixed(N,M,v,x):
    return (travel(N,v,x)+travel(M,v,mul(x,-1))
            -travel(M,v,x)-travel(N,v,mul(x,-1)))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
def quartic(sign):
    # t^4=(1+sign*t/10)^4+1. The travel-time equation has one positive root.
    a,b=F(0),F(3)
    for _ in range(80):
        t=(a+b)/2
        if t**4<(1+sign*t/10)**4+1:a=t
        else:b=t
    return a,b

def test():
    rng=Random(254)
    ray=lambda:tuple(rng.uniform(-1,1) for _ in range(3))
    for i in range(200):
        x,y=ray(),ray()
        v=mul(ray(),.1)
        assert abs(diff(ball,v,x,y))<1e-12
        assert abs(diff(stretched,v,x,y))<1.e-12
        assert abs(diff(hidden,mul(X,.1),x,y))<1.e-12
        assert abs(mixed(ball,stretched,(v[0],v[1],0),x))<1.e-12
    print('200 triangles each. Quadratic cones tie. Hidden rival ties for X motion. Mixed ties for planar motion.')
    for v in [(0,0,0),mul(X,.1),mul(Y,.1)]:
        d=diff(hidden,v,Y,Z)
        print(f'Hidden rival, drift {v}, forward minus reverse {d:.9f}')
    a,b=quartic(1); c,d=quartic(-1)
    lo=F(20,99)-b+c;hi=F(20,99)-a+d
    assert F(55,1000)<lo<hi<F(65,1000)
    assert abs(diff(hidden,mul(Y,.1),Y,Z)-float(lo))<1e-12
    print(f'Rational enclosure of nonzero gap near {float(lo):.9f}, width less than 1e-22.')
    assert hi-lo<F(1,10**22)
    for ratio in [F(1,2),F(1),F(2),F(3),F(5)]:
        b=F(1,10)
        num=ratio/(1-b*ratio)+1/(1+b)-1/(1-b)-ratio/(1+b*ratio)
        val=num/(1/(1-b)+1/(1+b))
        assert (b+val)/(b+val*b*b)==ratio*ratio
        if ratio==2:assert val==F(5,16)
    print('5 exact mixed swaps. For ratio 2 and speed 1/10 the fractional delay is 5/16.')
    # Finite menu. Build a polyhedral norm by collecting tangent planes.
    menu=[];planes=[X,Y,Z]
    for v in ((0,0,0),mul(X,.1),mul(Y,.1)):
        for _ in range(8):
            x,y=ray(),ray()
            for z in [x,y,mul(add(x,y),-1)]:
                for r in (z,mul(z,-1)):
                    t=travel(ball,v,r)
                    planes.append(add(v,r,1/t))
                    menu.append((v,r,t))
    def poly(x):return max(abs(dot(y,x)) for y in planes)
    assert max(abs(poly(add(r,v,t))-t) for v,r,t in menu)<1e-12
    z=(.48,.61,-.57)
    assert ball(z)-poly(z)>0
    print(f'Polyhedral rival fits {len(menu)} leg times. Withheld rest leg {ball(z):.8f} versus {poly(z):.8f}.')
if __name__=='__main__':test()

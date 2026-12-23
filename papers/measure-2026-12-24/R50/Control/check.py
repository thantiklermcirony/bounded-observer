"""Four initial velocity profiles. Rational support and characteristic bounds.

This script checks the inequalities in README.md without simulating point
noise or truncating a field. All lengths and amplitudes are exact decimals.
"""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def profile(radius):
    if radius==F('.5'):
        # Early and late shapes use disjoint positive and return bands.
        d=[('0','.8005','.295'),('.8005','1.0366475','-1')]
        e=[('1.038','1.7995','-1'),('1.7995','3.1005','.615'),
           ('3.1005','3.139115','-1')]
        eps=F('.00025')
    else:
        assert radius==F('.4')
        d=[('0','.65','.65'),('.65','1.0725','-1')]
        e=[('1.261','1.95','-1'),('1.95','3.01','.65')]
        eps=F('.005')
    return [[tuple(map(F,row)) for row in a] for a in (d,e)],eps


def primitive(v):
    x=max(-1,min(1,v))
    return F(1,2)+F(35,32)*(x-x**3+F(3,5)*x**5-F(1,7)*x**7)


def smooth_value(shape,r,eps):
    val=0
    for a,b,h in shape:
        start=1 if a==0 else primitive((r-a)/eps)
        val+=h*(start-primitive((r-b)/eps))
    return val


def check(radius):
    (D,E),eps=profile(radius)
    for shape in (D,E):
        assert all(0<=a<b and abs(h)<=1 for a,b,h in shape)
        assert all(b==c for (_,b,_),(c,_,_) in zip(shape,shape[1:]))
        assert sum((b-a)*h for a,b,h in shape)==0
    assert D[-1][1]+eps<E[0][0]-eps
    assert E[-1][1]+eps<F('3.14')
    assert D[0][1]-eps>F('1.6')*radius
    late_lo=F('2.6')-F('1.6')*radius
    late_hi=F('2.6')+radius
    assert E[1][0]+eps<late_lo<late_hi<E[1][1]-eps
    early_height=D[0][2]
    late_height=E[1][2]
    # Integral for the prescribed clock is less than .21/(1+1/2)=.14.
    assert F('.79')**3<F('.5') and F('3.14')/F('.14')>20
    early_ratio=F('.97') if radius==F('.5') else 1/F('1.26')
    early=1200*early_height*early_ratio**2
    late=1200*((1+late_height)/F('1.26')-1)
    assert early>330 and late>330
    # Exact squared profile integral before smoothing, in dr on [0,pi].
    energy=sum(h*h*(b-a) for a,b,h in D+E)
    print("Radius <= %.1f, smearing half-width %.5f."%(float(radius),float(eps)))
    print("R^2 times signed gate minima >= %.6f and %.6f (rounded down)."%
          (int(early*10**6)/1e6,int(late*10**6)/1e6))
    print("Half-domain integral of squared initial shape <= %.10f."%float(energy))
    # Check all smoothed boundary layers and both ends of the gate cones.
    points={F(0),F('1.6')*radius,late_lo,late_hi}
    for a,b,_ in D+E:
        for r in (a,b):
            for j in range(-4,5):
                points.add(abs(r+eps*j/4))
    for r in points:
        x,y=(smooth_value(shape,r,eps) for shape in (D,E))
        assert x*y==0
        for d,e in product((-1,1),repeat=2):
            v=d*x+e*y
            assert abs(v)<=1 and v*v==x*x+y*y
            if r<=F('1.6')*radius:
                assert v==d*early_height
            if late_lo<=r<=late_hi:
                assert v==e*late_height
    print("Four sign choices, %d exact spatial checks each."%len(points))


if __name__=="__main__":
    assert primitive(-1)==0 and primitive(1)==1
    check(F('.5'))
    check(F('.4'))

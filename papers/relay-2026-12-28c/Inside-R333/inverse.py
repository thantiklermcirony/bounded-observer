"""R333. Exact algebra and synthetic inverse checks for Rigid.md. Standard library."""
from fractions import Fraction as Q
from itertools import product
from math import acos, exp, pi, sin, sqrt
from random import Random


def edge(a, b, k, C, delta):
    # Squared length and its derivative under log of the first input.
    z = delta * (a*b/(a+b))**2
    w = k*(a*a+b*b) + C*a*b + z
    derivative = 2*k*a*a + C*a*b + 2*z*b/(a+b)
    return w, derivative


def H(a, b, model):
    w, d = edge(a,b,*model)
    return d-w


def defect(a,b,c,model):
    return H(a,b,model)+H(b,c,model)-H(a,c,model)


def exact():
    samples = [Q(1,5), Q(1,2), Q(1), Q(4,3), Q(2), Q(5)]
    models = [(Q(1),Q(0),Q(0)),(Q(1),Q(3,2),Q(0)),(Q(2),Q(4),Q(0)),
              (Q(1),Q(0),Q(1))]
    count=0
    for model in models:
        for a,b,c in product(samples,repeat=3):
            U,Uy = edge(b,c,*model)
            V,Vx = edge(a,c,*model)
            W,Wx = edge(a,b,*model)
            _,Wy = edge(b,a,*model)
            assert Wx+Wy==2*W
            # Cross responses with their common factor 4*area retained.
            A = Uy-(U+W-V)*Wy/(2*W)
            B = Vx-(V+W-U)*Wx/(2*W)
            assert A-B == defect(a,b,c,model)
            assert 3*H(a,1,model)-H(Q(2),1,model)*(a*a-1) == (
                defect(2*a,Q(2),Q(1),model)-defect(2*a,a,Q(1),model))
            if model[-1]==0:
                k = H(Q(2),1,model)/3
                C = edge(Q(1),Q(1),*model)[0]-2*k
                assert A==B and W==k*(a*a+b*b)+C*a*b
            count+=1
    err=defect(Q(1),Q(2),Q(4),models[-1])
    assert err==Q(1204,3375)
    print(count,'exact rational response and two-probe identities')
    print('nonquadratic squared length, 4*area times reciprocity defect',err)


def report(a,b,c,I,sigma):
    x,y,z = a**sigma,b**sigma,c**sigma
    def angle(x,y,z):
        u=y*y+z*z+2*I*y*z
        v=x*x+z*z+2*I*x*z
        w=x*x+y*y+2*I*x*y
        return acos((w+v-u)/(2*sqrt(v*w)))/pi
    return angle(x,y,z),angle(y,x,z),angle(z,x,y)


def score(a,b,c):
    Z=1/a+1/b+1/c
    return (1/a/Z,1/b/Z,1/c/Z)


def ratio(P,a,b,c):
    _,y,z=P(a,b,c)
    return sin(pi*z)/sin(pi*y)


def loop(P,a,b,c,d):
    return ratio(P,a,b,c)*ratio(P,a,c,d)*ratio(P,a,d,b)


def distance(P,a,b,base):
    # Normalize d(base,base)=1. h_a(b)=R_a(b,base), m_a=h_base(a)/h_a(base).
    return ratio(P,base,a,base)*ratio(P,a,b,base)


def fit(P,h):
    # Five-point derivatives at equality of the angle in radians.
    phi = lambda t:pi*P(1.,1.,exp(t))[2]
    a,b,c,d,e=(phi(i*h) for i in (-2,-1,0,1,2))
    slope=(a-8*b+8*d-e)/(12*h)
    curvature=(-a+16*b-30*c+16*d-e)/(12*h*h)
    Z=sqrt(3)*curvature/slope**2
    return (1+Z)/(2-Z), -sqrt(3)*slope, Z


def numeric():
    rng=Random(333)
    count=0
    for I,sigma in [(0.,1.),(.5,1.),(.75,.4),(.9,1.2),(1.,1.4)]:
        def P(a,b,c):
            return report(a,b,c,I,sigma)
        est,power,Z=fit(P,.004)
        assert abs(est-I)<2e-8 and abs(power-sigma)<2e-8
        print('equal-point inverse I %.6f power %.6f  Z %.6f'%(0 if abs(est)<1e-7 else est,power,0 if abs(Z)<1e-7 else Z))
        for _ in range(90):
            a,b,c,d,o=[exp(rng.uniform(-1,1)) for _ in range(5)]
            assert abs(loop(P,a,b,c,d)-1)<2e-11
            val=distance(P,a,b,o)
            assert abs(val-distance(P,b,a,o))<2e-11
            target=sqrt(a**(2*sigma)+b**(2*sigma)+2*I*(a*b)**sigma)/(o**sigma*sqrt(2*(1+I)))
            assert abs(val/target-1)<2e-11
            held=report(a,b,c,est,power)
            assert max(abs(p-q) for p,q in zip(held,P(a,b,c)))<1e-8
            count+=1
    print(count,'transport, reconstruction and out-of-fit triple checks passed')
    small=loop(score,1,1,1/2,1/3)
    assert abs(small-4*sqrt(2/3)/(1+sqrt(5)))<2e-14 and abs(small-1)>.005
    print('inverse-score sine loop at 1, 1, 1/2, 1/3 gives %.9f'%small)
    gap=loop(score,1,0.25,2,8)
    print('inverse-score sine loop at 1, 1/4, 2, 8 gives %.9f'%gap)
    assert abs(gap-1)>.01


if __name__=='__main__':
    exact()
    numeric()

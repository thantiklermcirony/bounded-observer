"""Check the wave/pressure/clock inverse at rational symbol data and its singular limits."""
from fractions import Fraction as Q
from math import sqrt,isclose
from itertools import product

def case(g,l,r,d):
    # K=y=b=1, G=g, R=r, L=l*r, M=g-d
    f=1/(r+g)
    P=g*l
    S=g+l+(g-d)**2/r
    w=f*(d**2+r*l)
    D=w*P+d**2*(S-w)-2*d*P
    assert D>=0
    assert w*(S-w)-P==f*D
    if D:
        assert f==(w*(S-w)-P)/D
        assert (w-f*d*d)/f>0
        assert P/(w-f*d*d+f*P)==g
    else:
        assert w*(S-w)==P
        assert (S-w)*(w-d)**2==0
    delta=sqrt(max(0,float(S*S-4*P)))
    u,v=sqrt((float(S)+delta)/2),sqrt((float(S)-delta)/2)
    assert v*v-1e-11<=w<=u*u+1e-11
    assert (u-v)**2+1e-11>=float(f)*(u*v-float(d))**2
    return D==0
values=[Q(1,9),Q(1,3),Q(1,2),Q(2,3),Q(8,9),Q(1),Q(4,3)]
n=bad=0
for g,l,r,d in product(values,values,values,[Q(-1,3),Q(0)]+values):
    bad+=case(g,l,r,d)
    n+=1
print(n,'exact inverse identities, including',bad,'degenerate readings')
# Fix fast speed 1, slow speed v, locked clock, target equality.
for v in (Q(1,2),Q(2,3),Q(4,5),Q(9,10),Q(99,100),Q(999,1000)):
    d=Q(1,3)
    f=((1-v)/(v-d))**2
    g=v/(1+f*(v-d))
    r=1/f-g
    if r>0:
        l=v*v/g
        assert g+l+(g-d)**2/r==1+v*v
        case(g,l,r,d)
    print('slow speed %.4f  f <= %.10g'%(float(v),float(f)))
for f in (Q(1,8),Q(1),Q(2)):
    d=Q(1,3)
    g=1/(1+2*f/3)
    r=1/f-g
    l=d/g
    assert r>0 and g+l+(g-d)**2/r==1+d
    assert f*(d*d+r*l)==d
    assert case(g,l,r,d)
print('Same speeds 1 and 1/sqrt(3), w=d=1/3 allow f=1/8, 1, 2')

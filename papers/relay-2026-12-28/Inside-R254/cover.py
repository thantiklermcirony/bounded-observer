"""Survey a candidate ruler. Hypothetical times, no experimental data."""
from fractions import Fraction as F
from math import sqrt
from itertools import product

def box(k):
    for z in product(range(-k,k+1,2),repeat=3):
        if max(map(abs,z))==k:
            length=sqrt(sum(x*x for x in z))
            yield tuple(x/length for x in z)

def bounds(k,eps):
    s=sqrt(2)/k;c=sqrt(1-s*s)
    U=(1+eps)/c
    return (1-eps)*c-s*sqrt(U*U-(1-eps)**2),U

if __name__=='__main__':
    for k in (8,16,24,32,64):
        lo,hi=bounds(k,.0001)
        print(f'k={k:2d}    paths {6*k*k+2:6d}    unit travel time in [{lo:.7f}, {hi:.7f}] (rounded)')
    k=24; P=list(box(k))
    assert len(P)==len(set(P))==3458
    # Certify L>0.9943 and U<1.0057 without floating point.
    a=F(9999,10000);s2=F(2,k*k);c2=1-s2;upper2=(2-a)**2/c2
    c0=F(99826,100000);goal=F(9943,10000)
    assert c0**2<c2 and a*c0>goal
    assert (a*c0-goal)**2>s2*(upper2-a*a)
    assert upper2<(2-goal)**2
    for func in [lambda x:1.,lambda x:sqrt(1+3*x[2]**2),lambda x:sum(map(abs,x))]:
        bad=sum(abs(func(x)-1)>.0001 for x in P)
        print('Outside tolerance',bad,'of',len(P))
    # The fit can never certify exact agreement.
    x=(.48,.61,-.57);r=sqrt(sum(t*t for t in x))
    rival=max(abs(sum(a*b for a,b in zip(x,w))) for w in P)/r
    assert .9943<rival<1
    print(f'Support of sampled directions. Unseen direction reads {rival:.9f} against 1.')

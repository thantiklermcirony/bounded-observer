"""R333. Neutral triangle reports with and without transferable pair calibrations.
Exact arithmetic for loop certificates. Other tests are floating-point checks.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import atan2, sqrt, sin, pi, exp, log, prod, isclose
from random import Random


def edge2(a,b,I):
    return a*a+b*b+2*I*a*b


def angle(a,b,c,I):
    # Use cross and dot of the corner vectors. The cross is twice triangle area.
    h = edge2(a,b,I)
    k = edge2(a,c,I)
    dot = (h+k-edge2(b,c,I))/2
    return atan2(sqrt(h*k-dot**2),dot)


def cyclic(x):
    a,b,c = x
    return ((a,b,c),(b,c,a),(c,a,b))


def shares(x,I):
    return [angle(a,b,c,I)/pi for a,b,c in cyclic(x)]


def pair(a,b,c,I):
    # Multiply the cross response by 2 pi Area to avoid radicals.
    return (1+I)*a*b*((1-I)*a*b+I*c*(a+b))/edge2(a,b,I)


def loop(a,b,c,d,I):
    # Rationals in and out. No sampling.
    a,b,c,d,I = map(Q,(a,b,c,d,I))
    val = prod(pair(a,j,k,I)/pair(a,k,j,I) for j,k in ((b,c),(c,d),(d,b)))
    u,v,w,z = [1/t for t in (a,b,c,d)]
    P = lambda x,y:I*(u+x)+(1-I)*y
    top = P(v,w)*P(w,z)*P(z,v)
    bot = P(w,v)*P(z,w)*P(v,z)
    assert top-bot == I*(1-I)*(1-2*I)*(v-w)*(w-z)*(z-v)
    assert val==top/bot
    if len({b,c,d})==3:
        assert (val==1) == (I in (0,Q(1,2),1))
    return val


def center(x,I):
    assert 0.5<I<=1
    # At d equal to the smallest old input, the new site would already
    # consume all of one old share in one subreport and leave none in the other.
    lo,hi = 0.,min(x)
    total = lambda d:sum(angle(d,b,c,I) for _,b,c in cyclic(x))
    assert total(lo)>2*pi and total(hi)<2*pi
    for _ in range(65):
        mid = (lo+hi)/2
        if total(mid)>2*pi:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def exact_formula(x,I):
    # Curvatures are the inverse readings of the four sites.
    u,v,w = (1/t for t in x)
    S,P = u+v+w,u*u+v*v+w*w
    return (2*I-1)/(I*S+sqrt((3*I-1)*(I*S*S-(2*I-1)*P)))


def split(x,I):
    d = center(x,I)
    assert 0<d<min(x)
    assert isclose(d,exact_formula(x,I),rel_tol=1e-10)
    p = shares(x,I)
    q = [(angle(a,b,d,I)+angle(a,c,d,I))/pi for a,b,c in cyclic(x)]
    assert max(abs(u-v) for u,v in zip(p,q))<1e-10
    assert abs(sum(p)-1)<1e-10
    assert max(abs(u-v) for u,v in zip(shares([t*7 for t in x],I),p))<1e-10
    if I==1:
        u,v,w = (1/a for a in x)
        assert abs(d-1/(u+v+w+2*sqrt(u*v+v*w+w*u)))<1e-10
    return d


def derivative(a,b,c,I):
    h = 1e-4
    dot = (edge2(a,b,I)+edge2(a,c,I)-edge2(b,c,I))/2
    cross = sqrt(edge2(a,b,I)*edge2(a,c,I)-dot**2)
    w = pair(a,b,c,I)/(pi*cross)
    f = lambda t:angle(a,b*exp(t),c,I)/pi
    numerical = (f(-2*h)-8*f(-h)+8*f(h)-f(2*h))/(12*h)
    assert w>0 and abs(w-numerical)<1e-8
    assert isclose(pair(a,b,c,I),pair(b,a,c,I),rel_tol=1e-13)


def reciprocal(x,s,I):
    z = x**s
    p = angle(z,1,1,I)/pi
    q = angle(1/z,1,1,I)/pi
    u,v = sin(pi*p/2),sin(pi*q/2)
    assert abs(v/u-z)<1e-10
    assert abs(1-(u+v)**2-(1-I)*(z-1)**2/(2*edge2(z,1,I)))<1e-12
    cal = v/u
    recovered = (2*u*u*(cal*cal+1)-1)/(1-4*u*u*cal)
    assert abs(recovered-I)<1e-9 and abs(log(cal)/log(x)-s)<1e-10
    return p,q,1-u-v


def main():
    k = 0
    for I in [Q(i,16) for i in range(8,17)]:
        for x in permutations([Q(1,9),1,2,9,13],4):
            loop(*x,I)
            k += 1
    print('Exact loop certificates',k)
    x = (1,2,4)
    print('  I      d for (1,2,4)    loop for (1,1/9,1,9)    equal-site response')
    for I in [Q(1,2),Q(9,16),Q(3,4),Q(15,16),Q(1)]:
        row = loop(1,Q(1,9),1,9,I)
        d = 0. if I==Q(1,2) else split(x,float(I))
        # Only the limiting center d=0 works at I=1/2.
        k = float(I)
        val = pair(1,1,1,k)/(pi*sqrt(3)*(1+k))
        assert isclose(val,1/(2*pi*sqrt(3)),rel_tol=1e-14)
        print('%5s    %13s    %21s    %.9f'%(str(I),
              'limit only' if not d else '%.9f'%d,str(row),val))
    assert loop(1,Q(1,9),1,9,Q(3,4))==Q(12617,10569)
    rng = Random(333)
    for _ in range(500):
        I = rng.uniform(.525,.999)
        x = [exp(rng.uniform(-1.6,1.6)) for i in range(3)]
        split(x,I)
        for y in permutations(x):
            derivative(*y,I)
    for x,s,I in product([.25,2.,9.],[.25,.5,1.,2.],[.55,.75,.95,1.]):
        reciprocal(x,s,I)
    print('500 neutral splits, closed center formulas and 3000 positive reciprocal derivatives passed.')
    print('48 two-setting parameter recoveries passed.')
    p,q,gap = reciprocal(9.,1.,.75)
    print('x=9, power=1, I=3/4, shares %.9f %.9f, gap %.9f'%(p,q,gap))
    N,eps = 100000,.006
    assert gap>2*pi*eps
    print('bound at %d draws per setting, threshold %.9f, tail %.9f'%(
        N,pi*eps,4*exp(-2*N*eps**2)))


if __name__=='__main__':
    main()

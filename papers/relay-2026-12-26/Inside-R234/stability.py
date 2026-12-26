"""R234. Finite boost comparison and explicit admissible stencils.
Python standard library. Rational arithmetic. No experimental data.
"""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")

h = Q(1,10)
L = 1+h
mid = Q(1,2)
zero = Q(0)
one = Q(1)
axes = range(3)


def point(u,s,t):
    return (L+h*u, 1+h*(2*s+t), 1+h*(s+2*t))


def coords(v,w):
    s,t = (1+2*v-w)/Q(3),(1+2*w-v)/Q(3)
    assert 0 <= s <= 1 and 0 <= t <= 1
    assert point(zero,s,t)[1:] == (L+h*v,L+h*w)
    return s,t


def events(u, queries):
    # Three edges/diagonals plus one vertical per requested coordinate
    # and one central vertical. Each event has at most eleven readings.
    vs = defaultdict(set)
    vs[mid].add(mid)
    for v,w in queries:
        s,t = coords(v,w)
        vs[s].add(t)
    for t in [zero,one]:
        yield point(u,zero,t),point(u,one,t),set(vs) | {zero,one}
    yield point(u,zero,zero),point(u,one,one),{zero,Q(1,3),mid,one}
    for s, ts in sorted(vs.items()):
        yield point(u,s,zero), point(u,s,one), ts | {zero,one}


def stencil(u,v,w):
    yield from events(u,[(v,w),(zero,zero),(one,zero)])
    yield from events(zero,[(u,zero),(u,one)])


def dust_event(start,end,knots):
    # Zero mixed block. For a boost along e1 the shifts in the
    # other two negative sectional curvatures have ratio 1, 2 or 1/2.
    a,b,c = start
    da,db,dc = (y-x for x,y in zip(start,end))
    assert da==0 and db>0 and dc>0
    assert db/dc in (Q(1,2),1,2)
    rho = a+b+c
    assert rho>=Q(31,10) and abs(b-c)<=h
    p1 = rho/10
    zmax = (db+dc)/(rho+p1)
    assert zmax/(1+zmax)<Q(4,25)
    A2,A3 = c-dc/zmax, b-db/zmax
    A1 = -(b+c+A2+A3+3*rho/5)/2
    A = [A1,A2,A3]
    P = [A[i]-sum(A)-start[i] for i in axes]
    assert P[0]==p1 and sum(P)==7*rho/10
    assert min(P)>0
    # one rest stream and three opposite pairs each at speed^2 = 4/5
    weights = [p/Q(4,5)/2 for p in P]
    rest = rho-2*sum(weights)
    assert rest==rho/8 and min(weights)>0
    for t in sorted(knots):
        z = zmax*t
        actual = (a,(1+z)*b-z*A3,(1+z)*c-z*A2)
        target = (a,b+db*t,c+dc*t)
        assert target==actual
        assert rho+(rho+P[0])*z == sum(actual)
        yield tuple(sorted(target)), sum(actual), 1 if not t else 2



def verify_dual(u,v,w,cases):
    # Build a dual certificate as a linear combination of observed
    # interpolation errors. Eliminating all intermediate labels gives
    # target minus an affine function of the anchor diagonal.
    allowed={(a,b,r) for a,b,knots in cases for r in knots}
    coef=defaultdict(Q)
    def chord(scale,a,b,r):
        if not scale or r in (0,1):
            return
        assert (a,b,r) in allowed
        coef[a,b,r]+=scale
    def pair(scale,x,y,z):
        s,t=coords(y,z)
        q=lambda a,b:point(x,a,b)
        if s==t==Q(1,3):
            chord(scale,q(0,0),q(1,1),s)
            return
        def bilinear(c,i,j):
            chord(c,q(i,0),q(i,1),j)
            chord(c*(1-j),q(0,0),q(1,0),i)
            chord(c*j,q(0,1),q(1,1),i)
        bilinear(scale,s,t)
        m=s+t-2*s*t
        chord(2*m*scale,q(0,0),q(1,1),mid)
        bilinear(-2*m*scale,mid,mid)
    pair(1,u,v,w)
    pair(1-v-w,0,u,0)
    pair(v+w,0,u,1)
    pair(v+w-1,u,0,0)
    pair(-v-w,u,1,0)
    raw=defaultdict(Q)
    def term(a,k):
        raw[tuple(sorted(a))]+=k
    for (a,b,r),c in coef.items():
        term(a,-c*(1-r))
        term(b,-c*r)
        term([l+(h-l)*r for l,h in zip(a,b)],c)
    term([L+h*i for i in (u,v,w)],-1)
    f=(2+u+v+w)/6
    term(point(0,0,0),1-f)
    term(point(0,1,1),f)
    assert all(v==0 for v in raw.values())
    cost=sum(map(abs,coef.values()))
    assert cost<=Q(83,3)
    return cost

def finite_examples():
    # Nine test values per coordinate, all rational.
    mesh = [Q(j,8) for j in range(9)]
    nevents,nread,largest,maxcost = 0,0,0,0
    f = defaultdict(list)
    for u,v,w in product(mesh,repeat=3):
        cases=list(stencil(u,v,w))
        assert len(cases)<=13
        maxcost=max(maxcost,verify_dual(u,v,w,cases))
        count = 0
        nevents += len(cases)
        for start,end,knots in cases:
            for label,energy,n in dust_event(start,end,knots):
                assert n in (1,2)
                count += n
                f[label].extend([energy]*n)
        assert count<=13*11
        largest=max(largest,count)
        nread += count
    assert all(max(z)==min(z) for z in f.values())
    print("Rational targets",len(mesh)**3,"comparison events",nevents,"energy readings",nread)
    print("Largest comparison count for one target",largest,"distinct labels",len(f))
    print("Largest exact dual certificate cost on this mesh",maxcost,"proven ceiling",Q(83,3))
    # One drifted reading in otherwise identical data has minimax error at least half its drift.
    repeated = next(group for group in f.values() if len(group)>=2)
    repeated[-1] += mid
    assert (max(repeated)-min(repeated))/2==Q(1,4)
    print("Same label with energy gap 1/2 forces worst error at least 1/4.")


def bound():
    # All allowances expressed as multiples of the individual energy error.
    interp = Q(2)
    centre = interp + 2*interp
    corner = 2*centre
    weight = 2-Q(4,9)
    assert weight == Q(14,9)
    total = 1+9*interp+2*weight*corner
    assert (interp,corner,total)==(2,12,Q(169,3))
    # All three stresses positive. Worst diagonal imbalance
    # |P2-P3|/rho <= 2h/(3.1) + 11/30.
    assert 2*h/Q(31,10)+Q(11,30)<Q(3,5)
    print("Error coefficients for interpolation, corner, energy",interp,corner,total)
    print("At speed 1/10 with energy and eigenvalue error 1e-6 and |a|=1")
    err = (total+3)/10**6
    v=Q(1,10)
    report=[err,err*(1-v*v)/(2*v),err*(2-v*v)/(v*v),err*(1-v*v)/(v*v)]
    print("00, 0i, ii and ij bounds",*(f"{float(x):.9f}" for x in report))
    # Isotropic target, central eigenvalue 1.15, pressure rho/10 in every direction.
    D=Q(23,20)
    R=3*D
    d=D+v*v/(1-v*v)*(R+R/10)/2
    assert L<D<d<L+h
    # Change in trace along the anchor diagonal.
    assert (point(0,one,one)[1]-point(0,zero,zero)[1])*2==6*h
    # Finite energy regularity does not bound the second derivative.
    print("Second derivative magnitude of amplitude 1e-6 cosine at its peak",
          *(Q(n*n,10**6) for n in (1000,10000,100000,1000000)))


if __name__=='__main__':
    bound()
    finite_examples()

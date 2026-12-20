"""Exact checks for Quantum.md. Run python -B Quantum.py with FaceGeometry.py."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from FaceGeometry import geometry


def effect(s, x, y, z):
    # Coordinates of (s I + x X + y Y + z Z) / 2.
    assert s >= 0 and s*s >= x*x+y*y+z*z
    return s, x, y, z


def prob(a, axis, sign):
    return (a[0]+a[axis]*sign)/2


def meters():
    # For a phase meter with trace s and contrast v, each outcome
    # can be split into two guesses using the signed z component h.
    for s,v,h0,h1,guess in [
        (Q(1),Q(0),Q(1),Q(1),Q(1)),
        (Q(1),Q(3,5),Q(4,5),Q(4,5),Q(9,10)),
        (Q(13,14),Q(6,7),Q(5,14),Q(9,14),Q(3,4)),
    ]:
        joint={}
        for m,t,h in [(1,s,h0),(-1,2-s,h1)]:
            assert h*h == t*t-v*v
            for g in [-1,1]:
                joint[m,g]=effect(t/2,m*v/2,Q(0),g*h/2)
        assert tuple(map(sum,zip(*joint.values())))==(2,0,0,0)
        p={}
        for axis,b in product([1,2,3],[-1,1]):
            p[axis,b]=sum(prob(joint[1,g],axis,b) for g in [-1,1])
            assert p[axis,b]==prob((s,v,0,0),axis,b)
        differences=[p[i,1]-p[i,-1] for i in [1,2,3]]
        assert differences==[v,0,0]
        recovered=sum(prob(joint[m,g],3,g) for m,g in joint)/2
        assert recovered==guess and 2*(2*recovered-1)==h0+h1
        print("X pair",p[1,1],p[1,-1],"branch gap",differences[2],
              "phase gap",v,"optimal guess",recovered)
    a=effect(Q(1),Q(0),Q(0),Q(1))
    assert prob(a,1,1)==prob(a,1,-1)==Q(1,2)
    assert prob(a,3,1)==1 and prob(a,3,-1)==0
    print("Diagonal branch meter: branch gap 1, phase gap 0, optimal guess 1")


def rectangles():
    def f(i):
        return 2*(i==0)-(abs(i)==1)
    for q in range(2,40):
        for n in (q,q+1):
            assert max(abs(sum(f(i+j) for i in range(n)))
                       for j in range(-n-1,3))==1
        sums=[]
        for bits in product((0,1),repeat=3):
            value=(-1)**sum(bits)
            for b in bits:
                value*=sum(f(i) for i in range(b,q+1))
            sums.append(value)
        assert sums==[1]*8 and sum(sums)==f(0)**3
    print("Eight rectangles: sharp factor 8 for q = 2 through 39")


def widths():
    ws=tuple(range(2,15))
    def masks(orders):
        return {sum(1<<i for i,w in enumerate(ws) if any(w%d==0 for d in ds))
                for ds in combinations_with_replacement(orders,3)}
    primes=masks((2,3,5,7,11,13))
    orders=masks(ws)
    cases=0
    for size in range(1,6):
        for subset in combinations(ws,size):
            bits=sum(1<<(w-2) for w in subset)
            fails=any(m&bits==bits for m in primes)
            assert fails==any(m&bits==bits for m in orders)
            if size<=3:
                assert fails
            if size==4:
                assert fails==any(gcd(a,b)>1 for a,b in combinations(subset,2))
            cases+=1
    print("Width lists checked against 3-axis mode orders:",cases)


def hidden_geometry():
    # A real periodic potential. Every covered width contains an
    # entire period in one direction with zero sum there.
    periods=(2,3,5)
    sites=list(product(*(range(p) for p in periods)))
    def jump(x,j,n):
        return x[:j]+((x[j]+n)%periods[j],)+x[j+1:]
    def phi(x):
        a=1
        for i,p in zip(x,periods):
            a*=int(i%p==0)-int(i%p==1)
        return a
    def h(x,i,j):
        return int(i==j)*phi(x[1:])
    G=geometry(h)[2]
    field={}
    for x in sites:
        expected=-2*sum(phi(jump(x,j,2))-2*phi(jump(x,j,1))+phi(x)
                        for j in range(3))
        for i,j in product(range(4),repeat=2):
            assert G((0,)+x,i,j)==expected*int(i==j==0)
        field[x]=expected
    assert sum(field.values())==0 and max(field.values())>0
    for q in (2,3,5,6,7):
        data=field
        for j in range(3):
            data={x:sum(data[jump(x,j,k)] for k in range(q)) for x in sites}
        assert any(data.values())==(q==7)
    print("Periodic geometric test: 480 entries, all starts. Widths 2,3,5,6 blind. Width 7 detects.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    meters()
    rectangles()
    widths()
    hidden_geometry()

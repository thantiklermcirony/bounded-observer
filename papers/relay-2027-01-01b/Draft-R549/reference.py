"""Exact finite checks. All scores are synthetic."""
from fractions import Fraction as F
from itertools import combinations, product

def variants(q):
    for a in range(q+1):
        for b in range(q+1-a):
            for c in range(q+1-a-b):
                yield (a,b,c,q-a-b-c)

def grid():
    # Distinct component tables may agree on q. If q's eigenvalue
    # multiplicities differ, generate examples on C4^m, with coordinate
    # j appearing m_j times. The q operation uses the listed powers of generators.
    pairs=ties=0
    for d in range(2,11):
        for ms in variants(d):
            for signs in [(1,1,1,1),(1,-1,0,1),(0,0,0,0)]:
                orbits={}
                for n in product(*(range(x+1) for x in ms)):
                    v=tuple(2*y-x for y,x in zip(n,ms))
                    key=min(v,tuple(-x for x in v))
                    b=abs(sum(s*x for s,x in zip(signs,v)))
                    a=sum(x for s,x in zip(signs,ms) if s==0)
                    orbits[key]=(b,d*d+a*a-b*b)
                for (b,e),(c,f) in combinations(orbits.values(),2):
                    assert b+c<=2*(d-1)
                    assert e+f>=4*(d-1)
                    pairs+=1
                    ties+=int(e+f==4*(d-1))
    print("Orbit pairs",pairs,"at equality",ties)
    assert ties>0

def sharp():
    count=0
    for d in range(2,51):
        D=F(4*(d-1),d*d)
        def trace(flips,power):
            return (F([1,0,-1,0][power%4]),
                    F((d-2*flips)*[0,1,0,-1][power%4],d))
        assert all(trace(0,k)[0]==trace(1,k)[0] for k in range(4))
        for j in range(50):
            p=F(j,100)
            pair=-(1-p)*trace(0,1)[1]**2-p*trace(1,1)[1]**2
            assert p==(1+pair)/D and 2*(1+pair)<D
            count+=1
    print("Sharp C4 examples",count)
    assert (1+F(-99,100))/F(7,16)==F(4,175)
    print("Eight levels, hypothetical score -99/100, minority bound 4/175")

def compatibility():
    for j in range(51):
        p=F(j,100)
        pair=-(1-p)
        # Y+Y and Y+Y* have the same reading for these imaginary traces.
        V=(1-p)-pair**2
        assert 1-4*V==(1-2*p)**2
        assert 1-2*p>=0 and 1+pair==p
        for t in range(101):
            defect=F(t,100)
            if defect<F(1,2):
                assert (V<=defect*(1-defect))==(defect>=p)
    print("Two-level sharp compatibility cases 51, including V=1/4 and minimum pair -1/2")

def physical_difference():
    # Two settings share all singleton powers. The joined operation x^2
    # is -I for either one, while two copies in a bag expose the setting.
    b=(F(1),F(0))
    pair=-sum(x*x for x in b)/2
    four=sum(x**4 for x in b)/2
    assert pair==F(-1,2) and four==F(1,2) and pair*pair==F(1,4)
    print("Joined x^2 -1, separated pair",pair,"four",four,"fixed forecast",pair*pair)

if __name__=="__main__":
    physical_difference()
    compatibility()
    grid()
    sharp()

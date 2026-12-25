"""Finite exact tests for Late.md. No input measurements."""
from fractions import Fraction as Q

def lower(a,c):
    z = 1-c/(4*a)
    assert a <= z <= 1
    return [(z,a/z),(Q(0),1-a/z)]

def prob(data):
    return tuple(sum(w*f(z) for z,w in data) for f in (
        lambda z:z,lambda z:4*z*(1-z),lambda z:z*(3-4*z)**2))

checks = 0
for j in range(1,50):
    a = Q(j,50)
    for k in range(51):
        c = 4*a*(1-a)*k/50
        lo,hi=(c-a)**2/a,1-(c-1+a)**2/(1-a)
        assert prob(lower(a,c)) == (a,c,lo)
        assert prob([(1-z,w) for z,w in lower(1-a,c)]) == (a,c,hi)
        assert hi-lo == c*(4-c/(a*(1-a))) >= 0
        checks += 1
print(checks,"stationary triples, both sharp endpoints and interval widths.")

for d in range(2,41):
    # V maps (position, label, sign) to another signed basis state.
    for dual in (True,False):
        n = d if dual else d+1
        def step(x,m):
            i,b,s=x
            return ((i+m)%n,b,s*(-1)**(b*((i+m)//n)))
        def pulse(x):
            i,b,s=x
            return (i,1-b,s) if dual else (i,b,s*(-1 if i==d else 1))
        def event(x,j):
            r=step(pulse(x),j)
            t=pulse(step(x,j))
            assert r[:2]==t[:2]
            return int(r[2]!=t[2])
        initial=(0,0,1)
        assert [event(initial,j) for j in range(d+1)] == [0]*d+[1]
        assert (step(initial,d)==initial)==dual
        for j in range(1,d):
            assert event(step(initial,j),d-j)==1
            for i in range(j):
                assert event(step(initial,i),d-j)==0
print("d=2..40, both cycles and every pairwise remaining-wait test.")
e = Q(1,1000)
assert 8**2*4*e < 1 and 1-8*e==Q(992,1000)
print("At d=8, e=f=0.001, distinct phases >=9. Stage distances >=0.992.")

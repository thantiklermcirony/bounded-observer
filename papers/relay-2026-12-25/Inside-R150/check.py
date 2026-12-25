"""Finite time of flight, completely rational. No experimental data."""
from fractions import Fraction as F
from random import Random

def bounce(L,u,D,w,j,t,lag,rate,zero):
    # lab x=u*t, target x=D+w*t, outward speed j, return speed L.
    meet=(D+(j-u)*t)/(j-w)
    assert u*t+j*(meet-t)==D+w*meet
    send=meet+lag
    receive=(D+(w-L)*send)/(u-L)
    assert D+w*send+L*(receive-send)==u*receive
    assert t<meet<=send<receive
    return rate*receive+zero

def compare(L,c,R,u,D,w,t,dt,lags,rate,zero):
    def slope(j,lag):
        stamps=[bounce(L,u,D,w,j,a,lag,rate,zero) for a in (t,t+dt)]
        return (stamps[1]-stamps[0])/(dt*rate)
    A=slope(R,lags[0])
    B=slope(c,lags[1])
    def k(v):return (R-v)*(c-L)/((R-c)*(v-L))
    assert A*k(w)==k(u)
    assert B*(k(w)-1)==k(u)-1
    if w==u:
        assert A==B==1
    else:
        assert B!=A and (B-1)/(B-A)==k(w)
        assert A*(B-1)/(B-A)==k(u)
        for r,s in ((A*(B-1)/(B-A),u),((B-1)/(B-A),w)):
            assert (R*(c-L)+r*L*(R-c))/(c-L+r*(R-c))==s
    return A,B

def tests():
    rng=Random(150)
    for i in range(1000):
        L,u,w,c,R=sorted(F(x,21) for x in rng.sample(range(-128,128),5))
        if i%2:u,w=w,u
        if i%10==0:w=u
        lags=[F(rng.randrange(6),8),F(rng.randrange(8),7)]
        A,B=compare(L,c,R,u,F(10000),w,F(0),F(1,2),lags,F(5,3),F(-80))
        # A change of spatial drift and positive space/time units.
        a,b,h=F(2,5),F(3,7),F(4,9)
        f=lambda v:(a*v+h)/b
        assert (A,B)==compare(f(L),f(c),f(R),f(u),10000*a,f(w),F(0),b/2,
                               [b*q for q in lags],F(8,7),F(190))
    print('1000 paired echo records with delays, transformed again in different units and drift')
    L,c,R,u,D,w=-F(4,3),F(2,3),F(4,3),F(0),F(4),F(4,9)
    for j in (R,c):
        times=[bounce(L,u,D,w,j,F(t),F(0),F(1),F(0)) for t in (0,1)]
        print('outbound',j,'| receive', *times)
    A,B=compare(L,c,R,u,D,w,F(0),F(1),(F(0),F(0)),F(1),F(0))
    print('return ratios',A,B,'| target index',(B-1)/(B-A),'| sender index',A*(B-1)/(B-A))
    assert (A,B)==(2,4)
    # A stationary relay with varying waits exactly matches all four stamps.
    # With separation 4 its two no-lag durations are 6 and 9.
    for j,first,second in ((R,3,4),(c,18,21)):
        for t,delay in enumerate((first,second)):
            assert (bounce(L,u,D,u,j,F(t),F(delay),F(1),F(0))==
                    bounce(L,u,D,w,j,F(t),F(0),F(1),F(0)))
    try:
        bounce(F(-1),F(1),F(1),F(0),F(2),F(0),F(1),F(1),F(0))
    except AssertionError:
        print('Control: rejected a delayed reply after receiver overtook relay')
    else:
        raise AssertionError('reply needed to travel backwards in time')
    print('Control: same four timestamps for a stationary target with changing waits')

def midpoint():
    # Verify finite secant recursion at independently warped sampled points.
    rng=Random(162)
    for trial in range(500):
        size=rng.randrange(5,60)
        n=rng.randrange(1,10)
        f,g=[{0:0} for i in range(2)]
        for i in range(1,size+1):
            for v in (f,g):v[i]=v[i-1]+rng.randint(1,8)
        delta=abs(f[size]-g[size])
        bound=max(f[size],g[size])
        for a,b in ((f,g),(g,f)):
            x=rng.randrange(size+1)
            initial=x
            for _ in range(n):
                h=min(x,size-x)
                if not h:break
                delta=max(delta,abs(a[x]-a[x-h]-b[h]),abs(a[x+h]-a[x]-b[h]))
                x=x+h if x==h else x-h
            err=abs(F(a[initial])-F(a[size]*initial,size))
            assert err<=2*delta+F(bound,2**n)
    print('500 finite secant bounds under independent clock distortions')

if __name__=='__main__':
    tests()
    midpoint()
    print('PASS')

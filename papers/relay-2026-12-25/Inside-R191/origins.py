"""R191. Exact finite counting checks and floating-point clock examples."""
from fractions import Fraction as F
from itertools import permutations,combinations
from math import prod,pi,sin,sqrt,exp,cos
from cmath import exp as cexp

def counts(ms,gains,k=1):
    n=sum(ms)
    total=sum(m*g**k for m,g in zip(ms,gains))
    q=tuple(F(n*m*g**k,total) for m,g in zip(ms,gains))
    D=sum((u-m)**2/m for u,m in zip(q,ms))/n
    assert D==F(n*sum(m*g**(2*k) for m,g in zip(ms,gains)),total**2)-1
    assert sum(q)==n
    return q,D

def compositions(n,r):
    for cuts in combinations(range(1,n),r-1):
        yield tuple(b-a for a,b in zip((0,)+cuts,cuts+(n,)))

def crowd(q,b):
    ans=0
    for p in permutations(range(b)):
        unseen=set(range(b))
        cycles=0
        while unseen:
            cycles+=1
            i=next(iter(unseen))
            while i in unseen:
                unseen.remove(i)
                i=p[i]
        inv=sum(y>x for i,x in enumerate(p) for y in p[:i])
        ans+=(-1)**inv*q**cycles
    assert ans==prod(q-j for j in range(b))
    return ans

if __name__=="__main__":
    total=0
    for n in range(2,15):
        m=n//2
        gap=F(1,m*(n-m))
        q,D=counts((m,n-m),(1+F(1,m),1-F(1,n-m)))
        assert q==(m+1,n-m-1) and D==gap
        for r in (2,3):
            for ms in compositions(n,r):
                for qs in compositions(n+r,r):
                    new=tuple(q-1 for q in qs)
                    if ms==new:continue
                    gains=tuple(F(q,m) for q,m in zip(new,ms))
                    got,defect=counts(ms,gains)
                    assert got==new and defect>=gap
                    total+=1
    print(total,"integer reallocations with two or three labelled blocks; sharp examples n=2..14")
    # Counts above include equal gains. In that case the labelled blocks refine the spectrum.
    for n in range(2,121):
        k=1
        while 2**k<=(n-1)**2:k+=1
        for m in range(1,n):
            for q in range(1,n):
                if q==m:continue
                ratio=F(q*(n-m),m*(n-q))
                if ratio<1:continue
                assert ratio.numerator**k>(n-1)**2
    print("Two-step numerator obstruction through 120 dimensions")
    q1,D1=counts((1,2),(4,1))
    q2,D2=counts((1,2),(4,1),2)
    assert q1==(2,1) and q2==(F(8,3),F(1,3))
    print("Counts after one and two steps:",*q1,"then",*q2,"defects",D1,D2)
    for q in (F(1,3),F(8,3),F(7,2),F(51,10)):
        b=int(q)+2
        val=crowd(q,b)
        assert val<0
        print("fractional count",q,"crowd",b,"signed result",val)
    for k in (1,2,8,64):
        assert counts((1,1),(1,0),k)==((2,0),1)
    for f in (1,12,408,13860):
        # Upper triangular similarity of a phase clock, b=1 and det(R)=1.
        def defect(t):
            tr=2+4*sin(pi*f*t)**2
            return 1-4/tr**2
        assert defect(1)==0 and abs(defect(1/(2*f))-8/9)<1e-12
        print(f"period alias f={f} defect at sqrt(2) {defect(sqrt(2)):.9g}, half-period {defect(1/(2*f)):.6f}")
    for n in range(2,51):
        d=.23
        rates=[d]+[-d/(n-1)]*(n-1)
        kappa=4*sum(x*x for x in rates)/n
        assert abs(sqrt((n-1)*kappa)/2-d)<1e-14
        assert max(abs(exp(x)-1) for x in rates)==exp(d)-1
    for t in (.1,.5,1,10):
        p=(1+exp(-t))/2
        assert abs((p*p+(1-p)**2)-(1+exp(-2*t))/2)<1e-14
        assert .5<(1+exp(-2*t))/2<1
    print("Curvature equality for n=2..50. Hidden-branch dephasing reduces purity.")
    for eta in (.2,.7,1):
        for s in (-2,0,.1,1.5):
            for T in (3,10,30):
                z=s+1j*eta
                Fz=sum(w/(x-z) for w,x in ((.3,-1),(.7,1)))
                # Integrate each damped scalar return on the finite interval.
                finite=sum(1j*w*(cexp((1j*(s-x)-eta)*T)-1)/(1j*(s-x)-eta)
                           for w,x in ((.3,-1),(.7,1)))
                assert abs(Fz-finite)<=exp(-eta*T)/eta+2e-15
    print("36 damped return transforms within finite-window bounds")

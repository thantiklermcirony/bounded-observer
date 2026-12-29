"""Finite-sample audit of the repeated physical test. Exact integer arithmetic."""
from fractions import Fraction as Q

def masses(n,p):
    a=p.numerator
    b=p.denominator-a
    x=b**n
    ans=[x]
    for h in range(n):
        x,r=divmod(x*a*(n-h),b*(h+1))
        assert not r
        ans.append(x)
    assert sum(ans)==p.denominator**n
    return ans

def minimax(n,p0,p1):
    assert 0<p0<p1<1
    a,b=masses(n,p0),masses(n,p1)
    A,B=sum(a),sum(b)
    above,below=A,0
    for t,(x,y) in enumerate(zip(a,b)):
        above-=x
        # declare finite on t successes with probability z
        if above*B<=(below+y)*A:
            z=Q((below+y)*A-above*B,x*B+y*A)
            assert 0<=z<=1
            err=(above+x*z)/A
            assert err==(below+y*(1-z))/B
            return err,t,z
        below+=y
    raise AssertionError()

def solve(p0,p1):
    lo,hi=0,1
    while minimax(hi,p0,p1)[0]>Q(1,20):
        lo,hi=hi,hi*2
    while hi>lo+1:
        mid=(lo+hi)//2
        if minimax(mid,p0,p1)[0]<=Q(1,20):
            hi=mid
        else:
            lo=mid
    e0=minimax(lo,p0,p1)[0]
    e,c,z=minimax(hi,p0,p1)
    assert e<=Q(1,20)<e0
    # A deterministic threshold at the same n or with a few extra trials.
    n=hi
    while True:
        a,b=masses(n,p0),masses(n,p1)
        A,B=sum(a),sum(b)
        upper,lower=A,0
        for t,(x,y) in enumerate(zip(a,b)):
            if 20*upper<=A:
                break
            upper-=x
            lower+=y
        if 20*upper<=A and 20*lower<=B:
            break
        n+=1
    return hi,e0,e,c,z,n,t,Q(upper,A),Q(lower,B)

def audit(D,m,kind):
    d=D if kind=="monitored" else 2*D
    J=K=m*d
    p0=Q(1,K)
    p1=Q(J-d,d*(J-1))
    if kind=="pair":
        p0,p1=Q(1,2),Q(1,2)+Q(K*p1-1,2*(K-1))
    n,e0,e,c,z,N,t,a,b=solve(p0,p1)
    print("D=%d %s J=K=%d p0=%s p1=%s"%(D,kind,K,p0,p1))
    print(" randomized n=%d err(n-1)=%.9f err(n)=%.9f tie=%d weight=%.9f"%
          (n,float(e0),float(e),c,float(z)))
    print(" fixed n=%d finite if >=%d errors %.9f %.9f total calls <=%d"%
          (N,t,float(a),float(b),N*(J+K-2)))

if __name__=='__main__':
    assert __debug__
    audit(4,4,"monitored")
    for D in (1,2,4,8,16,32):
        audit(D,4,"register")
    for D in (1,2,4):
        audit(D,4,"pair")
    hi,prev,curr,c,z,n,t,a,b=solve(Q(1,16)+Q(1,100),Q(1,5)-Q(1,100))
    print("D=4 monitored, J=K=16, allowance .01. Rounds %d threshold %d errors %.9f %.9f calls %d"%(n,t,float(a),float(b),30*n))
    print("All thresholds and errors compared to 1/20 as exact fractions.")
    print("Fixed protocols with independent controller settings. No laboratory runs.")

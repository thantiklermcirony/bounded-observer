"""R301. Exact arithmetic checks for the two rank blocks and sharp variance."""
from fractions import Fraction as F
from math import sqrt

def ranks_test(q,d):
    bad=[]
    margins=[]
    for t in range(1,d):
        # Minimum number of dimensions in a strictly above-mean top block.
        need=sum(q)*t//d+1
        a=[max(0,r+t-d) for r in q]
        assert sum(a)<=need
        # Separable convex cost with nonnegative increasing marginal costs.
        while sum(a)<need:
            step,j=min((2*a[j]+1+d-t-r,j) for j,r in enumerate(q)
                       if a[j]<min(r,t))
            assert step>0
            a[j]+=1
        gap=sum(x*(d-t-r+x) for x,r in zip(a,q))-t*(d-t)
        margins.append(gap)
        if gap<=0:bad.append(t)
    return min(margins),bad

def main():
    d=252
    h=188
    r=[210,210,120,120,45,45,10]
    high=[146,146,88,88,45,45,10]
    low=[64,64,32,32,0,0,0]
    assert all(a+b==c for a,b,c in zip(high,low,r))
    assert sum(low)==3*64 and sum(high)==3*h+4
    assert sum(r)==760 and sum(r[3:])==220
    c=F(d,d+sum(r))
    assert 1-4*c==F(1,253)
    print("Joint kernel at least",d-sum(r[3:]),"shortfall",1-4*c)
    gap,bad=ranks_test(high,h)
    assert gap==1 and not bad
    print("Strict high-block dimension checks",h-1,"smallest margin",gap)
    # High and low excess inequalities for any rank split at a stationary minimum.
    for size in range(1,d+1):
        excess=max(4,size-184)
        assert F(excess**2,size)>=F(16,188)
        assert (F(excess**2,size)==F(16,188))==(size==188)
    avg=F(sum(r),d)
    L=[F(3)]*64+[F(142,47)]*h
    y=[1-c*t for t in L]
    assert min(y)>0 and sum(y)==d*c
    spread=sum((a-avg)**2 for a in L)
    assert spread==F(16,188)-F(16,252)
    var=spread/(d*(d+1))
    assert var==F(64,47*63*252*253)
    print("Silent eigenvalues",max(y),min(y),"mean",c)
    print("Relative variance",var,"relative SD %.12f"%sqrt(var))
    print("Absolute SD %.12f or %.10f percentage points"%(float(c)*sqrt(var),100*float(c)*sqrt(var)))
    for name,m in zip(['a','b','ab','c','ac','bc','abc'],r):
        print("%s rank %d mean %.9f relative SD %.9f"%(name,m,float(c)*m/d,sqrt((d/m-1)/(d+1))))
    # A simpler nonoptimal commuting construction for the seven light projections.
    n=[0]*252
    j=0
    for m in r:
        for i in range(m):
            n[j%d]+=1
            j+=1
    assert n.count(3)==248 and n.count(4)==4
    print("Commuting light construction, relative SD of silence %.12f"%
          sqrt(sum((x-avg)**2 for x in n)/(d*(d+1))))
if __name__=='__main__':
    main()

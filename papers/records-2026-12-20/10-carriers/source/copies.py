"""Kinematic opening with identical coasting carriers.
Every initial carrier has p along one axis, rest energy 2, limiting speed 1.
Only opposite-charge daughters in the table. All momenta are model units.
"""
import csv
import math
from threshold import bisect,fast,slow,A


def global_critical(n,d=2):
    # n parents sharing the recoil, d identical daughter masses.
    x=bisect(lambda x:d*d*x*x*(1+A+2*A*x)-4*n*n,0.,2.*n)
    r=d*math.sqrt((1+2*x)/(1-A))
    return (1+A*x)*r/n


def optimum(p,n,d=2):
    r=bisect(lambda k:A*k/slow(k,d)-(p-k/n)/fast(p-k/n),0.,p*n)
    # Rationalized n times the change of energy per parent.
    free=(2*p-r/n)*r/(fast(p)+fast(p-r/n))
    return r,free-slow(r,d)


def first(p):
    if p/fast(p)<=.8:
        return 0
    n=1
    while p < global_critical(n):
        n*=2
    lo,hi=0,n
    while hi-lo>1:
        mid=(lo+hi)//2
        if p<global_critical(mid):
            lo=mid
        else:
            hi=mid
    assert optimum(p,hi)[1]>0
    if lo:
        assert optimum(p,lo)[1]<0
    return hi


def share(p,n,k):
    # Even n. Offset half of the recoil carriers in each transverse
    # direction, leaving the total momentum unchanged.
    q=p-k/n
    e=slow(k,2)
    v=p/fast(p)
    delta=v*k-e
    g=k*(2*p-k/n)/(fast(p)+fast(q))-e
    assert 0<=delta-g+2e-12<=k*k/(4*n)+4e-12
    if g<=0:
        return delta,g,None,None,None
    # E(q,h)^2 = E(q,0)^2 + h^2
    h=math.sqrt((g/n)*(2*fast(q)+g/n))
    final=n*math.hypot(fast(q),h)+2*slow(k/2,1)
    error=abs(n*fast(p)-final)
    assert error<1.e-8 and abs(q*n+k-p*n)<1.e-9
    assert n*h/math.hypot(fast(q),h)>0
    return delta,g,h,math.hypot(h,k/n),error


def run():
    rows=[]
    ns=[1,2,3,4,5,6,8,10,16,20,32,64,128,256,1024,4096,16384,65536]
    thresholds=[global_critical(n) for n in ns]
    assert all(a>b>8/3 for a,b in zip(thresholds,thresholds[1:]))
    for p in [2.,8/3,2.7,2.8,3.,3.5,4.,5.,6.,8.]:
        f=first(p)
        print("Momentum %.8f  minimum count %s"%(p,f or 'never'))
        for n,pc in zip(ns,thresholds):
            k,g=optimum(p,n)
            assert (p>pc)==(g>0)
            kstar,at=optimum(pc,n)
            assert abs(at)<1.e-8 and kstar>0
            rows.append([p,p/fast(p),n,pc,f if f else 'never',k,g,
                         *(share(p,n,10) if n%2==0 else [None]*5)])
    with open('copies.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['p','speed','copies','threshold_per_copy','minimum_copies','opt_transfer',
                    'opt_surplus','limit_at_10','margin_at_10','sideways','kick','error'])
        w.writerows(rows)
    print("PASS  180 fronts, fixed pair momentum 10 for even groups.")


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    run()

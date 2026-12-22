"""Ordered energy sums, exact preservation scores and constructions at every tick count."""
from fractions import Fraction as Q
from math import gcd, prod, log2
from collections import Counter, defaultdict
from itertools import product
regular=[1,3,5,7]
sparse=[7,11,17,19]
separated=[13,15,25,27]
compact=[3,5,9,17]
def labels(lines):
    n=2*len(lines)
    a=sorted([(x+n-1)//2 for x in lines+[-b for b in lines]],key=lambda z:z%n)
    assert all(x%n==j and a[-1-j]+x==n-1 for j,x in enumerate(a))
    return a
def groups(a):
    n=len(a)
    assert all(x%n==j for j,x in enumerate(a))
    rows=defaultdict(set)
    for x in a:
        for j,y in enumerate(a):
            rows[x+y].add(j)
    assert sum(map(len,rows.values()))==n*n
    return dict(rows)
def period(n,S):
    return {t for t in range(n) if all((j+t)%n in S for j in S)}
def counts(a):
    n=len(a)
    hist=Counter()
    hits=Counter()
    single=0
    for s,S in groups(a).items():
        H=period(n,S)
        r=len(S)
        assert r%len(H)==0 and n%len(H)==0
        assert H==set(range(0,n,n//len(H)))
        single+=r*r
        hist[len(H)]+=r
        for t in H:hits[t]+=r
    assert all(hits[t]<=n*gcd(n,t) for t in range(n))
    assert sum(hits.values())==sum(k*v for k,v in hist.items())
    return hist,Q(single,n**3),Q(sum(hits.values()),n**3)
def factor(n):
    a=[]
    for p in range(2,n+1):
        k=0
        while n%p==0:
            n//=p;k+=1
        if k:a.append((p,k))
        if n==1:break
    return a
def bound(n):
    u=Q(sum(gcd(n,t) for t in range(n)),n*n)
    v=prod(1+k*Q(p-1,p) for p,k in factor(n))/n
    assert u==v
    return u
def build(n):
    # Chinese remainder idempotents isolate the prime powers.
    z=[0]*n
    high=0
    for p,k in factor(n):
        q=p**k
        r=n//q
        e=r*pow(r,-1,q)
        for j in range(k):
            wt=(e*p**j)%n
            wt+=n*max(0,(2*high-wt)//n+1)
            assert wt>2*high
            high+=(p-1)*wt
            z=[x+wt*((i//p**j)%p) for i,x in enumerate(z)]
    step=gcd(*z)
    assert gcd(step,n)==1
    a=sorted([x//step for x in z],key=lambda x:x%n)
    assert all(x%n==j for j,x in enumerate(a)) and gcd(*a)==1
    return a
def information(n,hist):
    return sum(w*log2(h) for h,w in hist.items())/n**2
def meter(n,hist,k):
    return Q(sum(w*min(h,k) for h,w in hist.items()),n**3)
def sweep():
    print('Positive lines   h counts    unrestricted    preserving    bits    scores at 0..3 clean bits')
    for w in [regular,sparse,separated,compact]:
        h,u,v=counts(labels(w))
        print(w,dict(sorted(h.items())),u,v,'%.6f'%information(8,h),
            [str(meter(8,h,k)) for k in [1,2,4,8]])
    for n in range(2,97):
        h,p,r=counts(build(n))
        cap=sum(log2(p)*(1-p**(-k))/(p-1) for p,k in factor(n))
        assert abs(information(n,h)-cap)<1e-10
        assert r==bound(n)
        assert counts(list(range(n)))[2]==Q(2*n-1,n*n)
        if n in [3,4,6,8,9,10,12,16,24,30,32,60,64,96]:
            print('n=%2d AP=%10s optimum=%8s   information %.6f'%(n,Q(2*n-1,n*n),r,cap))
    print('All constructive scores and information ceilings matched for n=2..96.')
    results=[]
    for t in product(range(-2,3),repeat=4):
        p=[abs(1+2*i+16*j) for i,j in enumerate(t)]
        if gcd(*p)>1:continue
        h,u,v=counts(labels(p))
        assert Q(15,64)<=v<=Q(5,16)
        results.append((v,u,sum(b*b for b in p),sorted(p)))
    full=[row for row in results if row[0]==Q(5,16)]
    print(len(results),'primitive labelled choices,',len(full),'maximisers in the search window.')
    print('Least sum of squared positive lines among these',min((e,p) for _,_,e,p in full))
    # Any improvement or tie on 404 needs every |w| <=20, so all candidates lie in the window.
    assert min(e for _,_,e,p in full)==404<21**2
    assert {tuple(p) for _,_,e,p in full if e==404}=={tuple(compact)}
    print('Unique least squared speed among symmetric primitive eight-tick maximisers, up to sorting.')
if __name__=='__main__':sweep()

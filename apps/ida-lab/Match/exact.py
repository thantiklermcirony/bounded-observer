"""Exact fixed-visit interval for a fair random timing trial, equal recommendation counts
within every informative group. No human IDA observations are included.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb,log,sqrt
from itertools import product
from check import audit,load_counts
import sys

def upper_count(n,r):
    """Number of length-n sign sequences with sum at least r."""
    k=(n+r+1)//2
    if k>n:return 0
    if k<=0:return 1<<n
    if k<=n//2:return (1<<n)-upper_count(n,2*(n-k+1)-n)
    val=term=comb(n,k)
    for i in range(k,n):
        term=term*(n-i)//(i+1)
        val+=term
    return val

def lower(d,s):
    """Smallest j left after upper-tail tests of size 1/40."""
    if abs(s)>d or (s-d)%2:raise ValueError('Impossible sign total.')
    left,right=-d,s
    while left<right:
        j=(left+right)//2
        n=d-abs(j)
        if 40*upper_count(n,s-j) <= (1<<n):
            left=j+1
        else:right=j
    return left

def interval(rows):
    N,cap,lo,hi,_,_=audit(rows)
    groups={}
    for g,p,a,n,y,m in rows:
        c=groups.setdefault(g,[0,0])
        c[p]+=n
    if any(x*y and x!=y for x,y in groups.values()):
        raise ValueError('Each group must be constant or exactly half early.')
    d=int(2*N*cap)
    assert d==2*N*cap
    return F(lower(d,int(2*N*lo)),2*N),F(-lower(d,-int(2*N*hi)),2*N)

def selftest():
    for d in range(23):
        bounds={s:(lower(d,s),-lower(d,-s)) for s in range(-d,d+1,2)}
        for plus in range(d+1):
            for minus in range(d+1-plus):
                j=plus-minus
                n=d-plus-minus
                fail=sum(comb(n,k) for k in range(n+1)
                         if not bounds[j+2*k-n][0]<=j<=bounds[j+2*k-n][1])
                assert fail*20<=1<<n
        for s in bounds:
            for j in range(-d,s):
                maxp=max(F(sum(comb(n,k) for k in range(n+1) if j+2*k-n>=s),1<<n)
                         for n in range(d-abs(j),-1,-2))
                assert (maxp<=F(1,40))==(j<bounds[s][0])
    print('All compositions, attainable scores and upper-tail decisions through D=22 passed.')
    tab=load_counts(Path(__file__).with_name('example.csv'))
    print('Synthetic example, exact 95% interval in pp:',*(float(100*x) for x in interval(tab)))
    # Pass patterns from the archived reference audit. NO outcomes measured.
    sizes=[86,1,16,1,2,2,1]
    d=sum(x for x in sizes[1:] if x%2==0)
    N=sum(sizes)
    cap=F(d,2*N)
    print('Archive pattern sizes',sizes,'maximally split active rows',d)
    print('Ceiling %.4f pp. Best generic lower endpoint %.4f pp.' %
          (100*cap,100*(float(cap)-sqrt(float(cap)*log(40)/N))))
    for s in (20,18,16,14,0):
        print('Hypothetical S=%2d, exact 95%% interval in pp [%+.4f, %+.4f]' %
              (s,100*lower(d,s)/(2*N),-100*lower(d,-s)/(2*N)))
    assert lower(20,20)==15
    # A missing observation can only widen the set.
    incomplete=[(g,p,a,n,y-1,1) for g,p,a,n,y,m in tab]
    l,h=interval(tab)
    l1,h1=interval(incomplete)
    assert l1<=l<=h<=h1
    try: interval([(g,p,a,n+p,y,m) for g,p,a,n,y,m in tab])
    except ValueError:pass
    else:raise AssertionError('imbalanced recommendation group accepted')

if __name__=='__main__':
    if len(sys.argv)==1:selftest()
    elif len(sys.argv)==2:
        print('Exact 95% interval in pp:',*(float(100*x) for x in interval(load_counts(sys.argv[1]))))
    else:raise SystemExit('python exact.py [counts.csv]')

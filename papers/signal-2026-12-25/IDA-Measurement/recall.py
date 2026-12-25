"""Exhaustive check of optimal storage when the availability of a cue
is independent and is announced only at retrieval. Exact integers throughout."""
from itertools import product
from fractions import Fraction as F
from math import ceil
if not __debug__:raise RuntimeError("assertions required")
def best(masses,words):
    bins={}
    for p,v in zip(masses,words):
        bins[v]=max(bins.get(v,0),p)
    return sum(bins.values())
def code(n,d,v):return [(i%d,(i//d)%v) for i in range(n)]
checks=0
for n in range(1,7):
    for d,v in [(1,1),(1,3),(2,1),(2,2),(2,3),(3,2)]:
        alph=list(product(range(d),range(v)))
        priors=[list(range(n,0,-1)),[1]*n,[(n+1-i)**2 for i in range(n)]]
        for p in priors:
            def vals(x):return best(p,[i for i,j in x]),best(p,x)
            bound=sum(p[:d]),sum(p[:d*v])
            assert vals(code(n,d,v))==bound
            for x in product(alph,repeat=n):
                a,b=vals(x)
                assert a<=bound[0] and b<=bound[1]
                checks+=1
print(checks,'weighted encodings passed both component bounds')
def recall(k,d,v,q):
    return (q*min(d,k)+(1-q)*min(d*v,k))/k
def levels(k,v,q,r):
    if q==0:return max(1,ceil(k*r/v))
    return max(1,ceil(k*r/(q+(1-q)*v)),ceil(k*(r+q-1)/q))
for k,v,b,r in product(range(1,41),range(1,12),range(11),range(1,11)):
    q=F(b,10)
    target=F(r,10)
    d=levels(k,v,q,target)
    assert 1<=d<=k and recall(k,d,v,q)>=target
    if d>1:assert recall(k,d-1,v,q)<target
print(40*11*11*10,'uniform threshold checks passed')
print('16 tasks, 16 possible notes, success target 95%')
for q in [F(1),F(1,2),F(1,5),F(1,10),F(1,20),F(0)]:
    d=levels(16,16,q,F(19,20))
    print('Loss %5s   internal levels %2d   best recall %8s'%(str(q),d,recall(16,d,16,q)))

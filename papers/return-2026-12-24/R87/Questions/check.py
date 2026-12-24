"""Finite observation tables. Exact arithmetic via character sums and enumeration."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as Q


def classes(d,k):
    def report(x):return int(x.bit_count()>=k)
    xs=range(1<<d)
    cur=[report(x) for x in xs]
    ns=[len(set(cur))]
    for _ in range(d+1):
        rec=[(cur[x],*(cur[x^(1<<j)] for j in range(d))) for x in xs]
        cur=list(map({v:i for i,v in enumerate(sorted(set(rec)))}.__getitem__,rec))
        ns.append(len(set(cur)))
        if ns[-1]==ns[-2]:break
    return ns
for d in range(1,10):
    for k in range(1,d+1):
        assert classes(d,k)[-1]==1<<d
print('PASS 45 threshold tasks, arbitrary strings of individual reversals')
print('5 factors, majority: predictive classes by increasing word length',classes(5,3))
d=5;N=1<<d;X=range(N)
def majority(x):return int(x.bit_count()>=3)
def signed(x):return 2*majority(x)-1
def soft(x):return 2*x.bit_count()-5
def char(a,x):return 1-2*((a&x).bit_count()%2)
# The 32 character vectors form a basis. Check every dot product and eigenvalue.
for a in X:
    for b in X:
        assert sum(char(a,x)*char(b,x) for x in X)==(N if a==b else 0)
for f,r in [(signed,16),(soft,5)]:
    spec=[sum(char(a,x)*f(x) for x in X) for a in X]
    assert spec[0]==0
    for a in X:
        for x in X:
            assert sum(f(x^y)*char(a,y) for y in X)==spec[a]*char(a,x)
    assert sum(v!=0 for v in spec)==r
    print(f.__name__,'centered rank',r,'eigenvalue multiplicities',sorted(Counter(spec).items()))
# Among a fixed menu of translated majority questions, how many identify every hidden sign string?
cols=[sum(1<<h for h in X if majority(h^q)) for q in range(16)]
def partition(qs):
    clusters=[(1<<32)-1]
    for q in qs:
        clusters=[s for c in clusters for s in (c&cols[q],c&~cols[q]) if s]
    return clusters
for n in range(5,17):
    sets=[v for v in combinations(range(16),n) if len(partition(v))==32]
    if sets:break
print('Smallest fixed menu of yes/no questions',n,'example',sets[0], 'number up to complements',len(sets))
# Exact adaptive depth via memoized feasibility. Repeated and complementary questions add no distinguishability.
from functools import lru_cache
policy={}
@lru_cache(None)
def feasible(c,r):
    m=c.bit_count()
    if m<=1:return True
    if m>2**r:return False
    for q,col in sorted(enumerate(cols),key=lambda a:abs(2*(c&a[1]).bit_count()-m)):
        l=c&~col;u=c&col
        if l and u and feasible(l,r-1) and feasible(u,r-1):
            policy[c,r]=q
            return True
    return False
allset=2**32-1
depth=next(r for r in range(5,n+1) if feasible(allset,r))
for h in X:
    c=allset;r=depth
    while c.bit_count()>1:
        q=policy[c,r]
        c=c&cols[q] if majority(h^q) else c&~cols[q]
        r-=1
    assert c==1<<h and r>=0
assert depth==n==6 and sets[0]==(0,1,2,5,10,12) and len(sets)==192
assert all(majority(x^31)==1-majority(x) for x in X)
print('Smallest worst-case adaptive depth',depth)
print('Uniform question disagreement by Hamming distance',*[Q(sum(majority(x)!=majority(x^((1<<d)-1)) for x in X),N) for d in range(1,6)])

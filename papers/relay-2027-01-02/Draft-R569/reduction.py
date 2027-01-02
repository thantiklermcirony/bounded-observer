"""Exhaustive deletion and reduction checks for the color-list lemma."""
from itertools import product, combinations
from math import comb
from functools import lru_cache
if not __debug__:raise RuntimeError('enable assertions')
def phase(x):
    return min(x,2)
@lru_cache(None)
def reduced(s):
    if not s:return frozenset([((),0,0)])
    ans=set()
    for stack,p,m in reduced(s[:-1]):
        if stack and stack[-1]==s[-1]:
            ans.add((stack[:-1],p+1,m))
            ans.add((stack,p,m+1))
        else:ans.add((stack+s[-1:],p,m))
    return frozenset(ans)
def subseq(s,w):
    it=iter(w)
    return all(x in it for x in s)
print('ticks masks total branches maximum loss with one deletion')
for n in range(1,6):
    masks=branches=worst=0
    for w in product((2,3),repeat=n):
        colors=tuple(j for x in w for j in (0,1,x))
        for k in range(3*n+1 if n<5 else 4):
            for keep in combinations(range(3*n),3*n-k):
                s=tuple(colors[i] for i in keep)
                masks+=1
                for out,p,m in reduced(s):
                    branches+=1
                    assert all(a!=b for a,b in zip(out,out[1:]))
                    assert subseq(out,colors)
                    assert 3*n-len(out)==k+2*p+m<=6*k
                    assert p<=2*k and m<=k
                    if k==1:worst=max(worst,3*n-len(out))
    print(n,masks,branches,worst)
def deletions(x,d):
    return {x[:i]+x[i+1:] for i in range(len(x))} if d==1 else {x}
for n in (6,8,10):
    seen=set();accepted=[]
    for x in product((0,1),repeat=n):
        nbh=deletions(x,1)
        if nbh.isdisjoint(seen):
            accepted.append(x);seen.update(nbh)
    assert len(accepted)*comb(n,1)**2*2>=2**n
    assert all(deletions(x,1).isdisjoint(deletions(y,1)) for x,y in combinations(accepted,2))
    print(f'n={n} one-deletion greedy size {len(accepted)}')
# Exact rational comparison 2 H_2(1/50)+1/50 < 1/2.
assert (50**50)**2*2 < 2**25*(49**49)**2
print('Packing exponent exceeds one half.')

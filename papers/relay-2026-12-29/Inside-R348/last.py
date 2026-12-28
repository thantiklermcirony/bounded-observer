"""R348. Disagree on the very first plateau. Exact Walsh phase lists."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
if not __debug__:raise RuntimeError("Assertions required.")

def run(seed,n,twist):
    x=seed
    labels=[]
    for _ in range(n):
        labels.append(x[0])
        x=x[1:]+(x[0]^twist,)
    return tuple(labels)

def contrast(dist,indices):
    return F(sum((1-2*(sum(k[i] for i in indices)%2))*v for k,v in dist.items()),sum(dist.values()))

checks=0
for m in range(1,11):
    seeds=list(product((0,1),repeat=m))
    for flip in (0,1):
        assert len({x[1:]+(x[0]^flip,) for x in seeds})==2**m
    for n in range(m+2):
        a,b=(Counter(run(x,n,f) for x in seeds) for f in (0,1))
        assert len(a)==len(b)==2**min(n,m)
        if n<=m:
            assert a==b and set(a.values())=={2**(m-n)}
            if n<=6:
                for mask in product((0,1),repeat=n):
                    sel=[i for i,k in enumerate(mask) if k]
                    assert contrast(a,sel)==contrast(b,sel)==(0 if any(mask) else 1)
                    checks+=1
        else:
            assert not set(a)&set(b)
            assert contrast(a,[0,m])==1 and contrast(b,[0,m])==-1
    print('m=%2d hidden=%4d first repeat=%2d signs +1 -1'%(m,len(seeds),n))
print(checks,'exact path-difference characters. Both cyclic updates bijective.')
print('Full distribution equality through m and disjoint support at m+1 for all ten examples.')

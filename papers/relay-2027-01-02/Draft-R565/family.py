"""Singlet dimensions fixed by triply transitive permutations. Integer arithmetic."""
from collections import Counter
from math import comb

if not __debug__:raise RuntimeError('Enable assertions')

def cycles(p):
    todo=set(range(len(p)))
    lengths=[]
    while todo:
        i=min(todo)
        k=0
        while i in todo:
            todo.remove(i)
            k+=1
            i=p[i]
        lengths.append(k)
    return tuple(sorted(lengths))

def character(parts):
    poly=[1]
    for j in parts:
        poly=poly+[0]*j
        for i in reversed(range(j,len(poly))):
            poly[i]+=poly[i-j]
    k=sum(parts)//2
    return poly[k]-poly[k-1]

def perms(p):
    # Affine maps and maps x -> a + b/(x-c), b nonzero. p represents infinity.
    inv=[None]+[pow(i,-1,p) for i in range(1,p)]
    for a in range(p):
        for b in range(1,p):
            yield tuple((a+b*x)%p for x in range(p))+(p,)
            for c in range(p):
                yield tuple((a+b*inv[(x-c)%p])%p if x!=c else p for x in range(p))+(a,)

print("spins   group size    singlets    fixed singlets    guaranteed logical qubits")
for p in [5,7,11,13,17,19,23,29,31,37,41,43]:
    n=p+1
    cnt=Counter()
    triples=set()
    for g in perms(p):
        assert len(set(g))==n
        triples.add(g[:3])
        cnt[cycles(g)]+=1
    N=n*(n-1)*(n-2)
    assert len(triples)==sum(cnt.values())==N
    assert cnt[(1,)*n]==1
    assert all(part.count(1)<=2 or len(part)==n for part in cnt)
    S=comb(n,n//2)//(n//2+1)
    assert character((1,)*n)==S
    value=sum(character(part)*count for part,count in cnt.items())
    assert value%N==0
    K=value//N
    assert K>=0 and abs(K*N-S)<=(N-1)*2**(n//2+1)
    print(f"{n:5} {N:12} {S:13} {K:17} {max(0,K.bit_length()-1):17}")

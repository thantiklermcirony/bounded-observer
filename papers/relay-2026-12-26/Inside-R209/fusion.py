"""Finite tensor-label example and exhaustive checks on small cyclic lists."""
from itertools import product,combinations
def cyclic(n):return {(a,b):{(a+b)%n} for a in range(n) for b in range(n)}
def check(m,f):
    return all(m[z]<=m[x]+m[y] for (x,y),Z in f.items() for z in Z)
def essential(m,f):
    assert check(m,f)
    return {k for k in range(1,len(m)) if all(m[k]<m[x]+m[y] for (x,y),Z in f.items()
                                               if x*y and k in Z)}
def build(m,f,keys):
    dist=[v if k in keys or k==0 else float('inf') for k,v in enumerate(m)]
    for step in range(len(m)+1):
        old=dist.copy()
        for (a,b),Z in f.items():
            for z in Z:dist[z]=min(dist[z],old[a]+old[b])
        if old==dist:return dist
    raise ArithmeticError
def trial(m,f):
    keys=essential(m,f)
    assert build(m,f,keys)==m
    for j in keys:
        assert build(m,f,set(range(len(m)))-{j})[j]>m[j]
    return keys
count=0
for n in range(2,11):
    f=cyclic(n)
    total=0
    for vals in product(range(1,5),repeat=n//2):
        m=[0]+[vals[min(k,n-k)-1] for k in range(1,n)]
        if check(m,f):
            trial(m,f)
            total+=1
    print("Z_%d: %d admissible symmetric lists with positive costs 1 to 4."%(n,total))
    count+=total
# S3: trivial, sign, standard. Standard squared contains all three.
G={(0,i):{i} for i in range(3)}
G.update({(i,0):{i} for i in range(3)})
G.update({(1,1):{0},(1,2):{2},(2,1):{2},(2,2):{0,1,2}})
for m in [[0,2,1],[0,1.8,1]]:
    print("S3 costs",m,"required labels",sorted(trial(m,G)))
assert not check([0,2.01,1],G)
print(count,"cyclic threshold lists passed. Raising the S3 sign cost above twice the standard cost failed.")

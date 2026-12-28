"""Exact small layers. No floating point search or graph library."""
from itertools import product,combinations
def grid(n,entry):return tuple(tuple(entry(i,j) for j in range(n)) for i in range(n))
def mul(a,b):
    cols=tuple(zip(*b))
    return tuple(tuple(sum(u*v for u,v in zip(r,c)) for c in cols) for r in a)
def sym(n,weights):return grid(n,lambda i,j:weights.get((min(i,j),max(i,j)),0))
def eye4(n):return grid(n,lambda i,j:4*int(i==j))
missing=[(0,1),(2,3),(4,5)]
edges=[e for e in combinations(range(6),2) if e not in missing]
assert len(edges)==12
square=commute=0
for signs in product((-1,1),repeat=12):
    diff=sym(6,dict(zip(edges,signs)))
    if mul(diff,diff)!=eye4(6): continue
    square+=1
    for common in product((0,2),repeat=3):
        total=sym(6,{**dict.fromkeys(edges,1),**dict(zip(missing,common))})
        if mul(diff,total)==mul(total,diff):commute+=1
assert (square,commute)==(64,0)
print("Six per layer: 4096 signs,",square,"squares,",square*8,"common-edge choices,",commute,"commuting.")
R=grid(8,lambda i,j:int(i//4!=j//4 and i%4!=j%4))
S=grid(8,lambda i,j:int(i//4!=j//4 and i%4==j%4))
diff=grid(8,lambda i,j:R[i][j]-S[i][j])
assert mul(diff,diff)==eye4(8) and mul(R,S)==mul(S,R)
H=grid(16,lambda i,j:
    int(i%8==j%8) if i//8!=j//8 else (R,S)[i//8][i%8][j%8])
component={0}
for _ in range(15):component.update({j for i in component for j,w in enumerate(H[i]) if w})
assert len(component)==16 and sum(map(sum,H))==48
print("Eight per layer: square and commutation verified. Connected. 16 sites and 24 unweighted links.")

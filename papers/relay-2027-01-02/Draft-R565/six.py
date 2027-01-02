"""Exact 6-spin singlet frame and the 15 perfect matching matrices."""
from itertools import product,combinations

if not __debug__:raise RuntimeError("Enable assertions")

pairs=list(combinations(range(6),2))
T=list(combinations(range(6),3))
def lift(h):
    return h+tuple(-x for x in reversed(h))

def dot(v,w):
    return sum(x*y for x,y in zip(v,w))

def negative_swap(v,i,j):
    def index(a):
        return T.index(tuple(sorted(j if k==i else i if k==j else k for k in a)))
    return tuple(-v[index(a)] for a in T)

V=[lift(h) for h in product([1,-1],repeat=10) if
   all(sum(x for x,a in zip(lift(h),T) if set(e)<=set(a))==0 for e in pairs)]
assert len(V)==12
C=[v for v in V if dot(v,V[0]) in (-4,20)]
assert len(C)==6 and all(dot(v,w)==24*(v==w)-4 for v in C for w in C)
print("Singlet frame, first ten signs of each column. Append the negated reverse.")
for v in C:print(''.join('+' if x==1 else '-' for x in v[:10]))
print("Frame Gram: 24 I - 4 J, rank five.")
seen=set()
for e in pairs:
    p=tuple(C.index(negative_swap(v,*e)) for v in C)
    assert all(p[i]!=i and p[p[i]]==i for i in range(6))
    seen.add(p)
    print(e,"maps to",[(i,p[i]) for i in range(6) if i<p[i]])
assert len(seen)==15
print("All 15 physical swaps act by the negatives of all 15 matchings.")

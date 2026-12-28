"""Small exact examples of the periodic triangular spheres and counting audit."""
from collections import Counter, defaultdict, deque
from math import comb
from fractions import Fraction as F

def sphere(s):
    h=2*s
    # Periods h*(2,-1) and h*(1,1). Equivalently (3h,0) and (h,h).
    def mod(v):
        x,y=v
        return ((x-h*(y//h))%(3*h),y%h)
    def pt(x,y):return min(mod((x,y)),mod((-x,-y)))
    verts={(x,y) for x in range(3*h) for y in range(h)}
    faces=Counter()
    for x,y in verts:
        a,b,c,d=pt(x,y),pt(x+1,y),pt(x,y+1),pt(x+1,y+1)
        for f in [(a,b,c),(b,c,d)]:
            assert len(set(f))==3
            faces[tuple(sorted(f))]+=1
    assert set(faces.values())=={2}
    links=defaultdict(set)
    edges=Counter()
    for a,b,c in faces:
        for x,y,z in [(a,b,c),(b,c,a),(c,a,b)]:
            edges[tuple(sorted((x,y)))]+=1
            links[x].add(tuple(sorted((y,z))))
    assert set(edges.values())=={2}
    n=len(links)
    assert (n,len(edges),len(faces))==(6*s*s+2,18*s*s,12*s*s)
    assert Counter(map(len,links.values()))=={3:4,6:n-4}
    for link in links.values():
        adj=defaultdict(set)
        for a,b in link:
            adj[a].add(b)
            adj[b].add(a)
        assert set(map(len,adj.values()))=={2}
        seen=set()
        todo=[next(iter(adj))]
        while todo:
            a=todo.pop()
            if a in seen:continue
            seen.add(a)
            todo+=list(adj[a]-seen)
        assert len(seen)==len(link)
    print(f"s={s:2d}  V={n:5d}  E={len(edges):5d}  F={len(faces):5d}  four defects")

for s in [4,5,7,10,17,32]:sphere(s)
for l in range(3,1001):
    if l<64:assert l*l//6+2<=F(3*l*l,8)
    else:assert F(65*l*l,192)+2*l<=F(3*l*l,8)
    for a in (3,l-1,l):
        if a>=3:assert 3*a*a+8*(l-a)<=3*l*l
for j in range(500):
    z=F(2*(4*j+1)*comb(4*j,j),(j+1)*(3*j+2)*(3*j+1))
    assert z.denominator==1 and z<=10**j
assert F(1779,1000)**8>=100
assert F(19569,20000)*F(1011,1000)*F(201,200)<F(199,200)
print("Verified links, edge multiplicities, exact cell counts and selected counting inequalities.")
print("The all-rings bound uses the covering proof. These examples do not enumerate all rings.")

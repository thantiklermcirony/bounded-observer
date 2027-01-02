"""Exact ladder and matching checks. Python standard library.
The degree in x determines the y degree on each spin.
"""
from itertools import combinations
from collections import Counter
from math import comb
if not __debug__:raise RuntimeError('Enable assertions')

def f(m,a):
    terms=Counter({(0,0,0,0):1})
    for i,j,k in [(0,1,a),(2,3,a),(0,2,m-a),(1,3,m-a)]:
        res=Counter()
        for v,c in terms.items():
            for t in range(k+1):
                q=list(v)
                q[i]+=k-t
                q[j]+=t
                res[tuple(q)]+=c*comb(k,t)*(-1)**t
        terms=res
    return terms

def change(q,i,j):
    v=list(q)
    v[i]+=1
    v[j]-=1
    return tuple(v)

def apply(m,F,i,j):
    # 4 J_i dot J_j using z and the two flip terms.
    vals=Counter()
    for v,c in F.items():
        vals[v]+=c*(2*v[i]-m)*(2*v[j]-m)
        vals[change(v,i,j)]+=2*c*(m-v[i])*v[j]
        vals[change(v,j,i)]+=2*c*(m-v[j])*v[i]
    return vals

def test(m):
    basis=[f(m,a) for a in range(m+1)]
    for a,F in enumerate(basis):
        for j,b,step in [(1,a,1),(2,m-a,-1)]:
            dif=apply(m,F,0,j)
            for v,c in F.items():dif[v]-=c*(m*m-2*b*(2*m+1-b))
            if b<m:
                for v,c in basis[a+step].items():dif[v]+=2*c*(m-b)**2
            assert not any(dif.values())
for m in range(1,11):test(m)
print("Independent spin ladders agree with both triangular actions at 2j=1..10.")
for k in range(1,13):
    best=0
    for h in range(1,k+1):
        L=list(combinations(range(k),h))
        R=list(combinations(range(k),h-1))
        degree=Counter()
        for u in L:
            for v in combinations(u,h-1):degree[v]+=1
        assert set(degree)==set(R) and set(degree.values())=={k+1-h}
        best=max(best,h*(k+1-h))
    assert best==(k+1)**2//4
    print("neighbours",k,"minimum cost / 24 =",k,"- sqrt("+str(best)+")")
# Connected closed pseudomanifold with a vertex whose link has two components.
# Use the suspension of a triangulated S^3,
# inserting a triangulated cylinder between its caps and identifying the two apices.
links=list(combinations(range(1,6),4))
cells=[]
for t in links:
    u=tuple(i+5 for i in t)
    cells.extend([(0,)+t,(0,)+u])
    for i in range(4):cells.append(t[:i+1]+u[i:])
faces=Counter(q for cell in cells for q in combinations(cell,4))
assert set(faces.values())=={2} and len(cells)==30
def components(cells):
    rest=set(cells)
    n=0
    while rest:
        n+=1
        todo=[rest.pop()]
        while todo:
            t=todo.pop()
            add={s for s in rest if len(set(t)&set(s))==len(s)-1}
            rest-=add
            todo.extend(add)
    return n
assert components(cells)==1
vertexlink=[c[1:] for c in cells if 0 in c]
assert components(vertexlink)==2
assert set(range(1,6)).isdisjoint(set(range(6,11)))
assert set(vertexlink)==set(links+[tuple(x+5 for x in t) for t in links])
print("30 four-simplices, connected dual, 75 tetrahedra all paired, vertex link two disjoint 3-spheres.")

"""A posteriori rational certificates for the pole energies of two triangulations.

NumPy supplies guesses only. Integer residuals and fixed rational error bounds
are the acceptance criteria. All printed intervals are fixed in advance.
"""
from collections import Counter
from itertools import combinations
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")


def sphere(sizes):
    faces = []
    z = 1
    for v in range(sizes[0]):
        faces.append((0,1+v,1+(v+1)%sizes[0]))
    for n,m in zip(sizes,sizes[1:]):
        i = j = 0
        while i<n or j<m:
            x,y = z+i%n, z+n+j%m
            if m*(i+1) <= n*(j+1):
                i += 1
                w = z+i%n
            else:
                j += 1
                w = z+n+j%m
            faces.append((x,y,w))
        z += n
    for i in range(m):
        faces.append((z+m,z+i,z+(i+1)%m))
    return faces


def reachable(adj,deleted):
    start = next(i for i in range(len(adj)) if i not in deleted)
    seen, frontier, radius = {start}, {start}, 0
    while frontier:
        frontier = set().union(*(adj[v] for v in frontier)) - deleted - seen
        if frontier:
            radius += 1
            seen |= frontier
    return len(seen),radius


def graph(sizes,k):
    cells = sphere(sizes)
    n = sum(sizes)+2
    triangles = {tuple(sorted(f)) for f in cells}
    assert len(triangles)==len(cells)==2*n-4
    assert all(len(set(f))==3 for f in triangles)
    edges = Counter(e for f in triangles for e in combinations(f,2))
    assert set(edges.values())=={2} and len(edges)==3*n-6
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b)
        adj[b].add(a)
    # Each vertex link is a cycle.
    for a in range(n):
        link = {v:set() for v in adj[a]}
        for f in triangles:
            if a in f:
                b,c=sorted(set(f)-{a})
                link[b].add(c)
                link[c].add(b)
        assert all(len(s)==2 for s in link.values())
        reached={min(link)}
        for _ in range(len(link)):
            reached |= set().union(*(link[v] for v in reached))
        assert reached==adj[a]
    assert reachable(adj,set())[0]==n
    # A minimal separator must induce minimum degree at least two.
    for a,b,c in triangles:
        assert reachable(adj,{a,b,c})[0]==n-3
    for a,b in edges:
        assert len(adj[a]&adj[b])==2  # Every 3-cycle is facial.
    if k==5:
        quads = set()
        for a,b in combinations(range(n),2):
            for c,d in combinations(adj[a]&adj[b],2):
                quads.add(tuple(sorted((a,b,c,d))))
        assert all(reachable(adj,set(q))[0]==n-4 for q in quads)
    assert min(map(len,adj))==k and max(map(len,adj))==sizes[-1]
    assert len(adj[0])==sizes[0] and len(adj[-1])==sizes[-1]
    # Check diameter directly.
    diameter = 0
    for a in range(n):
        visited, layer, d = {a},{a},0
        while len(visited)<n:
            layer=set().union(*(adj[v] for v in layer))-visited
            assert layer
            visited |= layer
            d += 1
        diameter=max(diameter,d)
    assert diameter*n<=1600 and max(map(len,adj))<=11
    print(f"{n} vertices, {len(edges)} edges, {len(triangles)} triangles, "
          f"degrees {k} to {sizes[-1]}, connectivity {k}, diameter {diameter}.")
    return adj


def certificate(sizes,k,intervals):
    adj = graph(sizes,k)
    n = len(adj)
    L = [[len(v) if i==j else -int(j in v) for j in range(n)]
         for i,v in enumerate(adj)]
    s = 10**14
    vals,vecs=np.linalg.eigh(np.array(L,dtype=float))
    eig=np.sqrt(vals[1:])
    def guess(weights):
        m=(vecs[:,1:]*weights) @ vecs[:,1:].T
        a=[[0 if i==j else round(s*float(m[min(i,j),max(i,j)]))
            for j in range(n)] for i in range(n)]
        for i,row in enumerate(a):
            row[i]=-sum(row)
        return a
    P,Q=guess(eig),guess(1/eig)
    # Everything below uses exact integer arithmetic.
    assert all(sum(row)==0 for row in P+Q)
    assert all(P[i][j] <= 0 for i,j in combinations(range(n),2))
    assert sum(x*x for row in Q for x in row) <= (8*s)**2
    err1=err2=0
    for i,r in enumerate(P):
        for j,u in enumerate(P):
            if i<=j:
                e=sum(a*b for a,b in zip(r,u))-s*s*L[i][j]
                err1+=(1 if i==j else 2)*e*e
            e=n*sum(a*b for a,b in zip(r,Q[j]))-s*s*(n*int(i==j)-1)
            err2+=e*e
    assert 10**20*err1 <= s**4 and 10**20*err2 <= (n*s*s)**2
    print("Both matrix residuals at most 1e-10 in Frobenius norm.")
    for i,(lo,hi) in zip((0,n-1),intervals):
        eight_h = 4*P[i][i]-sum(L[i][j]*Q[j][j] for j in range(n))
        assert 8*s*(lo*100+1) < 10**6*eight_h < 8*s*(hi*100-1)
        print(f"Degree {len(adj[i])}: {lo/10000:.4f} < h < {hi/10000:.4f}")
    assert intervals[0][0]>intervals[1][1]


if __name__=="__main__":
    certificate([9,4,12,60,10],4,[(16090,16092),(15981,15983)])
    certificate([10,10,11,66,66,11],5,[(17145,17147),(16979,16981)])

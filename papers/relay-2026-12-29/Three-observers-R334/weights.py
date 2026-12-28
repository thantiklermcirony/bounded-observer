"""Numerical diagnostic, keeping tiny cells. The inequalities are proved on paper."""
from contextlib import redirect_stdout
from io import StringIO
from math import fsum, sqrt, pi
from heapq import heappush, heappop
with redirect_stdout(StringIO()):
    from nested import adjacent,q

def data(d):
    radii=[q**k for k in range(d+1)]+[(sqrt(2)-1)*q**d]
    outer=sqrt(q*(2+q))
    inner=q*sqrt(1+2*q)
    assert abs(outer+inner+q*q-1)<1e-14
    x=(2*outer+inner)/3
    y=(outer+2*inner)/3
    m=[4*x]+[y*q**(2*k-2)+(x if k<d else 2/3)*q**(2*k) for k in range(1,d+1)]
    m.append(4/3*q**(2*d))
    assert abs(m[0]+4*fsum(m[1:-1])+m[-1]-4)<1e-12
    return radii,m

cutoffs=(6.125,12.25,24.5)
def distances(source,d,radii,m):
    queue=[(0,source)]
    seen={source:0}
    while queue:
        t,p=heappop(queue)
        if seen[p]!=t:continue
        for w in adjacent(p,d):
            cost=t+(radii[p[2]]+radii[w[2]])
            if cost<=cutoffs[-1] and (w not in seen or cost<seen[w]):
                seen[w]=cost
                heappush(queue,(cost,w))
    # Exclude a near tie at the last explored frontier too.
    gap=min(min(abs(t-r) for r in cutoffs) for t in seen.values())
    assert gap>1e-8
    s=q/(1+q)
    scores=[]
    for r in cutoffs:
        mass=fsum(m[v[2]] for v,t in seen.items() if t<=r)
        assert pi*max(s*r-2,0)**2<=mass<=pi*(r+2)**2
        scores.append(mass)
    return len(seen),scores

print('size-weighted edge paths and one third of incident area per site')
print('depth, start, number within longest budget, masses for',*cutoffs)
for d in [8,80]:
    radii,m=data(d)
    for j,kind in ((0,'grid'),(d//2,'ring'),(d+1,'centre')):
        count,a=distances((0,0,j,0),d,radii,m)
        print(d,kind,count,*[format(x,'.6f') for x in a])
print('all cell mass sums and area bounds passed')

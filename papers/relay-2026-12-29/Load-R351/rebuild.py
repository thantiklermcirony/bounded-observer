"""Recover nonisolated vertices from exact return coefficients."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
if not __debug__:raise RuntimeError("Enable assertions.")

def decode(m,reader):
    # Only named bonds and three Taylor coefficients, no endpoints supplied.
    vertices=set()
    leaves=[]
    signs=Counter()
    for e in range(m):
        a,b,c=reader(e,())
        neighbors={}
        for f in range(m):
            if f==e:continue
            _,v,w=reader(e,(f,))
            if v!=b:neighbors[f]=(v-b,w-c)
        if not neighbors:
            leaves.extend([(e,),(e,)])
            continue
        f=next(iter(neighbors))
        u,v=neighbors[f]
        group=[{e,f},{e}]
        for g,(r,s) in neighbors.items():
            if g==f: continue
            z=reader(e,(f,g))[2]-c-v-s
            h=F(5,8)*a*z/(u*r)
            assert h in (-1,0,1)
            signs[h]+=1
            group[int(h!=1)].add(g)
        for part in group:
            if len(part)==1: leaves.append((e,))
            else: vertices.add(tuple(sorted(part)))
    return sorted(leaves+list(vertices)),signs

def instance(n,edges):
    m=len(edges)
    B=[tuple((i==a)-(i==b) for i in range(n)) for a,b in edges]
    w=[(11*k+3*n)%7+1 for k in range(m)]
    h=[(13*k+n)%5+1 for k in range(m)]
    rows=[[sum(x*y for x,y in zip(a,b)) for b in B] for a in B]
    calls=0
    def reader(e,gates):
        nonlocal calls
        calls+=1
        v=[0]*n
        for i,(a,b) in enumerate(edges):
            z=rows[e][i]*(w[i]+(h[i] if i in gates else 0))
            v[a]+=z
            v[b]-=z
        q=v[edges[e][0]]-v[edges[e][1]]
        x=-w[e]
        y=F(w[e]*q,24)
        z=-F(w[e]*sum(b*b for b in v),720)
        # Square 1+x t^2+y t^4+z t^6. Apply nonlinear readout.
        a,b,c=2*x,2*y+x*x,2*z+2*x*y
        gain=1+2*e
        t=2+e
        return (gain*t**2*a,
                gain*t**4*(b+F(a*a,7)),
                gain*t**6*(c+F(2*a,7)*b+3*a**3))
    obs,counts=decode(m,reader)
    expect=sorted(tuple(j for j,edge in enumerate(edges) if p in edge)
                  for p in range(n) if any(p in edge for edge in edges))
    assert obs==expect,(edges,obs,expect)
    assert calls<=m*m+m*max(0,m-2)
    return calls,counts

def main():
    total=0
    for n in range(1,6):
        E=list(combinations(range(n),2))
        num=0
        cnt=Counter()
        settings=0
        for mask in range(2**len(E)):
            edges=[a if (j+mask)%2==0 else a[::-1] for j,a in enumerate(E) if mask>>j&1]
            if mask%3==1:edges.reverse()
            runs,c=instance(n,edges)
            num+=1
            settings+=runs
            cnt+=c
        total+=num
        print(n,"vertices",num,"graphs",settings,"settings | triangle, path, star",*[cnt[k] for k in (-1,0,1)])
    print("All",total,"simple graphs on 1 through 5 labelled sites | nonisolated incidence reconstructed")
    for n in (8,13):
        E=list(combinations(range(n),2))
        for edges in (E,E[1::4],[(0,i) for i in range(1,n)],[(i,i+1) for i in range(n-1)]):
            instance(n,edges)
    print("Eight additional weighted graphs | heterogeneous additions and nonlinear sensors passed")
if __name__=='__main__':main()

"""Exact Gaussian integer Pauli expansion vs independent geodesic enumeration."""
from itertools import combinations
from collections import defaultdict,deque
from math import prod
from random import Random
import numpy as np

def run(n,edges,rng):
    h=[rng.choice([-2,-1,1,2]) for _ in range(n)]
    fields=[rng.randint(-2,2) for _ in range(n)]
    links={tuple(sorted(e)):rng.choice([-2,-1,1,2]) for e in edges}
    terms=[(1<<i,0,a) for i,a in enumerate(h)]+[(0,1<<i,a) for i,a in enumerate(fields) if a]
    terms.extend((0,(1<<i)|(1<<j),v) for (i,j),v in links.items())
    def out(x):
        return [y for y in range(n) if tuple(sorted([x,y])) in links]
    def paths(x,y):
        q=deque([[x]])
        goal=n
        while q:
            p=q.popleft()
            if len(p)>goal:break
            if p[-1]==y:
                yield p
                goal=len(p)
            else:
                for j in out(p[-1]):
                    if j not in p:q.append(p+[j])
    def bracket(A):
        # Basis X^x Z^z. Keep real integer ad_H^k, dropping global (-i)^k.
        r=defaultdict(int)
        for (x,z),a in A.items():
            for u,v,b in terms:
                c=(-1)**((v&x).bit_count())-(-1)**((z&u).bit_count())
                if c:r[x^u,z^v]+=a*b*c
        return {k:v for k,v in r.items() if v}
    for i in range(n-1):
        A={(0,1<<i):1}
        todo=set(range(i+1,n))
        for k in range(2*n):
            for j in sorted(todo):
                live={(x,z):a for (x,z),a in A.items() if x>>j&1}
                if not live:continue
                todo.remove(j)
                ps=list(paths(i,j))
                assert ps and k==2*len(ps[0])-1
                expect={}
                for p in ps:
                    value=prod(h[x] for x in p)*prod(links[tuple(sorted(e))] for e in zip(p,p[1:]))
                    expect[sum(1<<x for x in p),1<<j]=(2**k*value)**2
                assert len(expect)==len(ps) and {key:v*v for key,v in live.items()}==expect
                yield k,len(ps)
            if not todo:break
            A=bracket(A)
        for j in todo:
            assert not list(paths(i,j))
            yield 0,0

def main():
    rng=Random(587)
    rows=[]
    for n in range(2,7):
        for p in (0.,.3,.45,.7,1.):
            edges=[e for e in combinations(range(n),2) if rng.random()<p]
            rows.extend(run(n,edges,rng))
        rows.extend(run(n,[(i,i+1) for i in range(n-1)],rng))
    print('pairs',len(rows),'disconnected',rows.count((0,0)),'multiple geodesics',sum(k>1 for _,k in rows))
    print('observed initial powers',sorted({2*k for k,_ in rows if k}))
    for L in [4,6,8,16,32]:
        n=L*L
        graph=[{(i+1)%n,(i-1)%n} for i in range(n)]
        for i in range(n):
            x,y=i%L,i//L
            if (x+y)%2==0:
                j=(i+L)%n
                graph[i].add(j);graph[j].add(i)
        assert all(len(row)==3 for row in graph)
        maxedge=0
        for i in range(n):
            x,y=i%L,i//L
            d={i}
            for k in range(1,5):
                d|=set().union(*(graph[t] for t in d))
                if {(x+1)%L+y*L,(i+L)%n}<=d:break
            assert {(x+1)%L+y*L,(i+L)%n}<=d
            maxedge=max(k,maxedge)
        u={0}
        for k in range(L//4):u|=set().union(*(graph[t] for t in u))
        print('L',L,'max grid edge cost',maxedge,'ball radius',L//4,'cycle',2*(L//4)+1,'matching',len(u))
if __name__=='__main__':main()

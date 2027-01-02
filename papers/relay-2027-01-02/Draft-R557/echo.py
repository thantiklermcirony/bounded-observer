"""Finite return moments, sharpness, positive and signed controls. Standard library."""
from collections import defaultdict, deque
from itertools import combinations, product
from math import factorial


def moments(graph, start, n):
    v = {(start,0):1}
    out = [(1,0)]
    for _ in range(n):
        w = defaultdict(int)
        for (a,b),z in v.items():
            for u,h,flip in graph[a]:
                w[u,b^flip] += h*z
        v = w
        out.append((v.get((start,0),0),v.get((start,1),0)))
    return out


def consistent(graph):
    dist, table = {0:0},{0:0}
    queue = deque([0])
    ok = True
    while queue:
        x = queue.popleft()
        for y,_,flip in graph[x]:
            if y not in dist:
                table[y] = table[x]^flip
                dist[y] = dist[x]+1
                queue.append(y)
            ok &= table[y] == table[x]^flip
    if len(dist)==len(graph):
        return max(dist.values()),ok


def graphs():
    total = passive = sharp = 0
    for n in range(1,6):
        edges = list(combinations(range(n),2))
        for picks in product((0,1,2),repeat=len(edges)):
            g = [[] for _ in range(n)]
            for (x,y),t in zip(edges,picks):
                if t:
                    w = 1+(x+2*y)%3
                    g[x].append((y,w,t-1))
                    g[y].append((x,w,t-1))
            res = consistent(g)
            if res is None:
                continue
            R,flat = res
            limit = 2*R+1
            M = moments(g,0,limit)
            first = next((j for j,(_,m) in enumerate(M) if m),None)
            assert (first is None)==flat
            total += 1
            passive += flat
            sharp += first==limit
    print("Connected labelled graphs",total,"passive",passive,"at the bound",sharp)


def ring_control():
    for r in range(1,26):
        n = 2*r+1
        g = [[((x+1)%n,1,int(x==0)),((x-1)%n,1,int(x==1))] for x in range(n)]
        M = moments(g,0,n)
        assert M[-1][1]==2 and all(y==0 for x,y in M[:-1])
    # Signed square. Distinct marked paths of opposite signs cancel exactly.
    # Correcting the negative edge to restore positivity changes the observed moment.
    g = [[(1,1,0),(3,1,0)],[(0,1,0),(2,1,1)],
         [(1,1,1),(3,-1,1)],[(0,1,0),(2,-1,1)]]
    # Add a third route to 2 which never flips. A marked closed route exists,
    # yet the two intermediate branches couple orthogonal modes.
    g[0].append((2,1,0))
    g[2].append((0,1,0))
    assert not consistent(g)[1]
    assert all(b==0 for a,b in moments(g,0,20))
    g[2][1]=(3,1,1)
    g[3][1]=(2,1,1)
    assert moments(g,0,3)[3][1]==4
    print("Odd cycles sharp for radii 1..25; signed counterexample passed")


def ladder():
    cases = 0
    for r in range(1,21):
        for a in (1,2,5):
            for m in (1,3):
                graph = {}
                for i in range(r+1):
                    for d in (0,1):
                        row = [((i,1-d),a,0)]
                        for j in (i-1,i+1):
                            if 0<=j<=r:
                                edge = max(i,j)
                                row.append(((j,d),m*edge,int(edge==r and d==0)))
                        graph[i,d]=row
                M = moments(graph,(0,0),2*r+2)
                assert all(y==0 for x,y in M[:-1])
                assert M[-1][1] == 2*r*a*a*(factorial(r)*m**r)**2
                cases += 1
    print(cases,"weighted ladders, first order and coefficient matched")


def counters():
    for n in range(1,9):
        for w in product((0,1),repeat=n):
            for i in range(n):
                step=1-2*w[i]
                new=w[:i]+(1-w[i],)+w[i+1:]
                assert (sum(w)+step)%(n+1)==sum(new)
                for threshold in range(1,n+1):
                    old=int(sum(w)>=threshold)
                    after=old^int(min(sum(w),sum(new))==threshold-1)
                    assert after==int(sum(new)>=threshold)
    print("Reversible count and decision transitions verified through 8 bits")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    graphs()
    ring_control()
    ladder()
    counters()

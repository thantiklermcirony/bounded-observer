"""R358. Exhaustive endpoint and cycle checks. Standard library."""
from itertools import product
from math import log2
from random import Random


def bits(a,d):
    if a == d:
        return 0.
    return sum(p*log2(p/q) for p,q in ((a,d),(1-a,1-d)) if p)


def prices(q,d):
    assert 0 <= q <= 1 and 0 < d <= .5
    yes = bits(min(d,1.5*(1-q)),d)
    no = bits(max(d,(3*q-1)/2),d)
    assert yes <= no+1e-12
    return yes,no


def cycles(edges):
    # Undirected simple graph, vertex numbers of the two roles disjoint.
    adj = {}
    for idx,(i,j,sign,yes,no) in enumerate(edges):
        adj.setdefault(i,[]).append((j,idx))
        adj.setdefault(j,[]).append((i,idx))
    best = max((e[3] for e in edges),default=0.)
    def visit(path,flag,price):
        nonlocal best
        for nxt,e in adj[path[-1]]:
            _,_,s,_,cost = edges[e]
            if nxt == path[0] and len(path)>2 and flag*s < 0:
                best = max(best,min(price,cost))
            elif nxt>path[0] and nxt not in path:
                visit(path+[nxt],flag*s,min(price,cost))
    for n in adj:
        visit([n],1,float('inf'))
    return best


def brute(edges):
    n = max((j for i,j,*_ in edges),default=0)
    return min(max((yes if x[i]*x[j]==s else no for i,j,s,yes,no in edges),default=0.)
               for x in product((-1,1),repeat=n+1))


def sweep(edges):
    # Union by propagation of endpoint signs, independent of explicit cycles.
    for price in sorted({max((e[3] for e in edges),default=0.)} | {e[4] for e in edges}):
        if any(e[3]>price for e in edges):
            continue
        remaining = [(i,j,s) for i,j,s,_,cost in edges if cost>price]
        assign = {}
        while remaining:
            for i,j,s in remaining:
                if i in assign or j in assign:
                    break
            else:
                i,j,s = remaining[0]
                assign[i] = 1
            if i not in assign:
                assign[i] = assign[j]*s
            if j not in assign:
                assign[j] = assign[i]*s
            if assign[i]*assign[j] != s:
                break
            remaining.remove((i,j,s))
        else:
            return price
    raise AssertionError('All prices exhausted')


if __name__ == '__main__':
    rng = Random(35811)
    for t in range(2500):
        n = 2+t%3
        delta = [rng.choice([.5,.25,.1,1/16,.01]) for j in range(n)]
        edges = [(i,j+n,rng.choice([-1,1]),*prices(rng.randrange(31)/30,delta[j]))
                 for i,j in product(range(n),repeat=2) if rng.random() < .79]
        b = brute(edges)
        assert abs(b-cycles(edges)) < 1e-12 and abs(b-sweep(edges)) < 1e-12
    print('2500 networks. Sign search, negative cycles and threshold sweep agree.')
    for m in (2,4,16,256):
        y,n = prices(1,1/m)
        print(f'One in {m}. Perfect links: matched {y:.8f} bits, mismatched {n:.8f} bits.')
        assert n == log2(m)

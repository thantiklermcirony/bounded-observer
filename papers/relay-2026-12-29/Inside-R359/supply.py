"""R359. Exact finite supply hulls. Standard library only."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import log2, lcm

zero,one = F(0),F(1)


def hull(points):
    at = {zero:zero,one:one}
    for x,y in points:
        assert 0 < x < 1 and 0<=y<=1
        at[x] = max(at.get(x,zero),y)
    stack = []
    for x,y in sorted(at.items()):
        while len(stack)>=2:
            (a,b),(c,d) = stack[-2:]
            if (d-b)*(x-c) > (y-d)*(c-a):
                break
            stack.pop()
        stack.append((x,y))
    return tuple(stack)


def height(h,t):
    assert 0<=t<=1
    for (a,b),(c,d) in zip(h,h[1:]):
        if t<=c:
            return b+(d-b)*(t-a)/(c-a)
    raise AssertionError('Missing endpoint')


def spectrum(h,slots=1):
    n = lcm(slots,*(x.denominator for x,_ in h))
    vals = [height(h,F(k,n)) for k in range(n+1)]
    p = tuple(b-a for a,b in zip(vals,vals[1:]))
    assert sum(p)==1 and all(a>=b>=0 for a,b in zip(p,p[1:]))
    return p


def cost(h):
    p = spectrum(h)
    return sum(float(t)*log2(t*len(p)) for t in p if t>0)


def dominates(h,k):
    return all(height(h,x)>=y for x,y in k)


def minimal(edges,delta):
    # Edge data give (sender,reader,sign,required mass).
    n = 1+max(i for i,j,s,w in edges)
    m = len(delta)
    curves = set()
    for other in product((-1,1),repeat=n+m-1):
        z = (1,)+other
        curves.add(hull([(1-delta[j] if z[i]*z[n+j]==s else delta[j],w)
                          for i,j,s,w in edges]))
    return {h for h in curves if not any(h!=k and dominates(h,k) for k in curves)}


def common(edges,delta):
    scale = max(w for i,j,s,w in edges)
    adj = {}
    for i,j,s,w in edges:
        adj.setdefault((0,i),[]).append(((1,j),s,w))
        adj.setdefault((1,j),[]).append(((0,i),s,w))
    r = zero
    def visit(path,flag,weight):
        nonlocal r
        for v,s,w in adj[path[-1]]:
            if v==path[0] and len(path)>2 and flag*s<0:
                r = max(r,min(weight,w))
            elif v>path[0] and v not in path:
                visit(path+[v],flag*s,min(weight,w))
    for k in adj:
        visit([k],1,one)
    return hull([(1-delta,scale),(delta,r)])


def display(h,slots=1):
    print(' '.join(map(str,spectrum(h,slots))),'deficit',f'{cost(h):.10f}')


if __name__ == '__main__':
    square = [(0,0,1,one),(0,1,1,one),(1,0,-1,F(1,2)),(1,1,1,one)]
    h = common(square,F(1,4))
    assert minimal(square,[F(1,4)]*2)=={h}
    assert spectrum(h)==(F(1,2),F(1,4),F(1,4),0)
    print('One common minority fraction. Separate peak',f'{log2(4/3):.10f}')
    display(h)
    square[-1] = (1,1,1,F(3,4))
    curves = sorted(minimal(square,[F(1,8),F(1,4)]),key=cost)
    assert len(curves)==2
    assert spectrum(curves[0])==(F(1,2),)+(F(1,10),)*5+(0,0)
    assert spectrum(curves[1],8)==(F(3,8),)*2+(F(1,16),)*4+(0,0)
    print('Two incomparable minimal supplies.')
    for c in curves:
        display(c,8)
    rng = Random(359)
    for t in range(360):
        n,m = 2+t%2,2+t%3
        delta = F(1,rng.randrange(2,10))
        edges = [(i,j,rng.choice((-1,1)),F(rng.randrange(13),12))
                 for i,j in product(range(n),range(m)) if rng.random()<.87]
        if not edges:
            edges = [(0,0,1,zero)]
        assert minimal(edges,[delta]*m)=={common(edges,delta)}
    print('360 graphs. All signs and all negative cycles gave the same least hull.')

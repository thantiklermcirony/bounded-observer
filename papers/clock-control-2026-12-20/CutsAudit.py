"""Exact support and gauge calculation for staggered clock cuts."""
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction
from math import ceil, floor


axes=range(4)
pairs=tuple(combinations(axes,2))
sym=tuple(combinations_with_replacement(axes,2))
zero=(0,)*4
alpha=(2,1,1,1)

def rank(rows):
    # Exact fraction-free elimination. Row keys can be tuples.
    pivots={}
    for row in rows:
        v={k:t for k,t in row.items() if t}
        while v:
            i=min(v)
            if i not in pivots:
                pivots[i]=v
                break
            w=pivots[i]
            x,y=v[i],w[i]
            v={k:y*v.get(k,0)-x*w.get(k,0) for k in v.keys()|w.keys()}
            d=gcd(*v.values())
            v={k:t//d for k,t in v.items() if t}
    return len(pivots)


def add(x,i,v):
    return x[:i]+(x[i]+v,)+x[i+1:]

def parity(i,j):
    return tuple((int(k==i)+int(k==j))%2 for k in axes)

def blank(offset,z):
    return tuple((z[k]+offset[k])%2 for k in axes)

@lru_cache(None)
def fields(i,j,z):
    p=blank(parity(i,j),z)
    return tuple((z,a,b) for a,b in sym if parity(a,b)==p)

@lru_cache(None)
def gauge(row):
    z,a,b=row
    d=defaultdict(int)
    for j,k in ((a,b),(b,a)):
        for s in (-1,1):
            d[add(z,j,s),k]+=s*alpha[j]
    return dict(d)

def loop(i,j,k,l):
    v=defaultdict(int)
    for a,b,c,d,t in ((i,l,j,k,1),(i,k,j,l,-1),(j,l,i,k,-1),(j,k,i,l,1)):
        for u,w in product((-1,1),repeat=2):
            z=add(add(zero,a,u),b,w)
            v[z,min(c,d),max(c,d)]+=t*alpha[a]*alpha[b]*u*w
    return {k:t for k,t in v.items() if t}

def loops(i,j):
    return [loop(a,b,a,b) for a,b in pairs] if i==j else [
        loop(i,a,j,a) for a in axes if a not in (i,j)]

def wanted(i,j):
    return set().union(*loops(i,j))

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def check(i,j,rows):
    # Compute the rank both of the gauge variation on these variables
    # and of the independent coincident loops, including their composition.
    L=loops(i,j)
    assert wanted(i,j)<=rows and rank(L)==len(L)
    for v in L:
        a=defaultdict(int)
        for key,value in v.items():
            for k,t in gauge(key).items():
                a[k]+=t*value
        assert not any(a.values())
    for key in rows:
        for z,b in gauge(key):
            assert blank(parity(i,j),z)==add(zero,b,1)
    r=rank(gauge(row) for row in rows)
    assert len(rows)-r==len(L)
    return (len(rows),r,len(L))

def directions(t=3,w=2):
    return [(t*a,w*b,w*c,w*d) for a,b,c,d in product((-1,1),repeat=4)]

FIVE=[(6,3,4,-5),(6,3,-5,4),(6,-5,4,3),(-6,5,3,4),(-6,-3,-4,-5)]
WEIGHTS=(28,35,45,45,63)

def vertex(m):
    table=[list(map(Fraction,(*r,12))) for r in m]
    for a in axes:
        p=next(j for j in range(a,4) if table[j][a])
        table[a],table[p]=table[p],table[a]
        table[a]=[x/table[a][a] for x in table[a]]
        for b in axes:
            if b!=a:
                table[b]=[x-table[b][a]*t for x,t in zip(table[b],table[a])]
    return tuple(r[-1] for r in table)

def simplex():
    assert all(max(map(abs,d[1:]))<abs(d[0])==6 for d in FIVE)
    assert min(WEIGHTS)>0 and not any(dot(WEIGHTS,row) for row in zip(*FIVE))
    # All vertices use four tight inequalities. Positive dependence
    # and rank four ensure boundedness.
    vertices=[]
    for k,d in enumerate(FIVE):
        v=vertex(FIVE[:k]+FIVE[k+1:])
        assert dot(v,d)<12 and all(dot(v,c)==12 for c in FIVE if c!=d)
        vertices.append(v)
    box=[range(ceil(min(v)),floor(max(v))+1) for v in zip(*vertices)]
    points=[z for z in product(*box) if sum(z)%2==0 and all(dot(z,d)<=12 for d in FIVE)]
    assert len(points)==98
    print('Five-cut integer box',[(k.start,k.stop-1) for k in box],len(points),'even-sum points')
    return points

def run():
    pts=simplex()
    C=directions()
    # The 16 inequalities imply 3|t|+2|x|_1<=6, hence each
    # coordinate is bounded by 3, and parity reduces the radius to 2.
    small={z for z in product(range(-3,4),repeat=4)
           if sum(z)%2==0 and all(dot(d,z)<=6 for d in C)}
    assert small=={z for z in product(range(-2,3),repeat=4) if sum(map(abs,z)) in (0,2)}
    print('component / needed / full hull / 16 cuts / 5 cuts')
    print('triples = (step variables, gauge rank, independent loops)')
    for i,j in sym:
        raw=wanted(i,j)
        hull={r for z in small if i==j or max(abs(z[i]),abs(z[j]))<=1 for r in fields(i,j,z)}
        common={r for z in small for r in fields(i,j,z)}
        five={r for z in pts for r in fields(i,j,z)}
        assert raw<=hull<=common<=five
        assert len(raw)==(52 if i==j else 29)
        assert len(hull)==(60 if i==j else 37)
        assert len(common)==(60 if i==j else 41)
        print(str(i)+str(j),*(check(i,j,s) for s in (raw,hull,common,five)))

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    run()

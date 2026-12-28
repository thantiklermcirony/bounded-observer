"""Exact checks. Python 3.11, no third-party dependencies."""
from collections import Counter, defaultdict
from itertools import combinations
from math import lcm


def v(p, y):
    return (p % (2*N), y % (2*h))


def point(x, y):
    return v(2*x+y, y)


def initial():
    return {frozenset([point(x+1,y), point(x,y+1), point(x+a,y+a)])
            for x in range(N) for y in range(2*h) for a in [0,1]}


def flip(F, x,y,a,b):
    old = [t for t in F if {x,y} <= t]
    assert len(old) == 2 and set.union(*map(set,old)) == {x,y,a,b}
    assert not any({a,b} <= t for t in F)
    F.difference_update(old)
    F.update(frozenset([a,b,w]) for w in [x,y])


def profile(F):
    return Counter(w for f in F for w in f)


def fan():
    a,b,c,d = [point(*w) for w in [(0,0),(1,0),(0,1),(1,1)]]
    F = initial()
    def probe(j):
        t = profile(F)
        assert [t[w] for w in [a,b,c,d]] == [j,6,7 if j==3 else 6,6]
        flip(F.copy(), b,c,a,d)
    u = lambda i: point(-i,0)
    w = lambda i: point(-i,-1)
    probe(6)
    for i in range(1,N-1):
        flip(F, u(i),w(i-1),a,w(i))
        probe(5+2*i)
        if i < N-2:
            flip(F, u(i),w(i),a,u(i+1))
            probe(6+2*i)
    F = initial()
    A,B,C,D = [point(*z) for z in [(1,-1),(0,-1),(-1,0),(-1,1)]]
    for j,x,y in [(5,B,C),(4,C,D),(3,D,c)]:
        flip(F, a,x,A,y)
        probe(j)
    print(f'PASS central test at every degree 3 to {2*N+1}, N={N} h={h}')


def defect(F, shift, sign):
    z = 1 + k%2 + shift
    flip(F,v(z-1,sign*k),v(z+1,sign*k),v(z,sign*(k-1)),v(z,sign*(k+1)))


def determinant(M):
    prev = 1
    for i in range(len(M)-1):
        p = M[i][i]
        assert p > 0
        for j in range(i+1,len(M)):
            for m in range(i+1,len(M)):
                M[j][m],rem = divmod(p*M[j][m]-M[j][i]*M[i][m],prev)
                assert rem == 0
        prev = p
    return M[-1][-1]


def det(F,r,flow):
    degrees = profile(F)
    incident = defaultdict(list)
    for t in F:
        for edge in combinations(sorted(t),2):
            incident[edge].append(t)
    assert all(len(t)==2 for t in incident.values())
    if flow:
        units = lcm(*degrees.values())
        mass = {t:2*sum(r(degrees[w])*(units//degrees[w]) for w in t) for t in F}
        edges = incident.values()
    else:
        units = 1
        mass = {w:r(d) for w,d in degrees.items()}
        edges = incident.keys()
    ix = {w:i for i,w in enumerate(mass)}
    M = [[0]*len(mass) for _ in mass]
    for w,i in ix.items():
        M[i][i] = mass[w]
    for a,b in edges:
        i,j = ix[a],ix[b]
        M[i][j] -= units
        M[j][i] -= units
        M[i][i] += units
        M[j][j] += units
    return determinant(M)


if __name__ == "__main__":
    for N,h in [(7,5),(10,7),(14,9)]:
        fan()
    for k in (2,3):
        N,h = 2*k+3,2*k+1
        aligned,offset = initial(),initial()
        for f,shift in [(aligned,0),(offset,2)]:
            defect(f,0,1)
            defect(f,shift,-1)
            assert Counter(profile(f).values()) == {5:4,6:2*N*h-8,7:4}
        for name,r in [('constant',lambda d: 1),('degree',lambda d:d),('nonlinear',lambda d:1+(d-6)**2)]:
            for mode in ([False,True] if k==2 else [False]):
                a,b = det(aligned,r,mode),det(offset,r,mode)
                assert b>a
                print(f'PASS k={k} {name} {"flow" if mode else "plain"} det ratio minus one {(b-a)/a:.9g} at s=1')

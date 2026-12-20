"""Exact checks for Movers.md. Python 3.10+, standard library, assertions on."""
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import lru_cache
from math import gcd

I = range(4)
space = range(1,4)
s = (-1,1,1,1)
O = (0,0,0,0)
sym = list(combinations_with_replacement(I,2))
pairs = list(combinations(I,2))
curv = list(combinations_with_replacement(pairs,2))
missing = ((0,1),(2,3))
basis = [u for u in curv if u!=missing]
assert len(basis)==20


def rank(rows):
    # Fraction-free elimination. Divide out the signed gcd after each pivot.
    pivots = {}
    for row in rows:
        v = {i:a for i,a in row.items() if a}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            p = pivots[i]
            a,b = v[i],p[i]
            w = {k:b*v.get(k,0)-a*p.get(k,0) for k in v.keys() | p.keys()}
            d = gcd(*w.values()) or 1
            v = {k:n//d for k,n in w.items() if n}
    return len(pivots)


def inc(z,i,k=1):
    return z[:i]+(z[i]+k,)+z[i+1:]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def clocks():
    S = {O} | {inc(O,i) for i in I} | {inc(inc(O,i),j) for i,j in sym}
    A = {inc(inc(O,0),i,-1) for i in space} | {(0,1,1,1)}
    scans = [inc(inc((6,0,0,0),i,a),j,b) for i,j in permutations(space,2)
             for a,b in product((-5,5),(-3,3))]
    assert all(dot(v[1:],v[1:])<36 for v in scans)
    back = [(-6,0,0,0)]+[inc((-6,0,0,0),i,-5) for i in space]
    cuts = [(v,max(dot(v,x) for x in S)) for v in scans+back]
    # The signed pairs give t<=2 and 5*max(abs(x))<=6*(2-t). Reverse time gives t>=0.
    domain = {x for x in product(range(3),*([range(-2,3)]*3))
              if all(dot(v,x)<=b for v,b in cuts)}
    assert domain==S|A
    # One symmetric basis change at each extra site using a local gradient.
    for z,(i,j) in product(A,sym):
        def h(a,b):
            return int(tuple(sorted((a,b)))==(i,j))
        a = next((d for d in space if z[d]==-1),None)
        g = {}
        for b in I:
            g[z,b] = -h(a,b) if a is not None else 0
            for k in I:
                if k!=a:
                    g[inc(z,k),b] = g[z,b]+h(k,b)
        def diff(x,k,b):
            return g.get((inc(x,k),b),0)-g.get((x,b),0)
        for y,(k,l) in product(domain,sym):
            assert diff(y,k,l)+diff(y,l,k)==2*(y==z)*h(k,l)
    print("Clock cuts:",len(cuts),"surviving sites:",len(domain),"stencil:",len(S),
          "independent extra-site gauge tests:",len(A)*len(sym))


def oriented(i,j):
    p = (i,j)+tuple(k for k in I if k not in (i,j))
    return (-1)**sum(p[a]>p[b] for a,b in pairs),p[2:]


@lru_cache(None)
def step(mode,tensor,advance):
    # A falling-factorial coefficient. Advance = () at degree two,
    # advance = (k,) for the kth forward difference at degree three.
    def dd(i,j,a,b):
        return int(tuple(sorted(advance+(i,j)))==mode and tuple(sorted((a,b)))==tensor)
    def K(i,j,a,b):
        return dd(i,b,j,a)-dd(i,a,j,b)-dd(j,b,i,a)+dd(j,a,i,b)
    H = {}
    for p,q in curv:
        r,ip = oriented(*p)
        u,iq = oriented(*q)
        H[p,q] = r*u*K(*ip,*iq)
    assert H[missing]-H[(0,2),(1,3)]+H[(0,3),(1,2)]==0
    ric = {(i,j):sum(s[k]*K(k,i,k,j) for k in I) for i,j in sym}
    tr = sum(s[k]*ric[k,k] for k in I)
    assert tr%2==0
    for i,j in sym:
        G = ric[i,j]-(s[i]*(tr//2) if i==j else 0)
        assert sum(s[k]*entry(H,i,k,j,k) for k in I)==s[i]*s[j]*G
    return H


def entry(H,i,a,j,b):
    if i==a or j==b:
        return 0
    p,q = sorted((tuple(sorted((i,a))),tuple(sorted((j,b)))))
    return (-1)**((i>a)+(j>b))*H[p,q]


def gauge_rows(n):
    for m,b in product(combinations_with_replacement(I,n+1),I):
        row = {}
        for i in set(m):
            k = list(m)
            k.remove(i)
            row[tuple(k),tuple(sorted((i,b)))] = 1+(i==b)
        yield row


def jets():
    Q = [step(m,t,()) for m,t in product(sym,sym)]
    C = [[step(m,t,(k,)) for k in I]
         for m,t in product(combinations_with_replacement(I,3),sym)]
    for B in C:
        for a,(j,b) in product(I,pairs):
            assert sum(entry(B[k],k,a,j,b) for k in I)==0
    ranks = (rank(Q),rank({(k,x):v for k,H in enumerate(B) for x,v in H.items()} for B in C))
    G = tuple(rank(gauge_rows(n)) for n in (2,3))
    assert ranks==(20,60) and G==(80,140)
    print("Quadratic and cubic curvature ranks:",ranks,"gauge ranks:",G)
    def projection(i,H):
        return {(a,j,b):entry(H,i,a,j,b) for a,(j,b) in product(I,pairs)}
    assert all(rank(projection(i,H) for H in Q)==14 for i in I)
    assert all(rank(projection(k,H) for k,H in product((i,j),Q))==20 for i,j in pairs)
    print("Single row images: rank 14. All six row pairs: rank 20.")
    # Coefficients of a general symmetric linear map from 20 curvatures.
    rows = ({(tuple(sorted((k,j))),x):B[k][x] for k,x in product(I,basis)}
            for B,j in product(C,I))
    r = rank(rows)
    assert r==190
    print("Linear conservation rank:",r,"of 200. Free coefficients:",200-r)
    return Q


def contraction(Q):
    def dual(H,i,j):
        return {(a,b):entry(H,i,a,j,b)+(entry(H,i,b,j,a) if a!=b else 0) for a,b in sym}
    assert rank(dual(H,i,j) for H,(i,j) in product(Q,sym))==10
    H = {(p,q):0 for p,q in curv}
    for i,j in pairs:
        H[(i,j),(i,j)] = s[i]*s[j]*(-2 if i+j==3 else 1)
    tidal = {(1,1):-1,(2,2):-1,(3,3):2}
    assert all(sum(t*step(m,(k,k),())[x] for m,t in tidal.items() for k in I)==h
               for x,h in H.items())
    rows = [dual(H,i,j) for i,j in sym]
    assert all(sum(s[i]*row[i,i] for i in I)==0 for row in rows)
    assert rank(rows)==9
    print("One vacuum shape: rank 9 of 10. Surviving direction: diag(-1,1,1,1).")
    alternate = []
    for r in (-1,1,2):
        A = {x:sum(t*step(m,(k,k),())[x]*(r if k==0 else 1)
                   for m,t in tidal.items() for k in I) for x in H}
        B = [dual(A,i,j) for i,j in sym]
        assert rank(B)==9 and all(sum(v[i,i] for i in space)==r*v[0,0] for v in B)
        alternate.append(B)
    assert all(rank(a+b)==10 for a,b in combinations(alternate,2))
    print("Time-step factors -1, 1, 2 select distinct lines. Each pair has joint rank 10.")
    probes = [(4,0,0,0)]+[inc((4,0,0,0),i,a) for i in space for a in (-1,1)]
    probes += [inc(inc((4,0,0,0),i),j) for i,j in combinations(space,2)]
    assert rank({(i,j):p[i]*p[j]*(1+(i!=j)) for i,j in sym} for p in probes)==10
    print("Quadratic readings at ten drifts span the symmetric table.")
    # An h_22 impulse at -e0 is invisible to the reverse time cut.
    # At its own site all second differences of the impulse equal +1.
    G00 = sum(s[i]*entry(step(m,(2,2),()),0,i,0,i) for m in sym for i in I)
    assert G00==-2
    print("Reverse-time counterexample at 0, immediate and one-tick delayed:",0,G00)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    clocks()
    contraction(jets())

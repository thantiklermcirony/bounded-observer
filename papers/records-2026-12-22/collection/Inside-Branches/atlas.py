"""Reproduce atlas.txt. Standard Python 3.9+, no data files or external packages.

Use all connected simple branching graphs up to six sites, up to relabelling.
Enumerate spin assignments directly. No imports from the rank computation.
"""
from collections import Counter
from itertools import combinations, permutations
from math import comb, gcd, prod


PAIRS = ((2,3), (3,4), (3,5), (6,12), (2,7))
# Counts of all connected and of connected branching isomorphism classes.
EXPECTED = {4:(6,4), 5:(21,19), 6:(112,110)}


def exact(a,b):
    q,r = divmod(a,b)
    assert not r
    return q


def connected_graphs(n):
    # Integer bit masks encode subsets of edges in the complete labelled graph.
    edges = list(combinations(range(n),2))
    bit = {e:1<<i for i,e in enumerate(edges)}
    seen = bytearray(1<<len(edges))
    for mask in range(len(seen)):
        if seen[mask]:
            continue
        graph = [e for e in edges if bit[e]&mask]
        if len(graph)<n-1:
            continue
        nb = [set() for _ in range(n)]
        for i,j in graph:
            nb[i].add(j)
            nb[j].add(i)
        seen_sites = {0}
        todo = [0]
        for i in todo:
            for j in nb[i]-seen_sites:
                todo.append(j)
                seen_sites.add(j)
        if len(seen_sites)!=n:
            continue
        # Remove exactly this isomorphism class from future consideration.
        for f in permutations(range(n)):
            image = sum(bit[min(f[i],f[j]),max(f[i],f[j])] for i,j in graph)
            seen[image] = 1
        yield graph,nb


def odd_sets(n,nb):
    for i,neighbours in enumerate(nb):
        if len(neighbours)<3:
            continue
        for size in range(3,n,2):
            for T in combinations([j for j in range(n) if j!=i],size):
                triples = list(combinations(sorted(neighbours.intersection(T)),3))
                if triples:
                    yield i,T,triples


def polynomial(edge_count,walls):
    # Coefficients to order 3 in (1+v)^(e-w) (1-v)^w.
    return tuple(sum((-1)**j*comb(walls,j)*comb(edge_count-walls,h-j)
                     for j in range(h+1)) for h in range(4))


def reduced(m,n):
    p,q = 2*m*n,m*m+n*n
    d = gcd(p,q)
    return p//d,q//d


def check(graph,nb,count,leading):
    n,e = len(nb),len(graph)
    terms = [polynomial(e,w) for w in range(e+1)]
    weights = []
    for pair in PAIRS:
        p,q = reduced(*pair)
        assert 2<p<q and gcd(p,q)==1
        weights.append((pair,p,q,[(q+p)**(e-w)*(q-p)**w for w in range(e+1)]))
    # Use -1 for a set bit. The product on any edge is then a sign.
    data = []
    for mask in range(1<<n):
        sites = [1-2*((mask>>j)&1) for j in range(n)]
        walls = sum(sites[i]!=sites[j] for i,j in graph)
        data.append((mask,sites,walls))
    for i,T,triples in odd_sets(n,nb):
        pinned = sum(1<<j for j in T)
        rows = {}
        for mask,sites,walls in data:
            rows.setdefault(mask&pinned,[]).append((sites[i],walls))
        L = 1<<len(T)
        F = 1<<(n-len(T))
        assert len(rows)==L and all(len(x)==F for x in rows.values())
        cases = []
        for U in triples:
            signs = [prod(1-2*((z>>j)&1) for j in U) for z in rows]
            cases.append(signs)
        # Conditional mean series through degree 3 from literal spin sums.
        local = []
        for row in rows.values():
            D = [sum(terms[w][h] for _,w in row) for h in range(4)]
            B = [sum(t*terms[w][h] for t,w in row) for h in range(4)]
            assert D[0]==F
            m = []
            for h in range(4):
                m.append(exact(B[h]-sum(D[j]*m[h-j] for j in range(1,h+1)),F))
            local.append(m)
        for signs in cases:
            coeff = [exact(sum(s*r[h] for s,r in zip(signs,local)),L) for h in range(4)]
            assert coeff==[0,0,0,-2]
            leading[n]+=1
        for pair,p,q,W in weights:
            # D and B are the pinned functions multiplied by q^e.
            D = [exact(sum(W[w] for _,w in row),F) for row in rows.values()]
            B = [exact(sum(t*W[w] for t,w in row),F) for row in rows.values()]
            assert min(D)>0
            # Product of the D values equals the determinant of multiplication
            # by D. Form the signed Walsh coefficient times that determinant
            # without floating point, then check the leading-term congruence.
            determinant = prod(D)
            columns = [b*exact(determinant,d) for b,d in zip(B,D)]
            for signs in cases:
                numerator = exact(sum(s*z for s,z in zip(signs,columns)),L)
                assert numerator!=0
                # numerator=q^(eL)*v^3*P(v), P in Z[v], P(0)=-2.
                assert exact(numerator,p**3)%p==(-2*pow(q,e*L-3,p))%p
                count[pair,n]+=1


def main():
    count,leading = Counter(),Counter()
    print("Direct integer enumeration, no external graph data or sampling.")
    print("Connected simple graphs up to relabelling. Branching means max degree >= 3.")
    print("N   connected   branching   conditional cubic coefficients per size pair")
    for n in (4,5,6):
        all_count = branching = 0
        for graph,nb in connected_graphs(n):
            all_count+=1
            if max(map(len,nb))>=3:
                branching+=1
                check(graph,nb,count,leading)
        assert (all_count,branching)==EXPECTED[n]
        print(f"{n}   {all_count:9d}   {branching:9d}   {leading[n]:6d}")
    print("Each case uses site i, odd pinned T excluding i, triple U of its neighbours in T.")
    print("m n   reduced v   N=4   N=5    N=6   nonzero")
    for pair in PAIRS:
        p,q = reduced(*pair)
        cells = [count[pair,n] for n in (4,5,6)]
        assert cells==[leading[n] for n in (4,5,6)]
        print(f"{pair[0]:1d} {pair[1]:2d}  {str(p)+'/'+str(q):>9s}   {cells[0]:3d}   {cells[1]:3d}   {cells[2]:4d}   {sum(cells):7d}")
    assert sum(count.values())==13390
    print(f"PASS {sum(leading.values())} direct series start [0,0,0,-2].")
    print(f"PASS {sum(count.values())} nonzero exact cubic coefficients and integer congruences.")


if __name__=="__main__":
    main()

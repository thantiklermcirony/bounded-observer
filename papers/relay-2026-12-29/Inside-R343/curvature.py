"""Exact sign tests on triangulated spheres. Standard library only.
Run python -B curvature.py. Add --extra to include both T=13 rows.
Search was exploratory. Every stated row is exhaustive within its own model.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import chain, combinations, combinations_with_replacement, permutations
from math import isqrt
import sys


def graph(faces, check=False):
    n = max(chain(*faces)) + 1
    # A sphere has exactly two incident faces on each edge.
    edge = {}
    neighbours = [set() for _ in range(n)]
    for i, face in enumerate(faces):
        for a, b in combinations(sorted(face), 2):
            edge.setdefault((a, b), []).append(i)
            neighbours[a].add(b)
            neighbours[b].add(a)
    dual = [set() for _ in faces]
    for a, b in edge.values():
        dual[a].add(b)
        dual[b].add(a)
    if check:
        assert all(len(set(face)) == 3 for face in faces)
        assert len(set(map(frozenset, faces))) == len(faces)
        assert n - len(edge) + len(faces) == 2
        assert len(reach(dual, 0)) == len(faces)
        assert all(len(orbit) == len(neighbours[v]) for v, orbit in links(faces))
    return neighbours, edge, dual


def reach(adj, i):
    seen = {i}
    queue = [i]
    for v in queue:
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                queue.append(u)
    return seen


def rings(g, limit):
    # Start at the smallest vertex and choose one orientation.
    def visit(path):
        a, b = path[0], path[-1]
        if len(path) >= 3 and a in g[b] and path[1] < b:
            yield path
        if len(path) < limit:
            for v in g[b]:
                if v > a and v not in path:
                    yield from visit(path + (v,))
    for v in range(len(g)):
        yield from visit((v,))


def cuts(g, edge, dual, total, k):
    # min(side,other) <= total/2. Only shorter rings could ever bind.
    limit = isqrt((total * k.denominator - 1) // (2 * k.numerator))
    for ring in rings(g, limit):
        boundary = [edge[min(a,b), max(a,b)]
                    for a,b in zip(ring, ring[1:] + ring[:1])]
        for a,b in boundary:
            dual[a].remove(b)
            dual[b].remove(a)
        side = reach(dual, boundary[0][0])
        assert len(side) < len(dual)
        for a,b in boundary:
            dual[a].add(b)
            dual[b].add(a)
        yield len(ring), int(k * len(ring)**2), side


def scores(g, faces):
    rows = []
    for face in faces:
        ball = set(face)
        row = []
        for _ in range(3):
            row.append(sum(6 - len(g[v]) for v in ball))
            ball = ball.union(*(g[v] for v in ball))
        rows.append(row)
    return list(zip(*rows))


def count(faces, t, k, check=False):
    g, edge, dual = graph(faces, check)
    m, loose = len(faces), t-len(g)
    total = m + 2*loose
    assert loose > 0 and total == 2*t-4
    constraints = []
    counts = Counter()
    zero = (0, [R(0)]*3)
    for length, cap, side in cuts(g, edge, dual, total, k):
        counts[length] += 1
        if cap < len(side) < m-cap:
            return zero
        if len(side)+2*loose > cap and total-len(side) > cap:
            constraints.append((cap, side))
    # A singleton face ring bounds occupancy if its opposite is large.
    # The exception on small spheres matters. Use the full condition there.
    candidates = (combinations if m-1 > 9*k and 5 > 9*k
                  else combinations_with_replacement)
    ok, freq = 0, [0]*m
    for state in candidates(range(m), loose):
        if any(q < len(s)+2*sum(i in s for i in state) < total-q
               for q,s in constraints):
            continue
        ok += 1
        for i in state:
            freq[i] += 1
    if not ok:
        return zero
    assert sum(freq) == loose * ok
    # Sum over states of [mean around a tagged loose block minus face mean].
    bias = []
    for col in scores(g, faces):
        tagged = R(sum(a*b for a,b in zip(col, freq)), loose)
        base = R(sum(col)*ok, m)
        if t==12 and k==R(1,2) and len(bias)==2:
            # Stronger pointwise claim. In every allowed picture the tagged
            # face attains 12, while the reference faces never exceed it.
            assert max(col)==12
            assert all(score==12 or visits==0 for score,visits in zip(col,freq))
        bias.append(tagged - base)
        if check:
            print("  score sums, tagged then uniform", tagged, "/", ok, "and", sum(col), "/", m)
    if check:
        print("  cycle counts by length", sorted(counts.items()))
        print("  legal faces indexed from zero", [i for i,v in enumerate(freq) if v])
        print("  bias by radius", *(x / ok for x in bias))
    return ok, bias


def links(faces):
    # The neighbours of v in cyclic order, recovered from incident triangles.
    for v in range(max(chain(*faces))+1):
        link = {}
        for f in faces:
            if v in f:
                a,b = set(f)-{v}
                link.setdefault(a, []).append(b)
                link.setdefault(b, []).append(a)
        assert all(len(y)==2 for y in link.values())
        orbit = [min(link)]
        for _ in range(len(link)-1):
            orbit.append(next(u for u in link[orbit[-1]] if len(orbit)==1 or u!=orbit[-2]))
        assert len(set(orbit))==len(link) and orbit[0] in link[orbit[-1]]
        yield v, orbit


def split(faces):
    # Inverse edge contraction. Swapping arcs only renames the two vertices.
    w = max(chain(*faces))+1
    for v, around in links(faces):
        fixed = [f for f in faces if v not in f]
        pairs = list(zip(around, around[1:]+around[:1]))
        for i,j in combinations(range(len(around)), 2):
            yield fixed + [(v,w,around[i]), (v,w,around[j])] + [
                (w if i<=p<j else v, a, b) for p,(a,b) in enumerate(pairs)]


def canon(faces):
    """Full graph symmetries, including reflections. Traverse from ordered triangle."""
    degree = Counter(chain(*faces))
    sig = [tuple(sorted(degree[v] for v in f)) for f in faces]
    low = min(sig)
    other = {}
    for a,b,c in faces:
        for u,v,t in ((a,b,c),(b,c,a),(a,c,b)):
            other.setdefault((min(u,v),max(u,v)),[]).append(t)
    def root(start):
        idx = dict(zip(start, range(3)))
        queue = list(combinations(start,2))
        seen = {frozenset(e) for e in queue}
        path = []
        for a,b in queue:
            u,v = other[min(a,b),max(a,b)]
            # At least one opposite was named by the introducing face.
            assert u in idx or v in idx
            if u not in idx:
                idx[u] = len(idx)
            if v not in idx:
                idx[v] = len(idx)
            if idx[u] > idx[v]:
                u,v = v,u
            path.extend((idx[u],idx[v]))
            for i in (u,v):
                for j in (a,b):
                    key = frozenset((i,j))
                    if key not in seen:
                        seen.add(key)
                        queue.append((i,j))
        assert len(seen)==len(other)
        return bytes(path)
    codes = Counter(root(s) for f,r in zip(faces,sig) if r==low for s in permutations(f)
                    if tuple(degree[i] for i in s)==low)
    name = min(codes)
    return name, codes[name]


def spheres(limit):
    candidates = [list(combinations(range(4),3))]
    for n in range(4,limit+1):
        classes = {}
        for f in candidates:
            code, symmetry = canon(f)
            classes[code] = f,symmetry
        yield n, list(classes.values())
        candidates = (new for f,_ in classes.values() for new in split(f))


# Two explicit fixed spheres. Labels are vertices. A face is a triple.
A = [(2,4,6),(3,4,6),(5,6,8),(2,5,8),(2,6,8),(1,3,4),(1,2,4),(0,1,5),
     (0,1,3),(0,5,7),(0,3,7),(5,6,7),(3,6,7),(1,2,9),(1,5,9),(2,5,9)]
B = [(0,1,2),(1,2,4),(2,3,4),(0,2,3),(4,6,7),(1,4,6),(6,8,9),(7,8,9),
     (1,6,8),(6,7,9),(3,5,10),(5,8,10),(0,3,5),(3,4,10),(4,7,10),
     (7,8,10),(1,5,8),(0,1,5)]


def main(extra):
    half = R(1,2)
    print("Fixed A, T=11")
    z,m = count(A,11,half,True)
    assert z==10 and m[0]/z == R(1,10)
    print("Fixed B, T=12")
    z,m = count(B,12,half,True)
    assert z==2 and m[2]/z == R(1,6)
    cases = [(t,half) for t in (7,8,10,12)]
    if extra:
        cases += [(13,half),(13,R(1))]
    table = {key:[] for key in cases}
    for n,webs in spheres(max(t for t,k in cases)-1):
        print("Vertices", n, "classes", len(webs))
        assert len(webs)==[1,1,2,5,14,50,233,1249,7595][n-4]
        for t,k in cases:
            if t<=n:
                continue
            mu,z = [R(0)]*3, R(0)
            pos,neg,active = 0,0,0
            for f,m in webs:
                q,b = count(f,t,k)
                z += R(q,m)
                for j in range(3):
                    mu[j] += b[j]/m
                active += q>0
                pos += b[2]>0
                neg += b[2]<0
            table[t,k].append((n,z,mu))
            if t==12:
                print("  T=12 active,positive,negative at r=2",active,pos,neg,"weight",z,"bias sum",mu[2])
    for (t,k),rows in table.items():
        z = sum(row[1] for row in rows)
        values = [sum(row[2][j] for row in rows)/z for j in range(3)]
        print("T",t,"k",k,"conditioned weight",z,"bias at radii 0,1,2", *values)
        pooled = sum((t-n)*mu[2] for n,_,mu in rows)/sum((t-n)*w for n,w,_ in rows)
        print("  Pooling loose blocks instead gives",pooled,"at r=2")
        if t==10:
            assert values[1]==R(690,17759)
        if t==12:
            assert values[2]==R(25,36648)
            assert pooled==R(5,12512)
            print("  Every allowed tagged face scores 12. No reference face exceeds 12.")
        if t==13:
            assert values[2]==(R(185,66764) if k==half else R(276662,72802665))
    print("All checks passed.")


if __name__=="__main__":
    if not __debug__ or sys.argv[1:] not in ([],["--extra"]):
        raise SystemExit("Enable assertions and run curvature.py [--extra]")
    main("--extra" in sys.argv)

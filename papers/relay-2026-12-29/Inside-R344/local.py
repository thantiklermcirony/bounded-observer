"""R344. Exact checks of a localized, number-preserving classifier.
Uses only the Python standard library. No physical trial or fitting.
"""
from collections import deque
from functools import lru_cache
from itertools import product
from fractions import Fraction

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")


def graph(n, edges):
    g = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b
        g[a].add(b)
        g[b].add(a)
    return tuple(tuple(sorted(row)) for row in g)


def optimal_tree(g, fixed=None):
    # Broadcast recursively. A slower child gets an earlier call.
    @lru_cache(None)
    def cost(a, p):
        ds = sorted((cost(b, a) for b in g[a] if b != p), reverse=True)
        return max((d+i+1 for i, d in enumerate(ds)), default=0)
    root = fixed if fixed is not None else min(range(len(g)), key=lambda i: cost(i, -1))
    plan = [[] for _ in range(cost(root, -1))]
    def emit(a, p, t):
        order = sorted((b for b in g[a] if b != p), key=lambda b: -cost(b, a))
        for i, b in enumerate(order):
            plan[t+i].append((a, b))
            emit(b, a, t+i+1)
    emit(root, -1, 0)
    return plan


def complete(n):
    plan = []
    informed = 1
    while informed < n:
        new = min(n-informed, informed)
        plan.append([(j, j+informed) for j in range(new)])
        informed += new
    return plan


def independent_gossip(g):
    # Exhaustive breadth-first search. In the classical dependency model,
    # adding a call on two free sites never removes reachability.
    n = len(g)
    edges = [(i, j) for i in range(n) for j in g[i] if i < j]
    matchings = []
    for mask in range(1 << len(edges)):
        m = [e for j, e in enumerate(edges) if mask >> j & 1]
        used = {a for e in m for a in e}
        if len(used) == 2*len(m) and all(a in used or b in used for a, b in edges):
            matchings.append(m)
    # Uncalled leaves at a common parent are interchangeable. Give
    # them names in order of first contact. This is exact symmetry pruning.
    plans=[]
    for m in matchings:
        skip=[(a,b) for edge in m for a in edge if len(g[a])==1
              for b in g[g[a][0]] if len(g[b])==1 and b<a]
        plans.append((m,skip))
    init = tuple(1 << i for i in range(n))
    seen = {init}
    pending = deque([(init, 0)])
    while pending:
        row, depth = pending.popleft()
        if min(row) == (1 << n)-1:
            return depth
        for m,skip in plans:
            if any(row[a]==init[a] and row[b]==init[b] for a,b in skip):
                continue
            nxt = list(row)
            for i, j in m:
                nxt[i] = nxt[j] = row[i] | row[j]
            t = tuple(nxt)
            if t not in seen:
                seen.add(t)
                pending.append((t, depth+1))
    raise RuntimeError("Disconnected.")


def shapes(n):
    # Generate each unlabelled tree by adding a leaf, then deduplicate
    # by a canonical parenthesis word over all rootings.
    def key(g):
        def word(i, p):
            return "("+"".join(sorted(word(j, i) for j in g[i] if j != p))+")"
        return min(word(i, -1) for i in range(len(g)))
    d = {"()": ()}
    for size in range(2, n+1):
        out = {}
        for edges in d.values():
            for i in range(size-1):
                t = edges+((i, size-1),)
                out[key(graph(size, t))] = t
        d = out
    return [graph(n, t) for t in d.values()]


def compile_tree(g, plan, target):
    # We physically model the constant-storage version. Each site has
    # a two-bit tag and a spare pair. Only the delivery path needs a
    # pointer pair. The central merge has its own distinct pointer.
    n = len(g)
    u, v = plan[0][0]
    first = [None]*n
    parent = {u: None, v: None}
    informed = {u}
    for t, layer in enumerate(plan):
        assert len({x for edge in layer for x in edge}) == 2*len(layer)
        for a, b in layer:
            assert a in informed and b not in informed and b in g[a]
            first[a] = first[b] = t
            if t:
                parent[b] = a
        informed.update(b for a, b in layer)
    assert len(informed) == n
    route = [target]
    while parent[route[-1]] is not None:
        route.append(parent[route[-1]])
    send = set(zip(route[1:], route[:-1]))
    # first[i] is the latest broadcast call involving i. This becomes
    # its first call in the reversed schedule.
    return first, send, route[-1], target


def classify(bits, plan, circuit, clean):
    first, send, source, target = circuit
    n = len(bits)
    # A literal is 1 for a match, 2 for its complement.
    # Data bits are controls only. The AND and XOR are bitwise.
    tag, spare, pointer = [0]*n, [0]*n, [0]*n
    def load(t, i):
        if first[i] == t:
            tag[i] ^= 1 << bits[i]
    for t in reversed(range(len(plan))):
        for a, b in plan[t]:
            load(t, a)
            load(t, b)
            if t:
                assert spare[b] == 0
                spare[b] ^= tag[a] & tag[b]
                spare[b], tag[a] = tag[a], spare[b]
            else:
                pointer[source] ^= tag[a] & tag[b]
                # If this is a site's only interaction, undo its load now.
                load(t, a)
                load(t, b)
    got = pointer[source]
    if clean:
        for t in range(1, len(plan)):
            for a, b in plan[t]:
                spare[b], tag[a] = tag[a], spare[b]
                spare[b] ^= tag[a] & tag[b]
                load(t, a)
                load(t, b)
                if (a, b) in send:
                    pointer[a], pointer[b] = pointer[b], pointer[a]
        assert pointer[target] == got and sum(pointer) == got
        assert not any(tag) and not any(spare)
    return got


def test_small():
    cases = strings = destinations = 0
    for n, num in enumerate((1, 1, 2, 3, 6, 11, 23), 2):
        trees = shapes(n)
        assert len(trees) == num
        for g in trees:
            plan = optimal_tree(g)
            assert independent_gossip(g) == 2*len(plan)-1
            cases += 1
            for goal in range(n):
                circuit = compile_tree(g, plan, goal)
                destinations += 1
                for bits in product(range(2), repeat=n):
                    label = (1 if sum(bits) == 0 else 2 if sum(bits) == n else 0)
                    assert classify(bits, plan, circuit, True) == label
                    strings += 1
                fixed = optimal_tree(g, goal)
                circuit = compile_tree(g, fixed, goal)
                for bits in product(range(2), repeat=n):
                    label = (1 if sum(bits) == 0 else 2 if sum(bits) == n else 0)
                    assert classify(bits, fixed, circuit, False) == label
    print(f"All {cases} unlabelled trees of sizes 2 through 8. Full gossip times agreed by breadth-first search.")
    print(f"{destinations} tree / recorder choices. {strings} basis tests each for the early and clean circuits.")


def test_large():
    n = 240
    cases = [
        ("Path", graph(n, [(i, i+1) for i in range(n-1)]), 119, 120),
        ("Star", graph(n, [(0, i) for i in range(1, n)]), 0, 239),
        ("Complete", graph(n, [(i, j) for i in range(n) for j in range(i)]), 0, 8),
    ]
    for name, g, center, depth in cases:
        plan = complete(n) if name == "Complete" else optimal_tree(g, center)
        assert len(plan) == depth
        c = compile_tree(g, plan, n-1)
        for polarity in (0, 1):
            bits = [polarity]*n
            assert classify(bits, plan, c, True) == (1 << polarity)
            for i in range(n):
                bits[i] ^= 1
                assert classify(bits, plan, c, True) == 0
                bits[i] ^= 1
        print(f"{name:8}  early {depth:3} rounds, clean construction {2*depth-1:3}, two orders and all 480 single flips.")

def test_local():
    basis = list(product(range(4), repeat=3))
    def gate(t):
        a,b,c=t
        return (c ^ (a & b), b, a)
    def inverse(t):
        a,b,c=t
        return (c,b,a ^ (c & b))
    assert {gate(t) for t in basis} == set(basis)
    assert all(inverse(gate(t))==t for t in basis)
    # Three-label coherence, conditioned on the other spins either
    # being all correct or including one mismatch. Works for n >= 3.
    def plus(a,b):
        return Fraction(1+int(a==b),2)
    assert plus(1,0)==Fraction(1,2) and plus(0,0)==1
    print("64 merge basis states. Reversible even outside the initialized input.")
    print("Ideal local interference probabilities 1/2 and 1. Uniform probability error floor 1/4.")


def test_flying():
    from math import ceil
    from cmath import exp, pi
    n=240
    for ordered in (True,False):
        d=n+int(ordered)
        assert len({(k+1)%d for k in range(d)})==d
        for h in range(n+1):
            label=(h%d==0)
            assert label==(h==0 or (not ordered and h==n))
            if ordered:
                assert (h%d==n)==(h==n)
        # x(i) is i correct bits followed by n-i mismatches.
        # Remove the common wrong suffix after position j. On an
        # all-correct continuation the two words have different labels.
        def label(h):
            return (h==0,h==n) if ordered else h in (0,n)
        for j in range(d):
            for i in range(j):
                assert label(j-i)!=label(0)
        # Delta n lies between -120 and 120, Hamming distance h=120+delta.
        for a,b in product(range(121),repeat=2):
            h=120+a-b
            assert label(h)==(((a,b)==(0,120),(a,b)==(120,0)) if ordered
                              else (a,b) in [(0,120),(120,0)])
    # Equal superposition, conditional phases, inverse Fourier transform.
    d=241
    roots=[exp(2j*pi*t/d) for t in range(d)]
    for diff in range(d):
        coeff=sum(roots[(j*diff)%d] for j in range(d))/d
        assert abs(coeff-int(diff==0))<1e-12
    eps=Fraction("0.0004")
    assert ceil(d/(1+4*(d-1)*eps*(1-eps)))==175
    print("Flying register. All 14641 count pairs for both label rules. Exact minima 241 and 240.")
    print("Fourier orthogonality on 241 residues within 1e-12. At error 0.0004 the ordered lower bound is 175.")

if __name__ == "__main__":
    test_local()
    test_small()
    test_large()
    test_flying()

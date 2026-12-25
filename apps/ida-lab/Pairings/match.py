"""Exact compatibility of two outcome tables. No identities are matched."""
from fractions import Fraction as F
from collections import deque
from itertools import product
from math import lcm
from choice import GROUPS, RULES, contrast, read


def histogram(data, name, n):
    return {(i, j): w*(n//GROUPS[name]) for i, row in enumerate(data[name])
            for j, w in enumerate(row) if w}


def best(x, y, allowed):
    """Largest mass on allowed pairs. Return a complete maximizing table.
    Verify an equal cut bound as well as both margins."""
    a, b = list(x), list(y)
    n = sum(x.values())
    assert n == sum(y.values())
    # Nodes: left, right, source and sink.
    k = len(a)
    s = k+len(b)
    t = s+1
    c = [[0]*(t+1) for _ in range(t+1)]
    for i, p in enumerate(a):
        c[s][i] = x[p]
        for j, q in enumerate(b, k):
            if allowed(p, q):
                c[i][j] = n+1
    for j, q in enumerate(b, k):
        c[j][t] = y[q]
    r = [row.copy() for row in c]
    total = 0
    while True:
        prev, queue = {s: None}, deque([s])
        while queue:
            i = queue.popleft()
            for j, z in enumerate(r[i]):
                if z and j not in prev:
                    prev[j] = i
                    queue.append(j)
        if t not in prev:
            break
        path = []
        v = t
        while v != s:
            path.append((prev[v], v))
            v = prev[v]
        inc = min(r[i][j] for i, j in path)
        total += inc
        for i, j in path:
            r[i][j] -= inc
            r[j][i] += inc
    assert total == sum(w for i in prev for j,w in enumerate(c[i]) if j not in prev)
    pairs = {}
    for i, p in enumerate(a):
        for j, q in enumerate(b, k):
            z = min(r[s][i], r[j][t])
            r[s][i] -= z
            r[j][t] -= z
            pairs[p,q] = r[j][i]+z
    assert all(z >= 0 for z in pairs.values())
    assert all(sum(pairs[p,q] for q in b)==x[p] for p in a)
    assert all(sum(pairs[p,q] for p in a)==y[q] for q in b)
    assert sum(z for (p,q),z in pairs.items() if allowed(p,q))==total
    return F(total,n), pairs


def limits(x, y, event):
    n = sum(x.values())
    hi, top = best(x, y, event)
    other, bottom = best(x, y, lambda p,q: not event(p,q))
    lo = 1-other
    assert 0 <= lo <= hi <= 1
    assert sum(z for k,z in bottom.items() if event(*k)) == lo*n
    assert sum(z for k,z in top.items() if event(*k)) == hi*n
    return lo, hi


def main():
    data = read()
    for run in ('E3','E4'):
        a, b = run+'-3', run+'-2'
        n = lcm(GROUPS[a],GROUPS[b])
        x, y = histogram(data,a,n), histogram(data,b,n)
        print(run,'100% vs 50%, common denominator',n)
        for cap in range(5):
            rules = [t for t in RULES if cap==4 or t[cap+1]==5]
            # Is the first outcome at least as good by EVERY rule?
            def weak(p, q):
                return q[1]==0 or q[0]>cap or (p[0]<=q[0] and p[1]>=q[1])
            for p,q in product(product(range(5),repeat=2),repeat=2):
                assert weak(p,q)==all((p[1]>=t[p[0]]) >= (q[1]>=t[q[0]]) for t in rules)
            deficit = 1-best(x,y,weak)[0]
            reverse = 1-best(y,x,weak)[0]
            deltas = [contrast(data,run,t) for t in rules]
            assert deficit == max(0,-min(deltas))
            assert reverse == max(0,max(deltas))
            print('cap',cap,'min violating 100 >= 50',deficit,
                  'min violating 50 >= 100',reverse)
        for label, event in [
            ('fewer mentions AND more correct',lambda p,q: p[0]<q[0] and p[1]>q[1]),
            ('fewer mentions AND no fewer correct',lambda p,q:p[0]<q[0] and p[1]>=q[1]),
            ('fewer mentions BUT fewer correct',lambda p,q:p[0]<q[0] and p[1]<q[1]),
            ('worse on both counts',lambda p,q:p[0]>q[0] and p[1]<q[1]),
        ]:
            lo,hi=limits(x,y,event)
            print(label,lo,hi,'|',f'{float(100*lo):.2f} to {float(100*hi):.2f}%')
        for t in RULES:
            rule = lambda p: p[1]>=t[p[0]]
            ax = F(sum(x[p] for p in x if rule(p)),n)
            by = F(sum(y[q] for q in y if rule(q)),n)
            lo,hi=limits(x,y,lambda p,q: rule(p) and not rule(q))
            assert lo==max(0,ax-by) and hi==min(ax,1-by)
    print('All 250 binary ranges, 8 joint ranges and 20 directional deficits checked.')
    print('Compatibility with empirical margins only. No individual response observed.')


if __name__ == '__main__':
    main()

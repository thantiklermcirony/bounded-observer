"""Classify absence graphs and compare with the rank of the incidence map."""
from itertools import combinations
from collections import Counter


def alternating(n, edges):
    nbr = [[] for i in range(n)]
    for i,j in edges:
        nbr[i].append(j)
        nbr[j].append(i)
    labels = [0]*n
    modes = []
    for i in range(n):
        if labels[i]:
            continue
        labels[i] = 1
        good = True
        group = [i]
        for j in group:
            for k in nbr[j]:
                if not labels[k]:
                    labels[k] = -labels[j]
                    group.append(k)
                elif labels[k]==labels[j]:
                    good = False
        if good:
            modes.append([labels[l] if l in group else 0 for l in range(n)])
    return modes


def modrank(rows):
    # Odd-characteristic elimination on the unsigned incidence rows.
    p = 101
    base = {}
    for line in rows:
        a = list(line)
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in base:
                base[i] = [z*pow(a[i],-1,p)%p for z in a]
                break
            a = [(z-a[i]*v)%p for z,v in zip(a,base[i])]
    return len(base)


for n in [5,6]:
    pairs = list(combinations(range(n),2))
    rows = {e:tuple(int(j in e) for j in range(n)) for e in pairs}
    c = Counter()
    for mask in range(1<<len(pairs)):
        absent = [e for j,e in enumerate(pairs) if mask >> j & 1]
        modes = alternating(n,absent)
        b = len(modes)
        assert modrank([rows[e] for e in absent])==n-b
        assert not any(v[i]+v[j] for v in modes for i,j in absent)
        # Project out the uniform vector. If the graph is empty, one mode is lost.
        assert modrank(modes+[[1]*n])-1==b-int(not absent)
        if b>=2:
            assert modrank(modes[:2]+[[1]*n])==3
        if all(2*sum(i in e for e in absent)>n for i in range(n)):
            assert b==0
        c[min(b,2)] += 1
    print("sites",n,"graphs",sum(c.values()),"b = 0, 1, at least 2",c[0],c[1],c[2])
    # For each pair of sampled counts build f and g giving ranks 1 and 2.
    for i,j in combinations(range(1,n),2):
        # f(k)=(k-i)+(k-j), g(k)=(k-i)-(k-j)
        f,g = (-(i+j),2),(j-i,0)
        assert modrank([f,g]) == 2
        for k in range(1,n):
            assert ((f[0]+f[1]*k)**2 == (g[0]+g[1]*k)**2)==(k in (i,j))
print("All incidence, centring, density and two-sample checks passed.")

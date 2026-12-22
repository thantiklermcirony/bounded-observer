"""Exact checks for Modes.md, standard library only. Run without -O."""
from fractions import Fraction as F
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions.")

def eliminate(M, inverse=False):
    n = len(M)
    a = [row[:] + ([F(i == j) for j in range(n)] if inverse else [])
         for i, row in enumerate(M)]
    r = 0
    for j in range(n):
        p = next((i for i in range(r, n) if a[i][j]), None)
        if p is None:
            continue
        a[p], a[r] = a[r], a[p]
        a[r] = [x/a[r][j] for x in a[r]]
        for i in range(n):
            if i != r and a[i][j]:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[r])]
        r += 1
    if not inverse:
        return r
    assert r == n
    return [row[n:] for row in a]

def mul(A, B):
    cols = list(zip(*B))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]

def cheb(step, initial, tmax):
    X, Y = initial, step(initial)
    yield X
    yield Y
    for _ in range(2, tmax+1):
        X, Y = Y, [[2*y-x for x, y in zip(a, b)] for a, b in zip(X, step(Y))]
        yield Y

def check(name, edges, root, v=F(4, 5), unequal=False, frustrated=False):
    n = 1 + max(max(pair) for pair in edges)
    sites, states = range(n), range(1 << n)
    nbr = [set() for _ in sites]
    w = {}
    for k, (i, j) in enumerate(edges):
        nbr[i].add(j)
        nbr[j].add(i)
        w[i, j] = (F(k+2, k+5) if unequal else -v if frustrated and k == 0 else v)
    direct6 = not unequal and max(map(len, nbr)) <= 3
    C = (1+v*v)*(1+3*v*v)/8 if direct6 else F(1, 2)
    rho = [C/n if not unequal else C*F(2*i+2, n*(n+1)) for i in sites]
    S = [[1-2*((x >> i) & 1) for i in sites] for x in states]
    u = [prod(1+vij*s[i]*s[j] for (i, j), vij in w.items()) for s in S]
    total = sum(u)
    pi = [a/total for a in u]
    dual = [[pi[x]*S[x][i] for x in states] for i in sites]
    G = mul(dual, S)
    Q = eliminate(G, True)
    # Conditional redraw flips i with probability p[x][i].
    flip = [[x ^ (1 << i) for i in sites] for x in states]
    p = [[u[y]/(u[x]+u[y]) for y in flip[x]] for x in states]
    B = [[2*S[x][i]*p[x][i] for i in sites] for x in states]
    D = mul(dual, B)
    d = [D[i][i] for i in sites]
    assert all(D[i][j] == (i == j)*d[i] for i in sites for j in sites)
    pred = mul(S, mul(Q, D))
    resid = [[B[x][i]-pred[x][i] for i in sites] for x in states]
    Z = mul([[pi[x]*resid[x][i] for x in states] for i in sites], resid)
    rank = eliminate(Z)
    branches = {i for i in sites if len(nbr[i]) >= 3}
    assert all(Z[i][i] == d[i]*(1-d[i]*Q[i][i]) for i in sites)
    assert all((Z[i][i] > 0) == (i in branches) for i in sites)
    if max(map(len, nbr)) <= 3:
        assert rank == len({frozenset(nbr[i]) for i in branches})
    if len(edges) == n-1:
        assert all(not Z[i][j] for i in sites for j in sites if i != j)

    def advance(X):
        return [[X[x][j]+sum(rho[i]*p[x][i]*(X[y][j]-X[x][j])
                             for i, y in enumerate(flip[x])) for j in sites]
                for x in states]

    I = [[F(i == j) for j in sites] for i in sites]
    H = [[I[i][j]-Q[i][j]*rho[j]*d[j] for j in sites] for i in sites]
    dist = [[0 if i == j else 1 if i in nbr[j] else n for j in sites] for i in sites]
    for k in sites:
        for i in sites:
            for j in sites:
                dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])
    r = [min((dist[i][j] for j in branches), default=-1) for i in sites]
    tmax = max(6, 2*max(r)+2, max(map(max, dist))+1)
    T = [mul(dual, X) for X in cheb(advance, S, tmax)]
    Tlin = [mul(G, X) for X in cheb(lambda x: mul(H, x), I, tmax)]
    assert T[:2] == Tlin[:2]
    ordinary = [G]
    X = S
    for _ in range(tmax):
        X = advance(X)
        ordinary.append(mul(dual, X))
    # Positive-coupling bound with J replaced by the smaller tanh J.
    m = [rho[i]*4*p[0][i]*(1-p[0][i]) for i in sites]
    gram = [[(T[t][i][j] if t < 2 else (T[2][i][j]+G[i][j])/2)
             for b in range(2) for j in sites for t in [a+b]]
            for a in range(2) for i in sites]
    assert eliminate(gram) == n+rank
    for i in sites:
        bound = [F(0)]*n
        bound[i] = m[i]
        for j in sorted(sites, key=lambda j: dist[i][j]):
            if j != i:
                bound[j] = 2*m[j]*sum(w.get((j, k), w.get((k, j)))*bound[k]
                                      for k in nbr[j] if dist[i][k] == dist[i][j]-1)
        loss = 1-T[1][i][i]
        assert (T[2][i][i]-1+4*loss)/(2*loss) == rho[i]
        for j in sites:
            diff = T[2][i][j]-Tlin[2][i][j]
            assert diff == 2*rho[i]*rho[j]*Z[i][j]
            if i == j:
                continue
            cross = T[2][i][j]-G[i][j]
            assert (cross != 0) == (j in nbr[i])
            if cross:
                assert cross*w.get((i, j), w.get((j, i))) < 0
            else:
                assert Z[i][j] == -d[i]*d[j]*Q[i][j]
            ell = dist[i][j]
            assert all(M[i][j] == G[i][j] for M in T[:ell+1])
            drop = G[i][j]-T[ell+1][i][j]
            assert drop == 2**ell*(G[i][j]-ordinary[ell+1][i][j])
            if not frustrated:
                assert drop >= bound[j] > 0
        if r[i] < 0:
            assert T == Tlin
            continue
        t = 2*r[i]+2
        assert all(a[i][i] == b[i][i] for a, b in zip(T[:t], Tlin[:t]))
        coeff = [[F(i == j)] for j in sites]
        for _ in range(r[i]):
            coeff = mul(H, coeff)
        a = [rho[j]*coeff[j][0] for j in sites]
        gap = 2**(t-1)*sum(a[j]*a[k]*Z[j][k] for j in sites for k in sites)
        assert T[t][i][i]-Tlin[t][i][i] == gap
        assert frustrated or gap > 0
    t = 2*r[root]+2
    gap = T[t][root][root]-Tlin[t][root][root]
    print(f"{name:17} {n:2}  {rank:2}    {root}  {r[root]:2}   {t or '-'}   {float(gap):.8g}")
    if name == "three-star":
        R = 1/(1+3*v*v)
        assert Z[0][0] == d[0]*4*v**6*R
        assert d[0] == (1-v*v)**2*(1+2*v*v)*R
        # Replace the site selector with a pulse on the centre alone.
        def pulse(X):
            return [[X[x][0]+C*p[x][0]*(X[flip[x][0]][0]-X[x][0])] for x in states]
        def scalar(b):
            c, s = 1, b
            for _ in range(13):
                yield c
                c, s = s, 2*b*s-c
        h = [[I[i][j]-Q[i][j]*C*d[j]*(j == 0) for j in sites] for i in sites]
        local = cheb(pulse, [[s[0]] for s in S], 12)
        small = cheb(lambda x: mul(h, x), I, 12)
        for t, (X, Y, a, b) in enumerate(zip(local, small, scalar(1-C), scalar(1-C*d[0]*Q[0][0]))):
            assert mul([dual[0]], X)[0][0] == 1-d[0]*(1-a)
            assert mul([G[0]], Y)[0][0] == 1-(1-b)/Q[0][0]
        assert t == 12
        print("  center d =", d[0], " Z/d =", Z[0][0]/d[0],
              " local T2 gap =", 2*C*C*Z[0][0])
    if name == "K2,3":
        assert (1-v*v)*Q[0][1] == F(-76, 1125)
        assert Z[0][0] == Z[0][1] == Z[1][1]
        print("  hubs Q01 =", Q[0][1], " Z01 =", Z[0][1], " T2_01 = G01 =", G[0][1])
        print("  linear T2_01 =", Tlin[2][0][1], " actual minus linear =", T[2][0][1]-Tlin[2][0][1])
    if frustrated:
        assert all(M[0][2] == 0 for M in T)
        print("  opposite corners 0,2 have zero transfer through t =", tmax)

if __name__=="__main__":
    print("Exact rational checks, rounded final column. r=-1 means no branch.")
    print("graph              N  rank root  r   t   first return excess")
    path = [(0, 1), (1, 2), (2, 3), (3, 4)]
    star = [(0, 1), (0, 2), (0, 3)]
    check("path", path, 0)
    check("cycle", path+[(4, 0)], 0)
    check("three-star", star, 0)
    check("extended arm", star+[(3, 4)], 4)
    check("adjacent forks", star+[(3, 4), (3, 5)], 2)
    check("K2,3", [(i, j) for i in range(2) for j in (2, 3, 4)], 2, F(1, 2))
    check("K3,3", [(i, j) for i in range(3) for j in (3, 4, 5)], 0)
    check("unequal degree 4", star+[(0, 4), (3, 5), (4, 5)], 5, unequal=True)
    check("frustrated square", path[:3]+[(3, 0)], 0, frustrated=True)
    print("All single-site returns and all pair transfers checked.")

"""R574. Exact 3D test of clock and Voronoi compatibility. Python standard library."""
from fractions import Fraction as F
from itertools import combinations, product

AX = range(3)
ZERO = (F(0),) * 3


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mv(A, x):
    return tuple(dot(row, x) for row in A)


def det(a, b, c):
    return sum(a[t] * (b[(t+1)%3]*c[(t+2)%3] - b[(t+2)%3]*c[(t+1)%3]) for t in AX)


def solve(A, B):
    rows = [list(a) + list(b) for a, b in zip(A, B)]
    # Pinned Laplacian and Gram matrices are positive definite.
    for i, row in enumerate(rows):
        pivot = row[i]
        assert pivot > 0
        row[:] = [x/pivot for x in row]
        for j, other in enumerate(rows):
            if j != i:
                other[:] = [x-other[i]*y for x, y in zip(other, row)]
    return tuple(tuple(row[len(A):]) for row in rows)


def inverse(A):
    return solve(A, [[F(i == j) for j in AX] for i in AX])


def rev(e):
    i, j, h = e
    return j, i, tuple(-x for x in h)


def steps(edges, Y):
    return {(i,j,h): tuple(Y[j][t]+h[t]-Y[i][t] for t in AX) for i,j,h in edges}


def total(row, i):
    return sum(x for e,x in row.items() if e[0] == i)


def corners(planes):
    vertices = {}
    for a, b, c in combinations(planes, 3):
        A, B, C = (planes[e] for e in (a, b, c))
        den = det(A[0], B[0], C[0])
        if not den:
            continue
        columns = list(zip(A[0], B[0], C[0]))
        rhs = (A[1]/2, B[1]/2, C[1]/2)
        x = tuple(det(*(columns[:t] + [rhs] + columns[t+1:]))/den for t in AX)
        if all(2*dot(n,x) <= r for n,r in planes.values()):
            active = {e for e,(n,r) in planes.items() if 2*dot(n,x) == r}
            assert active == {a, b, c}  # no extra tie
            vertices[x] = active
    assert vertices
    return vertices


def around(vertices, e):
    ring = [x for x, active in vertices.items() if e in active]
    assert len(ring) >= 3
    cycle = [ring[0]]
    while True:
        x = cycle[-1]
        neighbours = [y for y in ring if len(vertices[x] & vertices[y]) == 2]
        assert len(neighbours) == 2
        y = next(y for y in neighbours if len(cycle) == 1 or y != cycle[-2])
        if y == cycle[0]:
            assert len(cycle) == len(ring)
            return cycle
        assert y not in cycle
        cycle.append(y)


def voronoi(edges, Y, G):
    """Recover F/(length*period_volume) and cell fractions by two determinant sums."""
    U = steps(edges, Y)
    inv = inverse(G)
    assert len(set(Y)) == len(Y) and all(0 <= x < 1 for y in Y for x in y)
    weights, fractions = {}, []
    for i in range(len(Y)):
        planes = {e:(mv(G,u), dot(mv(G,u), u)) for e,u in U.items() if e[0] == i}
        # Boundedness in coordinates G*x for these fixtures.
        for t,s in product(AX, (-1,1)):
            assert any(s*U[e][t] > 0 and not any(U[e][t+1:]) for e in planes)
        vertices = corners(planes)
        r2 = max(dot(x, mv(G,x)) for x in vertices)
        size = 1
        while size*size <= 4*r2*max(inv[t][t] for t in AX):
            size += 1
        for j in range(len(Y)):
            for h in product(range(-size, size+1), repeat=3):
                if (i,j,h) in planes or (i == j and h == (0,0,0)):
                    continue
                u = tuple(Y[j][t]+h[t]-Y[i][t] for t in AX)
                if any(u[t]**2 > 4*r2*inv[t][t] for t in AX):
                    continue
                n = mv(G,u)
                r = dot(u,n)
                assert r > 4*r2 or all(2*dot(x,n) < r for x in vertices)
        volume = F(0)
        for e, (_,r) in planes.items():
            ring = around(vertices, e)
            pairs = list(zip(ring, ring[1:] + ring[:1]))
            weights[e] = abs(sum(det(U[e], x, y) for x,y in pairs))/(2*r)
            volume += sum(abs(det(ring[0], x, y)) for x,y in pairs)/6
        fractions.append(volume)
    assert sum(fractions) == 1
    assert all(weights[rev(e)] == w > 0 for e,w in weights.items())
    return weights, tuple(fractions)


def source(Y, scale, gain):
    n = len(Y)
    cells = list(product(*map(range, scale)))
    assert len(cells) == n
    G = tuple(tuple((F(i == j)-F(1,4))*scale[i]*scale[j] for j in AX) for i in AX)
    edges = []
    for i, s, t in product(range(n), (-1,1), product((0,1), repeat=3)):
        if any(t):
            h, dest = zip(*(divmod(x+s*v, k) for x,v,k in zip(cells[i],t,scale)))
            edges.append((i,cells.index(dest),h))
    geometric, volumes = voronoi(edges, Y, G)
    P = {e:gain*w/volumes[e[0]] for e,w in geometric.items()}
    return P, volumes, tuple(tuple(x/gain for x in row) for row in G)


def stationary_flow(P):
    """P uses arbitrary finite tuple marks. True holds are implicit."""
    n = 1+max(i for i,j,h in P)
    mass = {0:F(1)}
    for _ in range(n):
        for e,p in P.items():
            i, j, h = e
            assert p > 0 and (i != j or any(h))
            if i in mass:
                mass.setdefault(j, mass[i]*p/P[rev(e)])
    pi = tuple(mass[i]/sum(mass.values()) for i in range(n))
    assert all(total(P, i) <= 1 for i in range(n))
    c = {e:pi[e[0]]*p for e,p in P.items()}
    assert all(c[e] == c[rev(e)] for e in c)
    return pi, c


def harmonic(c):
    n = 1+max(i for i,j,h in c)
    L = [[F(0)]*n for _ in range(n)]
    rhs = [list(ZERO) for _ in range(n)]
    for (i,j,h), w in c.items():
        L[i][i] += w
        L[i][j] -= w
        for a in AX:
            rhs[i][a] += w*h[a]
    Y = (ZERO,) + solve([row[1:] for row in L[1:]], rhs[1:])
    U = steps(c, Y)
    assert all(sum(c[e]*u[t] for e,u in U.items() if e[0] == i) == 0
               for i in range(n) for t in AX)
    H = tuple(tuple(sum(c[e]*u[a]*u[b] for e,u in U.items())/2 for b in AX) for a in AX)
    G = inverse(H)
    moments = {e:c[e]*dot(u, mv(G,u)) for e,u in U.items()}
    mu = tuple(total(moments, i)/6 for i in range(n))
    assert sum(mu) == 1
    return Y, U, H, mu


def recover(P, clock_ok, shape_ok):
    """Receives only the directed marked transitions and the expected test outcomes."""
    pi, c = stationary_flow(P)
    n = len(pi)
    Y, U, H, mu = harmonic(c)
    G = inverse(H)
    assert (mu == pi) == clock_ok
    geo, truevol = voronoi(c, Y, G)
    assert (len({c[e]/geo[e] for e in c}) == 1) == shape_ok
    if shape_ok:
        assert truevol == mu
    anisotropic = sum(any(sum(P[e]*u[a]*u[b] for e,u in U.items() if e[0] == i) != 2*H[a][b]
                          for a,b in product(AX, repeat=2)) for i in range(n))
    print("  clock", clock_ok, "facets", shape_ok, "anisotropic sites", anisotropic)
    print("  pi", *pi, "mu", *mu)
    print("  trace", *(6*u/p for u,p in zip(mu,pi)))
    return Y, G, pi, anisotropic


def jump(P):
    return {e:p/total(P, e[0]) for e,p in P.items()}


def fourth(P):
    return sum(p*sum(h)**4 for (i,j,h),p in P.items())


def two_rooms(P, s, gain):
    """Identify site zero and retain separate room marks on translated port loops."""
    n = 1+max(i for i,j,h in P)
    def site(i, b):
        return i+(n-1)*b if i else 0
    rooms = []
    merged = {}
    ratio = gain*s
    for b in (0, 1):
        room = {}
        for (i,j,h), p in P.items():
            mark = (0,0,0)*b + h + (0,0,0)*(1-b)
            key = (site(i,b),site(j,b),mark)
            assert key not in merged
            room[i,j,h] = key
            launch = ratio**b/(1+s**3)
            merged[key] = p*(launch if i == 0 else (gain/s**2)**b)
        rooms.append(room)
    pi, c = stationary_flow(merged)
    _, cj = stationary_flow(jump(merged))
    assert len({cj[e]/c[e] for e in c}) == 1
    # Launch into either copy followed by identical conditional hit probabilities.
    assert all(merged[rooms[1][e]] == ratio*merged[rooms[0][e]] for e in P if not e[0])
    def inspect(flow, room):
        return harmonic({e:flow[key] for e,key in room.items()})
    blocks = [inspect(c,room) for room in rooms]
    assert blocks[0][0] == blocks[1][0] and blocks[0][3] == blocks[1][3]
    lambdas = []
    for b, (_, _, H, mu) in enumerate(blocks):
        values = {pi[site(i,b)]/mu[i] for i in range(1,n)}
        assert len(values) == 1
        lambdas.append(values.pop())
    assert sum(lambdas) == 1 and pi[0] == sum(l*block[3][0] for l,block in zip(lambdas,blocks))
    odds = lambdas[1]/lambdas[0]
    predicted = det(*blocks[1][2])/det(*blocks[0][2])
    jump_H = [inspect(cj,room)[2] for room in rooms]
    assert det(*jump_H[1])/det(*jump_H[0]) == predicted == ratio**3
    assert odds == s**3 and predicted/odds == gain**3
    print("  p odds", odds, "q odds", ratio, "determinant odds", predicted,
          "square law", odds == ratio**2, "common gain", odds == predicted)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions execute.")
    print("One site, body-centred cubic")
    Y = (ZERO,)
    P, vol, G = source(Y, (1,1,1), F(1,8))
    assert all(p == F((6,2,6)[abs(sum(h))-1],64) for (i,j,h),p in P.items())
    assert recover(P, True, True) == (Y, G, vol, 0)
    print("Changed facet ratios, same full second moment")
    bad = {e:F((7,1,7)[abs(sum(e[2]))-1],64) for e in P}
    assert recover(bad, True, False) == (Y, G, vol, 0)
    assert fourth(bad)-fourth(P) == F(9,8)
    print("  holding", 1-total(P,0), 1-total(bad,0), "fourth moment change", fourth(bad)-fourth(P))
    print("Four sites, one shifted")
    Y = (ZERO, (F(0), F(1,2), F(0)), (F(1,2), F(0), F(0)), (F(2,3), F(1,2), F(0)))
    P, vol, G = source(Y, (2,2,1), F(1,16))
    y, g, pi, anis = recover(P, True, True)
    assert (y, g, pi) == (Y, G, vol) and anis > 0
    print("Uniform retiming, same edge flow and jump chain")
    changed = {e:4*p*vol[e[0]] for e,p in P.items()}
    assert jump(P) == jump(changed)
    assert recover(changed, False, True)[:3] == (Y, G, (F(1,4),)*4)
    print("Two rooms, equal gain then unequal gain")
    two_rooms(P, F(2), F(1))
    two_rooms(P, F(4), F(2))
    print("All exact checks passed.")

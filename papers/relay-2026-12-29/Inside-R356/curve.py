"""Exact checks of the second time-derivative fit in Curvature.md."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Assertions required.")


# Complex numbers represented as pairs of rationals.
def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for i, j in edges:
            if i in seen or j in seen:
                seen.update((i, j))
    return len(seen) == n


def data(n, hops):
    def H(i, j):
        if i < j:
            return hops.get((i, j), (0, 0))
        a, b = H(j, i)
        return a, -b
    w = {ij:x*x+y*y for ij, (x, y) in hops.items()}
    loops = {}
    for i,j,k in combinations(range(n), 3):
        t = mul(mul(H(i, j), H(j, k)), H(k, i))[0]
        if t:
            loops[i,j,k] = t
    return w, loops


def lap(w, x):
    out = [0]*len(x)
    for (i,j),wij in w.items():
        t = wij*(x[i]-x[j])
        out[i] += t
        out[j] -= t
    return out


def star(w, i):
    return {edge:t for edge, t in w.items() if i in edge}


def loop_weight(loops, i, j):
    return sum(t for tri,t in loops.items() if i in tri and j in tri)


def inverse(n, w):
    # Invert the leading minor, setting the last potential to zero.
    m = n-1
    A = []
    for i in range(m):
        e = [F(i == j) for j in range(n)]
        A.append(lap(w,e)[:m]+e[:m])
    for i in range(m):
        pivot = A[i][i]
        assert pivot > 0
        A[i] = [x/pivot for x in A[i]]
        for j in range(m):
            if i != j:
                A[j] = [x-A[j][i]*y for x,y in zip(A[j], A[i])]
    return [row[m:] for row in A]


def solve(inv, b):
    assert sum(b) == 0
    return [sum(x*y for x,y in zip(row,b)) for row in inv]+[F(0)]


def right_side(w, loops, h, q):
    out = [F(0)]*len(h)
    for (i,j),weight in w.items():
        x = weight*(h[i]-h[j])*F(q[i]+q[j],2)
        x -= loop_weight(loops,i,j)*(q[i]-q[j])
        out[i] += x
        out[j] -= x
    return out


def direct_cost(hops, h, q, v):
    # Direct expansion of d[H,[H,P_i]] - 2 q_i [H,[H,P_i]]
    # in every entry. No edge reduction in the objective.
    n = len(h)
    H = [[(0,0) for _ in h] for _ in h]
    dH = [[(0,0) for _ in h] for _ in h]
    for i in range(n):
        H[i][i] = h[i], 0
        dH[i][i] = v[i], 0
    for (a,b),(x,y) in hops.items():
        H[a][b], H[b][a] = (x,y), (x,-y)
        s = F(q[a]+q[b],2)
        dH[a][b], dH[b][a] = (s*x,s*y), (s*x,-s*y)
    result = 0
    for a in range(n):
        for b in range(n):
            components = []
            for c in range(n):
                u = mul(dH[a][c],H[c][b])
                v1 = mul(H[a][c],dH[c][b])
                w = mul(H[a][c],H[c][b])
                components.append((u[0]+v1[0], u[1]+v1[1], w))
            for i in range(n):
                real, imag = 0, 0
                for c,(x,y,w) in enumerate(components):
                    t = int(i == a)+int(i == b)-2*int(i == c)
                    real += t*(x-2*q[i]*w[0])
                    imag += t*(y-2*q[i]*w[1])
                result += real*real + imag*imag
    return result


def test_graph(hops, h, check_cost=True):
    n = len(h)
    assert connected(n,hops)
    w, loops = data(n,hops)
    inv = inverse(n,w)
    if check_cost:
        q = [i*i-2 for i in range(n)]
        v = solve(inv,right_side(w,loops,h,q))
        shift = [(-1)**i*(i+2) for i in range(n)]
        alt = [x+y for x,y in zip(v,shift)]
        delta = direct_cost(hops,h,q,alt)-direct_cost(hops,h,q,v)
        assert delta == 4*sum(t*(shift[i]-shift[j])**2 for (i,j),t in w.items())
    e = [[int(i == j) for i in range(n)] for j in range(n)]
    f = [solve(inv,right_side(w,loops,h,q)) for q in e]
    predicted_flat = True
    for (i,j),weight in w.items():
        for k in range(n):
            target = F((e[k][i]+e[k][j])*(h[i]-h[j]),2)
            target -= F(loop_weight(loops,i,j)*(e[k][i]-e[k][j]),weight)
            predicted_flat &= (f[k][i]-f[k][j] == target)

    def diff(i,j):
        # Differentiate L f_j = b_j along X_i before solving again.
        dw = star(w,i)
        dt = {tri:t for tri,t in loops.items() if i in tri}
        # dw has zero entries off the star. A triangle incident at i
        # also changes the signed weight of the opposite edge.
        dw = {edge:dw.get(edge,0) for edge in w}
        b = right_side(dw,dt,h,e[j])
        c = right_side(w,{},f[i],e[j])
        d = lap(dw,f[j])
        return solve(inv,[x+y-z for x,y,z in zip(b,c,d)])
    brackets = {}
    for i,j in combinations(range(n),2):
        b = [x-y for x,y in zip(diff(i,j),diff(j,i))]
        u = lap(star(w,j),f[i])
        v = lap(star(w,i),f[j])
        M = loop_weight(loops,i,j)
        rhs = [F(3,2)*(a-c+2*M*(x-y)) for a,c,x,y in zip(u,v,e[i],e[j])]
        assert lap(w,b) == rhs
        brackets[i,j] = b
    flat = all(not any(b) for b in brackets.values())
    assert flat == predicted_flat
    return flat, brackets


def square_step(y, rho, site, root):
    """One exact finite change by factor root squared on a four-cycle."""
    inside = {(site-1)%4,site}
    outside = set(range(4))-inside
    S = sum(y[j] for j in inside)
    a = sum(rho[j] for j in inside)
    b = sum(rho[j] for j in outside)
    assert a == b and root == 7  # sqrt((a + 49 b)/(a+b)) = 5
    new = list(y)
    R = list(rho)
    for j in inside:
        new[j] = root*y[j]+rho[j]/a*(5-root)*S
        R[j] /= root**2
    for j in outside:
        new[j] -= rho[j]/b*4*S
    assert sum(new) == 0
    return new, R


def examples():
    ring = {(0,1):(1,0),(1,2):(1,0),(2,3):(1,0),(0,3):(1,0)}
    flat, b = test_graph(ring,[1,0,0,0])
    gap = b[0,1][0]-b[0,1][1]
    assert not flat and gap == F(3,32)
    assert test_graph(ring,[1,0,1,0])[0]
    ans = []
    for order in ((0,1),(1,0)):
        y, rho = list(map(F,[1,0,0,-1])), [F(1)]*4
        for i in order:
            y, rho = square_step(y,rho,i,7)
        ans.append((y, rho))
    assert ans[0][1] == ans[1][1]
    assert ans[0][0][0] == F(1218,25) and ans[1][0][0] == F(1047,25)
    print(f"Square gap bracket {gap}. Final gaps {ans[0][0][0]}, {ans[1][0][0]}.")
    tri = {(0,1):(1,0),(1,2):(1,0),(0,2):(1,0)}
    assert test_graph(tri,[0,0,0])[0]
    tri[0,2] = (0,1)
    assert test_graph(tri,[0,0,0])[0] and not data(3,tri)[1]
    # A real signed complete graph where all edge triangle sums cancel.
    six = {(i,j):(1 if i == 0 or j-i in (1,4) else -1,0)
           for i,j in combinations(range(6),2)}
    w, loops = data(6,six)
    assert len(loops) == 20 and all(loop_weight(loops,i,j)==0 for i,j in w)
    assert test_graph(six,[0]*6)[0]
    print("Flat at launch: alternating square, two triangles, signed six-site example.")


if __name__ == "__main__":
    examples()
    rng = Random(356)
    tested = costs = pairs = 0
    for n in range(2,6):
        edges = list(combinations(range(n),2))
        for mask in range(1 << len(edges)):
            use = [edge for j,edge in enumerate(edges) if (mask >> j) & 1]
            if not connected(n,use):
                continue
            hops = {edge:rng.choice([(1,0),(0,1),(1,-1),(-2,1),(1,2)]) for edge in use}
            h = [rng.randrange(-3,4) for _ in range(n)]
            check_cost = n < 5 or mask % 11 == 0
            flat, brackets = test_graph(hops,h,check_cost)
            assert flat or len(use) >= n
            tested += 1
            costs += int(check_cost)
            pairs += len(brackets)
    print(f"All {tested} connected labelled graph supports on 2 to 5 sites checked.")
    print(f"One seeded instance each. {pairs} bracket checks and {costs} direct objective checks.")

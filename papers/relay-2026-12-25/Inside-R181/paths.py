"""R181 Paths. Deterministic Decimal experiments, no third-party packages."""

from decimal import Decimal as D, getcontext

getcontext().prec = 144
ZERO, ONE, TWO = D(0), D(1), D(2)


def zeros(n):
    return [[ZERO] * n for _ in range(n)]


def inv(a):
    n = len(a)
    t = [row[:] + [D(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        k = max(range(j, n), key=lambda i: abs(t[i][j]))
        t[j], t[k] = t[k], t[j]
        assert t[j][j] != 0
        t[j] = [x/t[j][j] for x in t[j]]
        for i in range(n):
            if i != j:
                t[i] = [x - t[i][j]*y for x, y in zip(t[i], t[j])]
    return [row[n:] for row in t]


def vec(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def norm(a):
    return max(sum(abs(x) for x in row) for row in a)


def diff(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def take(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


def hyperbolic(x):
    # Exponentials below exp(-900) are discarded only in the large-s fit.
    z = (-x).exp() if x < 900 else ZERO
    return (1+z*z)/(1-z*z), 2*z/(1-z*z)


def acosh(x):
    return (x+(x*x-1).sqrt()).ln()


def matrix(masses, edges, tau, ports=()):
    # m=1 on the graph, eta=1 and rho=2 at mechanical contacts.
    n = len(masses)
    a = zeros(n + len(ports))
    for i, mass in enumerate(masses):
        a[i][i] = D(mass)*tau*tau
    for u, v, length, weight in edges:
        cot, csc = hyperbolic(tau*D(length))
        y = tau*D(weight)
        a[u][u] += y*cot
        a[v][v] += y*cot
        a[u][v] -= y*csc
        a[v][u] -= y*csc
    for i, u in enumerate(ports, n):
        a[i][i] = tau*tau + 2
        a[u][u] += 2
        a[u][i] = a[i][u] = -TWO
    return a


def readings(masses, edges, ports, tau):
    a = matrix(masses, edges, tau, ports)
    return take(inv(a), list(range(len(masses), len(a))))


def deembed(g, tau, lam=D(3)):
    gi = inv(g)
    j = [[(tau*tau-1+lam if u == v else ZERO) - x
          for v, x in enumerate(row)] for u, row in enumerate(gi)]
    y = inv(j)
    h = [[4*x-(2 if u == v else 0) for v, x in enumerate(row)]
         for u, row in enumerate(y)]
    return h, gi, y


MASS = [".25", "0", ".6", "0"]
EDGES = [(0, 1, ".5", 1), (1, 3, ".75", 1), (0, 2, ".75", 1),
         (2, 3, ".5", 1), (0, 3, "2.25", ".8")]


def distance_test():
    print("Two clocks, shortest time 1.25, longer direct link 2.25")
    print("  tau     lower     upper    scaled leading factor     G03")
    prev = ONE
    for tau in map(D, [4, 8, 16, 32, 64, 128, 256]):
        g = readings(MASS, EDGES, [0, 3], tau)[0][1]
        w = g / (2/(tau*tau+2))**2
        a = D(".5")
        alpha = D(4).ln()/a
        r = 1 / (2*(1-(-2*tau*a).exp()))
        cap = D(".6")*tau*tau + D("2.8")*tau*hyperbolic(tau*a)[0] + 2
        c = min(ONE, 2*tau*D(".8")/cap)
        lower = -(w*cap).ln()/(tau-c.ln()/a)
        upper = -(w*2*tau*(1-r)).ln()/(tau-alpha)
        scaled = w*tau**2*(D("1.25")*tau).exp()
        assert lower < D("1.25") < upper and g > 0 and g < prev
        prev = g
        print(f"  {tau:3}  {lower:9.6f} {upper:9.6f}    {scaled:10.6f}        {g:.3e}")
    assert abs(scaled - D(20)/7) < D(".13")


def fit_contact():
    # Observed vertex 0 has a nonzero mass. Infer its parameters using two ports.
    def sample(s):
        return readings(MASS, EDGES, [0, 3], (s*s+1).sqrt())

    s = D("1e40")
    lam = inv(sample(s))[0][0] - s*s
    assert abs(lam-3) < D("1e-39")
    vals, mat = [], []
    for s in map(D, [10000, 20000, 30000, 40000]):
        vals.append(deembed(sample(s), (s*s+1).sqrt(), lam)[2][0][0])
        mat.append([s*s, s, ONE, 1/s])
    a, b, c, d = vec(inv(mat), vals)
    m2 = 2*d/b
    rho = 1/(c-a*m2)
    eta2 = lam-rho
    mass = a*rho*rho
    zsum = b*rho*rho
    for x, y in zip([m2, rho, eta2, mass, zsum], [1, 2, 1, ".25", "2.8"]):
        assert abs(x-D(y)) < D("1e-6")
    print("Synthetic high precision contact fit (asymptotic illustration)")
    print(f"  m^2={m2:.7f} rho={rho:.7f} eta^2={eta2:.7f} J0={mass:.7f} z0={zsum:.7f}")


def two_frequencies():
    print("All four vertices observed, calibrated ports, two shifted frequencies")
    ports = list(range(4))
    measured = []
    eps = D("1e-10")
    for tau in [TWO, D(4)]:
        g = readings(MASS, EDGES, ports, tau)
        for i in ports:
            g[i][i] += eps*(-1)**i
        h, gi, y = deembed(g, tau)
        a, b = norm(gi), norm(y)
        assert a*eps < 1
        dj = a*a*eps/(1-a*eps)
        assert b*dj < 1
        dh = 4*b*b*dj/(1-b*dj)
        assert norm(diff(h, matrix(MASS, EDGES, tau))) < dh
        measured.append((h, dh))
        assert abs(h[1][2]) < dh
        # Absence test needs an extra lower bound on any present link.
        assert 2*dh < tau*D(".8")*hyperbolic(tau*D("2.25"))[1]
        print(f"  tau={tau}  norm error bound on vertex matrix {dh:.4e}")
    for u, v, length, _ in EDGES:
        (x, e), (y, f) = [(-h[u][v]/t, err/t)
                          for (h, err), t in zip(measured, (TWO, D(4)))]
        lo = acosh((x-e)/(2*(y+f)))/2
        hi = acosh((x+e)/(2*(y-f)))/2
        assert lo < D(length) < hi
        print(f"  {u}-{v} recovered interval [{lo:.9f}, {hi:.9f}]")


def leaf_test():
    masses = [1, 2, 1, 0, 0, 0, 0]
    core = [(0, 1, ".7", 1), (0, 2, ".8", 1), (1, 2, "1.45", 1)]
    ports, targets = [3, 4, 5, 6], [0, 1, 2, 0]
    edges = core + [(i, j, length, 1) for i, j, length in
                    zip(ports, targets, [".5", ".75", ".625", ".875"])]

    def observed(tau):
        return deembed(readings(masses, edges, ports, tau), tau)[0]

    r = D(64)
    first, second = observed(r), observed(2*r)
    lens = []
    print("Hidden triangle with four observed leaves")
    for i in range(4):
        a = abs(first[i][i]/r-1)
        b = abs(second[i][i]/(2*r)-1)
        length = (a/b).ln()/(2*r)
        assert abs(length-D(edges[i+3][2])) < D(".002")
        lens.append(round(8*length)/D(8))  # known grid only in this finite replay
    print("  Echo lengths rounded to a stipulated 1/8 grid:", *lens)
    tau = D(3)
    h = observed(tau)
    d, t = zip(*[(tau*x, tau*y) for x, y in map(hyperbolic, (tau*l for l in lens))])
    w = [[((d[i] if i == j else 0)-h[i][j])/(t[i]*t[j])
          for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            same = max(abs(x-y) for x, y in zip(w[i], w[j])) < D("1e-80")
            assert same == (targets[i] == targets[j])
    a = inv(take(w, [0, 1, 2]))
    for i, u in enumerate(targets):
        a[u][u] -= d[i]
    err = norm(diff(a, matrix(masses[:3], core, tau)))
    assert err < D("1e-80")
    print("  Equal-row groups [0,3] [1] [2], core matrix error < 1e-80")


def twins():
    # Two observed leaves. Merge three identical hidden terminal vertices.
    tree = [(0, 2, 1, 1), (1, 2, 1, 1)]
    for j in range(3):
        tree.extend([(2, 3+j, 1, 1), (3+j, 6+j, 1, 1), (3+j, 9+j, 1, 1)])
    cyclic = [(u, min(v, 9), l, z) for u, v, l, z in tree]
    assert len(tree)-12+1 == 0 and len(cyclic)-10+1 == 2
    for tau in map(D, ["1.1", 2, 4, 12, 30]):
        a = readings([0]*12, tree, [0, 1], tau)
        b = readings([0]*10, cyclic, [0, 1], tau)
        assert norm(diff(a, b)) < D("1e-90")
    print("Tree and graph with two cycles: agreement < 1e-90 at five test points")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    distance_test()
    fit_contact()
    two_frequencies()
    leaf_test()
    twins()
    print("PASS. Exact continuum conclusions use the proofs in Paths.md.")

"""Exact arithmetic checks for Limits.md. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement

if not __debug__:
    raise RuntimeError("Enable assertions")


# Matrices r I + i (x X + y Y + z Z) for Pauli X,Y,Z.
def mul(a, b):
    r, x, y, z = a
    s, u, v, w = b
    return (r*s-x*u-y*v-z*w, r*u+s*x-y*w+z*v,
            r*v+s*y-z*u+x*w, r*w+s*z-x*v+y*u)


def adj(a):
    r, x, y, z = a
    return r, -x, -y, -z


def add(a, b):
    return tuple(u+v for u, v in zip(a, b))


def sub(a, b):
    return tuple(u-v for u, v in zip(a, b))


def scale(c, a):
    return tuple(c*u for u in a)


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


I, iX, iY, iZ = [tuple(Q(i == j) for j in range(4)) for i in range(4)]


def movement(u, y):
    """For one block, return S and dS by differentiating all ten triples."""
    du = [mul(w, v) for w, v in zip(y, u)]

    def triple(i, j, k):
        a = mul(u[i], adj(u[j]))
        da = add(mul(du[i], adj(u[j])), mul(u[i], adj(du[j])))
        return mul(a, u[k]), add(mul(da, u[k]), mul(a, du[k]))

    s = ds = Q(0)
    for i, j, k in combinations(range(5), 3):
        a, da = triple(i, j, k)
        b, db = triple(k, j, i)
        r = sub(a, b)
        s += dot(r, r)
        ds += 2*dot(r, sub(da, db))
    return s, ds


def read(u, probe, t):
    """Real Pauli components. Scalar probe parts drop by phase invariance."""
    def avg(v, doors):
        data = [mul(mul(a, v), adj(a)) for a in doors]
        return tuple(sum(column)/5 for column in zip(*data))

    w = scale(Q(1, 2), probe)
    result = scale(0, w)
    for _ in range(t):
        result = add(result, scale(Q(2, 25), w))
        w = avg(avg(w, [adj(a) for a in u]), u)
    zero = scale(0, w)
    return movement(u, [result, zero, scale(-1, result), zero, zero])


def block_case(n):
    # theta = 2 arctan(1/n). Every matrix entry is rational in Pauli coordinates.
    cs, sn = Q(n*n-1, n*n+1), Q(2*n, n*n+1)
    a = (cs, sn, Q(0), Q(0))
    u = [a, iZ, I, I, I]
    for t in (1, 3, 7):
        c = (1-Q(9, 25)**t)/4
        for p in (iX, iY, iZ):
            s, d = read(u, p, t)
            assert s == 12*sn*sn
            assert d == (8*c*cs*sn if p == iX else 0)
        for q in (2, 8, 100):
            beta = (q+1)/(8*c*cs*sn)**2
            assert beta*(8*c*cs*sn)**2/(q+1) == 1
            # theta and the door distance are both O(1/n).
            assert Q(n*n, 20) < beta/(q+1) < n*n
    # The tested word uses balanced branches at the same site.
    loop = mul(mul(a, iZ), mul(adj(a), adj(iZ)))
    assert loop == mul(a, a)
    word = I
    for _ in range(3*n//4):
        word = mul(word, loop)
    pminus = (1-word[0])/2
    assert pminus > Q(49, 50)
    return (pminus.numerator*1000000)//pminus.denominator


# Exact complex arithmetic with the same real pair operations used above.
def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0], -a[1]


def csum(values):
    result = (Q(0), Q(0))
    for v in values:
        result = add(result, v)
    return result


def gram_times(rows, v):
    m = [csum(cmul(z, w) for z, w in zip(row, v)) for row in rows]
    return [csum(cmul(conj(z), w) for z, w in zip(col, m))
            for col in zip(*rows)]


def sector(z):
    # The common factor i of the triple derivative drops out of H.
    rows = []
    for i, j, k in combinations(range(5), 3):
        a = [(Q(0), Q(0))]*5
        a[i] = cmul(conj(z[j]), sub(z[j], z[k]))
        a[j] = cmul(conj(z[j]), sub(z[k], z[i]))
        a[k] = cmul(conj(z[j]), sub(z[i], z[j]))
        rows.append(a)
    p = csum(z)
    lam = dot(p, p)/25
    K = 25*(1-lam)
    assert K == sum(dot(sub(z[i], z[j]), sub(z[i], z[j]))
                    for i, j in combinations(range(5), 2))
    assert 0 <= lam <= 1
    for row in rows:
        v = list(map(conj, row))
        assert csum(v) == (0, 0)
        hv = gram_times(rows, v)
        assert hv == [scale(K, w) for w in v]
        # Signal left after a first-order change of all five doors.
        for t, phi in [(1, Q(1)), (4, Q(2, 3)), (17, Q(-2))]:
            ct = Q(4, 25)*sum(lam**j for j in range(t))
            lhs = [sub(w, scale(phi*ct/4, h)) for w, h in zip(v, hv)]
            rhs = [scale(1-phi+phi*lam**t, w) for w in v]
            assert lhs == rhs
    return K


def unit(h):
    return Q(1-h*h, 1+h*h), Q(2*h, 1+h*h)


def cell_bounds():
    # Exponents in q for kappa_j / kappa and rho_j / sqrt(kappa).
    z = Q(7, 16)
    e = Q(0)
    rhos = []
    for _ in range(3):
        r = Q(1, 2) - z + e
        rhos.append(r)
        e = max(e, 2*r)
    assert rhos == [Q(1, 16), Q(3, 16), Q(7, 16)]
    assert max(rhos) == z
    assert 24 - z - Q(1, 2) == Q(369, 16)
    # Angular circle of circumference 128. Each grid uses cells of width 32.
    # Gaps have integer endpoints, so 32 midpoint shifts integrate exactly.
    q = 4
    h = 32
    count = 0
    for x in combinations_with_replacement((0, 1, 2, 12, 31, 32, 63, 127), q):
        allowed = []
        for shift in range(1, 2*h, 2):
            labels = [((2*v - shift) // (2*h)) % 4 for v in x]
            if all(x[j]-x[i] >= Q(h, 4*q) or labels[i] == labels[j]
                   for i, j in ((0, 1), (1, 2), (2, 3))) and (
                    x[0]+128-x[-1] >= Q(h, 4*q) or labels[0] == labels[-1]):
                allowed.append(labels)
        assert 4*len(allowed) >= 3*h
        for i, j in combinations(range(q), 2):
            d = min(x[j]-x[i], 128+x[i]-x[j])
            probability = Q(sum(row[i]!=row[j] for row in allowed), len(allowed))
            assert probability <= Q(16*q*d*d, 3*h*h)
            count += 1
    return count


if __name__ == "__main__":
    print(cell_bounds(), "conditional cell bounds and three exact exponents passed.")
    for n in (16, 32, 64, 128, 256):
        p = block_case(n)
        print("n =", n, " balanced commutator minus probability >=", str(p)+"/1000000")
    print("45 filtered directional derivatives and 45 variance calibrations passed.")
    phases = [unit(i) for i in (0, 1, -1, 2)]
    cases = [sector(z+(unit(0),)) for z in combinations_with_replacement(phases, 4)]
    assert len(cases) == 35 and min(cases) == 0
    print("35 exact complex sectors, including coincidence, passed all 350 row identities.")
    print("1050 filtered first-order changes passed. No large equilibrium sample is used.")

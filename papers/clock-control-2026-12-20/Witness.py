"""Stationary response witness and a separable control. Run python -B Witness.py.

Only standard Python. Fractions, rational brackets and integer square roots.
Synthetic model values only. No readings from an experiment are used.
"""
from fractions import Fraction as Q
from math import isqrt

# Exact pairs a+b sqrt(3). Use the period-12 cosine table to check the
# spatial contrast identity without numerical trigonometric approximations.
def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return x[0]*y[0]+3*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(x, q):
    return x[0]*q, x[1]*q


def total(terms):
    s = (0, 0)
    for t in terms:
        s = add(s, t)
    return s


def spatial():
    half = Q(1, 2)
    base = [(1, 0), (0, half), (half, 0), (0, 0), (-half, 0), (0, -half), (-1, 0)]
    cs = base + base[-2:0:-1]
    m = [add((2, 0), scale(x, -2)) for x in base]
    odd = (1, 3, 5)
    vectors = {}
    for j in odd:
        v = [add(cs[j*x % 12], scale(cs[j*(x-1) % 12], -1)) for x in range(12)]
        assert total(v) == (0, 0)
        for x in range(12):
            # Axial Laplacian eigenvector at the actual probe position.
            assert add(add(v[(x+1) % 12], v[x-1]), scale(v[x], -2)) == scale(mul(m[j], v[x]), -1)
        vectors[j] = v
    for j in odd:
        for k in odd:
            dot = total(mul(x, y) for x, y in zip(vectors[j], vectors[k]))
            assert dot == (scale(m[j], 6) if j == k else (0, 0))
    assert total(m[j] for j in odd) == (6, 0)
    for x in range(12):
        target = {0: 3, 1: -3, 6: -3, 7: 3}.get(x, 0)
        assert total(vectors[j][x] for j in odd) == (target, 0)
    assert set(i % 12 for i in range(-1, 3)).isdisjoint(range(5, 9))
    print("Three real unit modes are orthogonal. The contrast and disjoint ring supports check exactly.")
    return m


class Band:
    """Closed rational intervals. Only square roots require outward rounding."""
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def __add__(self, x):
        x = band(x)
        return Band(self.lo+x.lo, self.hi+x.hi)

    __radd__ = __add__

    def __neg__(self):
        return Band(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return x + (-self)

    def __mul__(self, x):
        x = band(x)
        t = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return Band(min(t), max(t))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = band(x)
        assert x.lo > 0
        return self * Band(1/x.hi, 1/x.lo)

    def root(self):
        s = 10**35

        def lower(a):
            y = Q(isqrt((a.numerator*s*s)//a.denominator), s)
            assert y*y <= a < (y+Q(1, s))**2
            return y

        return Band(lower(self.lo), lower(self.hi)+Q(1, s))

    def norm_upper(self):
        return max(abs(self.lo), abs(self.hi))

    def encloses(self, x):
        return self.lo <= x <= self.hi

    def bracket(self, digits=12):
        s = 10**digits

        def show(n):
            u, v = divmod(abs(n), s)
            return ("-" if n < 0 else "")+str(u)+"."+str(v).zfill(digits)

        return "["+show((s*self.lo)//1)+", "+show(-((-s*self.hi)//1))+"]"


def band(x):
    return x if isinstance(x, Band) else Band(x)



def encoded_ring(m, v):
    # Finite axial example with 16 labels at each of twelve cells.
    # Build each local diagonal potential and project the measured probe,
    # rather than seeding the target covariance directly.
    signs = [[1-2*((j & t).bit_count() % 2) for t in range(16)] for j in range(16)]
    for i in range(16):
        for j in range(16):
            assert sum(a*b for a, b in zip(signs[i], signs[j])) == 16*int(i == j)
    half = Q(1, 2)
    s3 = Band(3).root()
    cs = [Band(1), s3/2, Band(half), Band(0), Band(-half), -s3/2, Band(-1)]
    cs = cs + cs[-2:0:-1]
    cos_theta = [1-x/8 for x in m]
    modes = [(j, phase) for j in range(1, 7) for phase in ([0, 3] if j < 6 else [0])]
    q = []
    for x in range(12):
        row = []
        for t in range(16):
            potentials = []
            for l, (j, phase) in enumerate(modes, 1):
                size = 12 if j == 6 else 6
                basis = cs[(j*x-phase) % 12]
                potentials.append(-basis*(v[j]/size).root()*signs[l][t]/m[j])
            row.append(sum(potentials))
        q.append(row)
    b = [[q[(x+1) % 12][t]-2*q[x][t]+q[x-1][t] for t in range(16)] for x in range(12)]
    assert all(sum(row).encloses(0) for row in b)
    assert all(sum(row[t] for row in b).encloses(0) for t in range(16))
    contrast = sum((b[0][t]-b[1][t])*(b[6][t]-b[7][t]) for t in range(16))/16
    assert Q("-0.00097282316495") < contrast.lo <= contrast.hi < Q("-0.00097282316493")
    kicks = [[sum(signs[l][t]*row[t] for t in range(16))/16 for l in range(16)] for row in b]
    assert all(row[l].norm_upper() < Q(1, 10**28) for row in kicks for l in [0, 12, 13, 14, 15])
    # Recover each impulse from the code phases. Compare the first 12
    # ticks against the direct ring update with numerator 2 Delta^2.
    trig = {}
    for j in range(1, 7):
        c = cos_theta[j]
        u = [Band(0), (1-c*c).root()]
        for n in range(2, 13):
            u.append(2*c*u[-1]-u[-2])
        trig[j] = u
    prev = [Q(0)]*12
    cur = [Q({0: 6, 1: -4, 2: 1, 10: 1, 11: -4}.get(i, 0), 2) for i in range(12)]
    for n in range(1, 13):
        for x in range(12):
            slope = 2*sum(kicks[x][l]*kicks[0][l]*trig[j][n] for l, (j, _) in enumerate(modes, 1))
            assert slope.encloses(cur[x]) and (slope-cur[x]).norm_upper() < Q(1, 10**24)
        prev, cur = cur, [(cur[i-1]+6*cur[i]+cur[(i+1) % 12])/4-prev[i] for i in range(12)]
    print("16-label ring: disjoint differences, covariance and 144 impulse entries checked.")


def score():
    a = Band(3).root()
    pairs = spatial()
    m = [u+v*a for u, v in pairs]
    V = [(4*x*x*x/(16-x)).root() for x in m]
    encoded_ring(m, V)
    # Fourier sum for differences of adjacent planes separated by six.
    C = sum((-1)**j * (1 if j in (0, 6) else 2)*x*v
            for j, (x, v) in enumerate(zip(m, V))) / 12
    assert Q("-0.00097282316495") < C.lo <= C.hi < Q("-0.00097282316493")
    print("Opposite difference covariance C", C.bracket(14))
    slack = Band(0)
    error_factor = Q(1)
    for j, r in [(1, 6), (3, 2), (5, 2)]:
        x, v = m[j], V[j]
        # Compute cos(r theta) and impulse slopes separately by recursion.
        ct = 1-x/8
        u, c = Band(1), ct
        for _ in range(1, r):
            u, c = c, 2*ct*c-u
        assert c.norm_upper() < Q(1, 2)
        s = (1-c*c).root()
        p = (1-2*c*c)/(s*s*s)
        q = c/(2*s*s*s)
        ch = [Band(0), x*x/2]
        while len(ch) <= 2*r:
            ch.append(2*ct*ch[-1]-ch[-2])
        assert (ch[r]-2*v*s).encloses(0)
        assert (ch[2*r]-4*v*s*c).encloses(0)
        residual = 2*v-p*ch[r]-q*ch[2*r]
        assert residual.encloses(0) and residual.norm_upper() < Q(1, 10**27)
        slack += residual
        error_factor += 2+p.norm_upper()+q.norm_upper()
        print("Mode", j, "ticks", r, 2*r, "a", p.bracket(), "b", q.bracket())
        print("  V", v.bracket(), "responses", ch[r].bracket(), ch[2*r].bracket())
    gap = -C-slack
    assert gap.lo > Q("0.00097282316493")
    assert error_factor < Q("10.212")
    print("Witness gap", gap.bracket(14))
    print("Common per-scalar absolute error multiplier strictly below 10.212.")
    # Ideal central values vs a prospective uniform bound. Distinguish this
    # from a guarantee over every possible noisy centre within the same band.
    assert gap.lo > Q("10.212")*Q("0.00009")
    assert gap.lo > 2*Q("10.212")*Q("0.00004")
    print("Central-value tolerance 0.00009. Worst-case recertification tolerance 0.00004.")
    # Anti-correlated, classically shared bit on planes zero and six.
    # Each has sign +/-1, all others vanish. Both local probes commute
    # with the identity tick, all slopes vanish. C=-1 and V_j=m_j/6.
    assert total(scale(pair, Q(1, 6)) for pair in pairs[1::2]) == (1, 0)
    print("Classical bit example: C=-1, summed deficits 2, gap -1.")


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def diagonal(x, y):
    return [[x, 0], [0, y]]


def reversed_trace():
    # Ordered symmetric-tensor norm, in an orthonormal basis with
    # the three diagonal components first. The pure-trace projector
    # is 1/3 on the upper 3 x 3 block.
    pt = [[Q(int(i < 3 and j < 3), 3) for j in range(6)] for i in range(6)]
    assert matmul(pt, pt) == pt
    eye = [[int(i == j) for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(6):
            # The coupling on the reversed channel is 1/sqrt(2) per end.
            signed = eye[i][j]-pt[i][j]-pt[i][j]/2
            assert signed == eye[i][j]-Q(int(i < 3 and j < 3), 2)
    tau, thermal = Q(1, 2), Q(2)
    count = 0
    for i in range(1, 49):
        ell = Q(i, 4)
        c = 1-ell/8
        nu2 = ell*(1-ell/16)
        assert 0 < nu2 <= 4
        assert c*c+tau*tau*nu2 == 1
        h = [[1, 0], [-tau*ell/2, 1]]
        drift = [[1, tau], [0, 1]]
        u = matmul(h, matmul(drift, h))
        assert u == [[c, tau], [-tau*nu2, c]]
        inv = [[c, -tau], [tau*nu2, c]]
        assert matmul(inv, u) == diagonal(1, 1)
        v = diagonal(thermal/nu2, thermal)
        assert all(v[j][j] >= Q(1, 2) for j in (0, 1))
        for tick, sign in [(u, 1), (inv, -1)]:
            assert matmul(tick, matmul(v, transpose(tick))) == v
            state = diagonal(1, 1)
            prev, poly = Q(0), Q(1)
            for _ in range(12):
                state = matmul(tick, state)
                assert tau*state[0][1] == sign*tau*tau*poly
                count += 1
                prev, poly = poly, 2*c*poly-prev
    print("Trace reversal, both stationary covariances and", count, "signed mode slopes checked.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    score()
    reversed_trace()

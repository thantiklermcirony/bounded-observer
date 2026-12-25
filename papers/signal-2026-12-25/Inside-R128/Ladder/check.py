"""Exact arithmetic for the nine-setting harmonic test. Run with Python 3."""
from fractions import Fraction as F
from itertools import combinations, product
from math import acos

N, SCALE, ETA = 9, 1_000_000, 100
ZERO, ONE, K = (0,), (1,), (1, 2)


def add(*polys):
    a = [0] * max(map(len, polys))
    for p in polys:
        for i, c in enumerate(p):
            a[i] += c
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return tuple(a)


def scale(a, p):
    return tuple(a * c for c in p)


def sub(p, q):
    return add(p, scale(-1, q))


def mul(p, q):
    return add(*((0,) * i + scale(a, q) for i, a in enumerate(p)))


# First three rows span the solutions of the order-three recurrence.
rows = [(ZERO, ZERO), (ONE, ZERO), (ZERO, ONE)]
while len(rows) < N:
    rows.append(tuple(add(a, mul(K, sub(c, b))) for a, b, c in zip(*rows[-3:])))


def det(i, j, k):
    u, v = rows[i]
    s, t = rows[j]
    m, n = rows[k]
    return sub(mul(sub(s, u), sub(n, v)), mul(sub(t, v), sub(m, u)))


def weights(I):
    return tuple(scale((-1) ** j, det(*(I[:j] + I[j+1:]))) for j in range(4))


sets = sorted(combinations(range(N), 4), key=lambda I: I[-1] - I[0])
assert len(sets) == 126
blocks = [(I, weights(I)) for I in sets]


def dot(w, p):
    return add(*(mul(a, b) for a, b in zip(w, p)))


for I, w in blocks:
    for column in zip(*((ONE,) + rows[j] for j in I)):
        assert dot(w, column) == ZERO

# Consecutive blocks use the same four coefficients up to sign.
for i in range(N - 3):
    assert blocks[i] == (tuple(range(i, i+4)), (ONE, (-1, -2), K, (-1,)))


def polynomials(p, full=True):
    return [(w, dot(w, [(p[j],) for j in I])) for I, w in blocks[:None if full else N-3]
            if I[-1] < len(p)]


def at(a, x):
    z = 0
    for c in reversed(a):
        z = x*z + c
    return z


def accepts(p, x, e=ETA, full=True):
    assert -1 <= x <= 1
    if abs(x) == 1:
        step = 1 if x == 1 else 2
        return all(max(p[i::step])-min(p[i::step]) <= 2*e for i in range(step))
    for w, z in polynomials(p, full):
        if abs(at(z, x)) > e * sum(abs(at(a, x)) for a in w):
            return False
    return True


# Integer interval Horner evaluation. All results in a block have the same
# denominator d**degree. The true x satisfies |x-m/d| <= 1/d.
def box(a, m, d, degree):
    v, r, power = 0, 0, 1
    for i in range(degree, -1, -1):
        r = (abs(m)+1)*r + abs(v)
        v = m*v + (power*a[i] if i < len(a) else 0)
        power *= d
    return abs(v), r


def classify(eqs, m, d, e):
    sure = True
    for w, z in eqs:
        degree = max(map(len, w))-1
        v, r = box(z, m, d, degree)
        high, low = 0, 0
        for a in w:
            h, t = box(a, m, d, degree)
            high += h+t
            low += max(0, h-t)
        if v-r > e*high:
            return -1
        if v+r > e*low:
            sure = False
    return int(sure)


def merge(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and out[-1][1] >= lo:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def enclosure(p, e=ETA, full=True, depth=32):
    # Endpoint checks should always be made separately. In the nonconstant
    # examples below, polynomial exclusion also rejects both endpoints.
    eqs = polynomials(p, full)
    outer, inner = [], []

    def descend(m, d):
        c = classify(eqs, m, d, e)
        if c < 0:
            return
        if c == 0 and d < 2**depth:
            for j in (-1, 1):
                descend(2*m+j, 2*d)
            return
        pair = (F(m-1, d), F(m+1, d))
        if c:
            inner.append(pair)
        outer.append(pair)

    descend(0, 1)
    return merge(outer), merge(inner)


def trace(x, a=F(1, 2), b=F(-1, 4), c_over_sin=F(1, 12)):
    # Analytic T_n(x) and sin(n t)/sin(t) recurrences, x=cos(t).
    u, v = (1, x), (0, 1)
    while len(u) < N:
        u += (2*x*u[-1]-u[-2],)
        v += (2*x*v[-1]-v[-2],)
    return [a + b*j + c_over_sin*(1-x*x)*k for j, k in zip(u, v)]


def display(name, ans):
    outer, inner = ans
    if not outer:
        print(name, 'excluded')
        return
    (lo, hi), = outer
    (s, t), = inner
    assert -1 < lo <= s < t <= hi < 1
    assert max(s-lo, hi-t) <= F(1, 2**25)
    # Outward rounding for the enclosure and inward for the witnesses.
    D = 10**8
    f = lambda j: f'{j // D}.{j % D:08d}'
    floor = lambda a: f(int(a*D // 1))
    ceil = lambda a: f(int(-(-a*D // 1)))
    assert 0 < lo
    print(f'{name} outer [{floor(lo)}, {ceil(hi)}] inner [{ceil(s)}, {floor(t)}]')



def primal(p, x, e=ETA):
    # Independent fixed-x intersection test. A nonempty bounded polytope
    # has a vertex at three independent active box faces in coefficient space.
    uv = [(at(u,x), at(v,x)) for u,v in rows]
    for i,j,k in combinations(range(len(p)), 3):
        u,v = uv[i]
        r,s = uv[j][0]-u, uv[j][1]-v
        t,w = uv[k][0]-u, uv[k][1]-v
        z = r*w-s*t
        if not z:
            continue
        for di,dj,dk in product((-e,e), repeat=3):
            h = p[i]+di
            a,b = p[j]+dj-h, p[k]+dk-h
            B,C = (a*w-s*b)/z, (r*b-a*t)/z
            A = h-u*B-v*C
            if all(abs(A+B*m+C*n-y) <= e for (m,n),y in zip(uv,p)):
                return True
    return False


def holdout(prefix):
    # A necessary bound for a ninth entry decided using only the first eight.
    assert len(prefix) == 8
    (a,b), = enclosure(prefix)[0]
    mid = prefix[7]-prefix[6]
    edges = [prefix[5]+d+(1+2*x)*(mid+t)
             for x,d,t in product([a,b], [-2*ETA,2*ETA], [-2*ETA,2*ETA])]
    return min(edges),max(edges)


def visibility(p):
    # Use the rougher outer range 0.374 through 0.376 for the clean example.
    (a,b), = enclosure(p)[0]
    l,h = F(374,1000), F(376,1000)
    assert l < a < b < h
    low = [(j-ETA)/F(SCALE) for j in p[:3]]
    high = [(j+ETA)/F(SCALE) for j in p[:3]]
    Amin = (low[2]+low[0]-2*h*high[1])/(2-2*l)
    Amax = (high[2]+high[0]-2*l*low[1])/(2-2*h)
    assert F(49,100) < Amin <= Amax < F(51,100)
    Bmin,Bmax = low[0]-Amax,high[0]-Amin
    assert Bmin < Bmax < 0
    cs = (low[1]-Amax-Bmax*l, high[1]-Amin-Bmin*h)
    assert 0 < cs[0] < cs[1]
    assert Bmin**2+cs[1]**2/(1-h*h) < F(28,100)**2

def main():
    print('Model error limit 100 units in 1,000,000. Synthetic inputs only.')
    x = F(3, 8)
    y = trace(x)
    assert all(0 < j < 1 for j in y)
    p = [round(SCALE*j) for j in y]
    print('Rounded ladder in millionths', *p)
    assert accepts(p, x)
    assert not any(accepts(p, j) for j in [-1, 1])
    local, full = enclosure(p, full=False), enclosure(p)
    display('Local', local)
    display('Full ', full)
    a, b = full[0][0]
    c, d = local[0][0]
    assert c < a < x < b < d
    print('Width ratio local/full (approx)', format(float((d-c)/(b-a)), '.4f'))
    print('Principal theta radians (approx)', format(acos(float(b))/2, '.8f'),
          format(acos(float(a))/2, '.8f'))
    drift = [j + (i-4)*2*ETA for i, j in enumerate(p)]
    assert accepts(drift, x, full=False) and not accepts(drift, x, full=True)
    assert all(0 < j < SCALE for j in drift)
    display('Drift local', enclosure(drift, full=False))
    bad = enclosure(drift)
    assert bad == ([], [])
    display('Drift full ', bad)
    u,v = holdout(p[:8])
    assert u < p[8] < v < p[8]+1000
    print('Ninth reading from first eight, outer in millionths', int(u), int(v)+1)
    visibility(p)
    print('Clean example verifies offset in (0.49,0.51), amplitude below 0.28.')
    examples = [(p,z) for z in (x,x-F(148,10**6),x+F(148,10**6),x+F(149,10**6))]
    examples.append((drift,x))
    for z in [F(-1,2),F(0),F(1,2)]:
        regular = [round(SCALE*j) for j in trace(z)]
        examples.extend([(regular,z),(regular[:-1]+[regular[-1]+201],z)])
    for readings,z in examples:
        assert accepts(readings,z) == primal(readings,z)
    print(len(examples), 'direct vertex tests agree, including periodic aliases.')
    print('126 polynomial cofactor identities checked against all three columns.')
    # Exact absence of false rejections at all corners of the error box.
    # Convert the true trace to a common integer denominator.
    D = max(j.denominator for j in y) * SCALE * 3
    assert all((D*j).denominator == 1 for j in y)
    E = D * ETA // SCALE
    raw = [int(j*D) for j in y]
    valid = 0
    for I, w in blocks:
        z = [at(i, x) for i in w]
        assert sum(k*raw[j] for k, j in zip(z, I)) == 0
        limit = E*sum(map(abs, z))
        for signs in product((-1, 1), repeat=4):
            assert abs(sum(k*s*E for k, s in zip(z, signs))) <= limit
        valid += 1
    assert valid == 126
    print('All 512 joint error corners covered by 126 x 16 signed comparisons.')
    # Aliases at x=1 or x=-1 need their own rank tests.
    assert accepts([22]*N, 1, 0) and accepts([22]*N, -1, 0)
    assert accepts([22, 70]*4+[22], -1, 0)
    assert not accepts([22, 70]*4+[22], 1, 0)
    ramp = list(range(N))
    for w, z in polynomials(ramp):
        assert at(z, 1) == 0
    assert not accepts(ramp, 1, 0)
    print('Endpoint constant, parity and spurious ramp checks passed.')


if __name__ == '__main__':
    main()

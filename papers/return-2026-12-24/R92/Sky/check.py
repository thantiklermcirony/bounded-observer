"""DESI DR2 distance summaries. Rational certificates, NumPy only for discovery and cross-checks."""
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
import hashlib
import numpy as np


def load(which, digest):
    path = Path(__file__).with_name('desi_gaussian_bao_ALL_GCcomb_'+which+'.txt')
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest
    return [s.split() for s in raw.decode().splitlines() if s.strip() and not s.startswith('#')]


rows = load('mean', '9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585')
cov = load('cov', '252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509')
V = [[Q(c) for c in row] for row in cov]
Z = [Q(row[0]) for row in rows]
Y = [1+z for z in Z]
D = [Q(row[1]) for row in rows]
H = [i for i, row in enumerate(rows) if row[2] == 'DH_over_rs']
M = [i for i, row in enumerate(rows) if row[2] == 'DM_over_rs']
assert H == [2, 4, 6, 8, 10, 11] and M == [1, 3, 5, 7, 9, 12]
assert len(rows) == len(V) == 13 and rows[0][2] == 'DV_over_rs'
assert all(len(r) == 13 for r in V)
assert all(V[i][j] == V[j][i] and (i == j or Z[i] == Z[j] or V[i][j] == 0)
           for i in range(13) for j in range(13))
assert all(V[i][i] > 0 for i in range(13))
assert all(Y[i] == Y[j] and V[i][j]**2 < V[i][i]*V[j][j] for i, j in zip(H, M))
assert len(set(Z)) == 7
scale = 10**18


def fmt(x, places=9, upper=False):
    m = 10**places
    k = -((-x*m)//1) if upper else (x*m)//1
    return ('-' if k < 0 else '')+str(abs(k)//m)+'.'+str(abs(k)%m).zfill(places)


def sqrt_box(q):
    n = isqrt((q*scale**2)//1)
    return Q(n, scale), Q(n+1, scale)


def cube_box(q):
    n = (q*scale**3)//1
    x = 1 << ((n.bit_length()+2)//3)
    while x**3 > n:
        x = (2*x + n//(x*x))//3
    assert x**3 <= n < (x+1)**3
    return Q(x, scale), Q(x+1, scale)


def dot(v, w):
    return sum(a*b for a, b in zip(v, w))


sig = [sqrt_box(V[i][i])[1] for i in range(13)]
xs = [Y[i]**2 for i in H]
ys = [Y[i]**3 for i in H]
ds = [D[i] for i in H]
vs = [V[i][i] for i in H]


def radial(kind='base', value=Q(0)):
    # Search for A,B numerically. The proof below only needs the rounded trial.
    f = value if kind == 'extra' else Q(0)
    c = value if kind == 'dust' else Q(0)
    k = value if kind == 'share' else Q(0)
    gain = k/(1-k)/ys[-1]
    P = [1+gain*t for t in ys]
    R = [x+gain*t*xs[-1] for x, t in zip(xs, ys)]
    design = np.array([P, R], float).T
    d, v, h = (np.array(row, float) for row in (ds, vs, ys))
    ab = np.array([.0003, .001*(1-float(k))-float(c)*3.33])
    for _ in range(25):
        F = design@ab + float(c)*h
        r = np.clip(F*d*d, 1-float(f), 1)
        mu = np.sqrt(r/F)
        J = design/r[:, None]*((F*d*d > 1) | (F*d*d < 1-float(f)))[:, None]
        g = -J.T@((mu-d)*mu**3/v)
        Hess = J.T@((mu**5*(4*mu-3*d)/(2*v))[:, None]*J)
        step = np.linalg.solve(Hess, g)
        ab -= step
        if np.linalg.norm(step) < 1.e-17:
            break
    A, B = (Q(round(float(a)*scale), scale) for a in ab)
    assert B >= 0 and A+B > 0
    # Exact primal witness and approximate dual, then impose exact orthogonality.
    F0 = [A*p+B*b+c*t for p, b, t in zip(P, R, ys)]
    coeff = [min(Q(1), max(1-f, F*d*d)) for F, d in zip(F0, ds)]
    pp = [p/r for p, r in zip(P, coeff)]
    rr = [p/r for p, r in zip(R, coeff)]
    vals = [sqrt_box(r/F) for r, F in zip(coeff, F0)]
    upper = sum(max((x-d)**2 for x in pair)/v for pair, d, v in zip(vals, ds, vs))
    tangent = [(a-d)*a**3/v for (a, _), d, v in zip(vals, ds, vs)]
    # Ignore derivatives on inactive rows exactly.
    dual = [Q(0) if 1-f < r < 1 else t for t, r in zip(tangent, coeff)]
    dual[0] = dual[-1] = Q(0)
    u, w = -dot(dual, pp), -dot(dual, rr)
    det = pp[0]*rr[-1]-pp[-1]*rr[0]
    dual[0], dual[-1] = (rr[-1]*u-pp[-1]*w)/det, (pp[0]*w-rr[0]*u)/det
    assert dot(dual, pp) == dot(dual, rr) == 0
    if kind == 'extra':
        assert all((q <= 0 or r == 1-f) and (q >= 0 or r == 1) for q, r in zip(dual, coeff))
        assert [i for i, q in enumerate(dual) if q > 0] == [0, 5]
    if kind in ('dust', 'share'):
        assert dot(dual, ys) > 0
    lower = -c*dot(dual, ys)
    for i, (a, _), q, t in zip(H, vals, dual, tangent):
        lo, hi = D[i]-8*sig[i], D[i]+8*sig[i]
        assert lo > 0 and lo**2+min(Q(0), a-D[i])*(2*lo+a) > 0
        lower += (a-D[i])**2/V[i][i]+t/a**2+(q-t)/(hi if q >= t else lo)**2
    assert 0 < lower <= upper < 64 and upper-lower < Q(1, 10**7)
    return lower, upper, A, B


# Full-data supporting vector in the order of the archived measurement file.
a = [Q(x) for x in """
-56.124124853907 -0.786969271319 2.305434463677 -3.858527038852
5.383243439331 14.151521723207 34.149631083451 6.968229784277
16.046142450702 2.674467589209 2.573133047975 -84.132014120397
-5.329654681003""".split()]
assert len(a) == 13 and a[0] < 0
LIM = Q(36, 25)
TOL = Q(1, 2_000_000)
M2 = 7500


def restrict_box():
    # Any score below 140 permits only the compact shape box used below.
    left, top = H[0], H[-1]
    lo, hi = D[left]-12*sig[left], D[top]+12*sig[top]
    assert lo > hi > 0 and lo**2*(Y[left]**2+3) > hi**2*(Y[top]**2+3)
    assert hi**2*(Y[top]**2+3) < 37**2
    assert 37 < Q(6, 5)*(D[M[-1]]-12*sig[M[-1]])
    assert Y[0]**2-1 > Q(4, 5)**2
    # Bounds on ell(z) from monotonicity in u. Upper by log at u=0.
    assert Z[0]**2 > Q(13, 100)**2*(Y[0]**2+3)
    assert lengths(Y[0], Q(0))[3] < Q(4, 5)
    assert lengths(Y[-1], Q(0))[3] < 2
    assert 95*abs(a[0])+4*sum(abs(a[i]) for i in H)+18*sum(abs(a[i]) for i in M) < M2
    # sinc(x)^(2/3) >= 1-x^2/9 for 0<=x<=1, by squaring and cubing.
    b2 = Q(1, 36)+Q(2, 126)-Q(1, 27)
    b3 = -Q(1, 378)+Q(1, 729)
    assert Q(1, 120)-Q(1, 5040) >= Q(1, 126) and b2+min(0, b3) > 0


assert 2*Q(3, 4)**177/(177*(1-Q(3, 4)**2)) < Q(1, scale)


def log_box(left, right):
    # log X = 2 atanh((X-1)/(X+1)). Outward integer rounding at every step.
    assert 1 <= left <= right <= 7
    l = (scale*(left-1)/(left+1))//1
    h = -((-scale*(right-1)/(right+1))//1)
    l2, h2 = l*l//scale, -((-h*h)//scale)
    low = high = 0
    for j in range(1, 177, 2):
        low += l//j
        high -= (-h)//j
        l, h = l*l2//scale, -((-h*h2)//scale)
    return Q(2*low, scale), Q(2*high+1, scale)


def lengths(y, u):
    lo, hi = sqrt_box(y*y-1+u*u)
    l, h = log_box((y+lo)/(1+u), (y+hi)/(1+u))
    return 1/hi, 1/lo, l, h


def shape_bound(u):
    # Upper quadratic envelope in s=t^2 at one rational u.
    lo, hi, l, h = lengths(Y[0], u)
    vl, vh = cube_box(Z[0]*lo*l*l)[0], cube_box(Z[0]*hi*h*h)[1]
    b0 = a[0]*vl
    b1 = -a[0]*vh*h*h/9
    b2 = b3 = Q(0)
    for i, j in zip(H, M):
        lo, hi, l, h = lengths(Y[i], u)
        b0 += a[i]*(hi if a[i] > 0 else lo)
        if a[j] > 0:
            b0 += a[j]*h
            b1 -= a[j]*l**3/6
            b2 += a[j]*h**5/120
        else:
            b0 += a[j]*l
            b1 -= a[j]*h**3/6
            b2 += a[j]*l**5/120
            b3 -= a[j]*h**7/5040
    bounds = []
    for left, right in [(Q(0), Q(1, 10)), (Q(1, 10), LIM)]:
        c = b2+b3*right
        bounds.extend(b0+b1*s+c*s*s for s in (left, right))
        if c < 0 and left < -b1/(2*c) < right:
            bounds.append(b0-b1*b1/(4*c))
    return max(bounds)


def full_lower():
    restrict_box()
    todo = [(Q(0), Q(2), shape_bound(Q(0)), shape_bound(Q(2)), 0)]
    count = depth = 0
    while todo:
        l, h, lv, hv, n = todo.pop()
        if max(lv, hv)+M2*(h-l)**2/8 < TOL:
            count += 1
            depth = max(depth, n)
        else:
            assert n < 40
            m = (l+h)/2
            mv = shape_bound(m)
            todo.extend([(l, m, lv, mv, n+1), (m, h, mv, hv, n+1)])
    lower = 2*dot(a, D)-dot(a, [dot(row, a) for row in V])-2*37*TOL
    return lower, count, depth

def transverse_box(lo, hi, t):
    # v = ell*sinc(t*ell). All witnesses have t*ell < 1.
    assert 0 < lo <= hi and t*hi < 1
    def series(x, degree):
        return sum((-1)**k*x**(2*k)/factorial(2*k+1) for k in range(degree+1))
    return lo*series(t*hi, 7), hi*series(t*lo, 8)


def correlated_upper(boxes, low_z=False):
    # A convex quadratic on a rectangle never exceeds its largest corner value.
    residual = [(l-d, h-d) for (l, h), d in zip(boxes, D)]
    bound = max(q*q/V[0][0] for q in residual[0])
    for i, j in zip(H, M):
        if low_z and i == H[-1]:
            continue
        h, c, m = V[i][i], V[i][j], V[j][j]
        bound += max((m*u*u-2*c*u*v+h*v*v)/(h*m-c*c)
                     for u in residual[i] for v in residual[j])
    return bound


def upper_example(dust=False, low_z=False):
    if not dust:
        u, t, x = Q('.89701860068'), Q('.118568362'), Q('30.91781822444')
        if low_z:
            u, t, x = Q('1.06924209'), Q('.21019646'), Q('34.07635201')
        def values(i):
            l, h, p, q = lengths(Y[i], u)
            a0, a1 = transverse_box(p, q, t)
            return x*l, x*h, x*a0, x*a1
    else:
        A, B, C, t = Q('.00073032'), Q('.00007634'), Q('.00031631'), Q('.001')
        assert min(A, B, C) > 0 and A+B+C > Q('.001')
        def values(i):
            n = 4096
            step = Z[i]/n
            low = high = Q(0)
            for k in range(n+1):
                y = 1+k*step
                l, h = sqrt_box(1/(A+B*y*y+C*y**3))
                weight = 1 if k == 0 or k == n else 2
                low += weight*l
                high += weight*h
            err = 320*Z[i]**3/(12*n*n)
            a0, a1 = transverse_box(step*low/2-err, step*high/2+err, t)
            return l, h, a0, a1
    boxes = [None]*13
    l, h, p, q = values(0)
    boxes[0] = cube_box(Z[0]*l*p*p)[0], cube_box(Z[0]*h*q*q)[1]
    for i, j in zip(H, M):
        l, h, p, q = values(i)
        boxes[i], boxes[j] = (l, h), (p, q)
    assert all(0 < l <= h for l, h in boxes)
    if low_z:
        l, h = boxes[H[-1]]
        assert Q("10.16766") < l <= h < Q("10.16767")
        print("11 lower-z entries witness predicts radial z=2.33 in", fmt(l, 6), fmt(h, 6, True))
    if not dust and not low_z:
        print("trial z, kind, observed, model (nearest 5 decimals)")
        for i, (l, h) in enumerate(boxes):
            assert round(l, 5) == round(h, 5)
            print("%5.3f %s %8.5f %8.5f" % (Z[i], rows[i][2][:2], D[i], l))
    return correlated_upper(boxes, low_z)


def sensitivity():
    # Fixed decimal brackets from profiling. Only endpoint certificates are needed.
    thresholds = [
        ('12.60', ('.10433074', '.10433076'), ('.00023116197', '.00023116198'), ('.66302934', '.66302936')),
        ('16.82', ('.09060258', '.09060260'), ('.00019877872', '.00019877873'), ('.57428090', '.57428092')),
        ('22.46', ('.07453094', '.07453095'), ('.00016194349', '.00016194351'), ('.47170388', '.47170390'))]
    for q, extra, dust, share in thresholds:
        for name, (l, h) in zip(('extra', 'dust', 'share'), (extra, dust, share)):
            low = radial(name, Q(l))[0]
            high = radial(name, Q(h))[1]
            assert low > Q(q) > high
            print(q, name, l, h, '   endpoint bounds', fmt(low), fmt(high, upper=True))


def gaussian_scales():
    # Nominal coverage radii only. No claim about tail calibration of the survey.
    def exp_minus(x):
        return 1/sum(x**k/factorial(k) for k in range(96))
    for q, a0 in [('12.60', '.05'), ('16.82', '.01'), ('22.46', '.001')]:
        x = Q(q)/2
        assert exp_minus(x)*(1+x+x*x/2) < Q(a0)
    x = Q('22.38')/2
    term = total = Q(1)
    for i in range(6):
        term *= (2*x)/(2*i+1)
        total += term
    assert exp_minus(x)*total/sqrt_box(Q('3.141')*x)[0] < Q('.05')
    assert Q('22.38')*Q('2.5')**2 < Q('139.94975')
    f = Q('.10433074')
    assert f/(2-f) > Q('.055036') and Q('1.05663')**2*(1-f) < 1


def main():
    print("DESI DR2 compressed distances. SHA-256 and covariance blocks verified.")
    lo, hi, A, B = radial()
    print("radial optimum", fmt(lo, 10), fmt(hi, 10, True))
    print("radial witness A B", fmt(A, 18), fmt(B, 18))
    assert lo > Q('57.94095805') and hi < Q('57.94095806')
    low, n, depth = full_lower()
    upper = upper_example()
    print("global interval proof: leaves", n, "max depth", depth)
    print("full covariance optimum", fmt(low), fmt(upper, upper=True))
    assert Q("139.94975") < low <= upper < Q("139.94980")
    dust = upper_example(dust=True)
    print("closed dust example, full score <=", fmt(dust, upper=True))
    assert dust < Q('9.51')
    subset = upper_example(low_z=True)
    assert subset < Q('11.498')
    print("11 lower-z entries witness, restricted score <=", fmt(subset, upper=True))
    gaussian_scales()
    print("radial budget, departure, lower and upper brackets on the required size")
    sensitivity()
    print("all rational comparisons passed")


if __name__ == '__main__':
    main()

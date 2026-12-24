"""R84 integer terms. Exact arithmetic for all decisions, standard Python only."""
from math import isqrt, pi, sin

if not __debug__:
    raise RuntimeError("Run without -O")


def T(u):
    return u*(u+1)//2


def active(cap):
    """Key a=3d+e. Keep the positive sign of z; swapping 3 and 4 gives the other."""
    for k in range(1, isqrt(cap//4)+1):
        for h in range(1, 2*k, 2):
            z = k*h
            a = 4*k*k+(h*h-1)//8
            lo, hi = z, min(a//3, (cap-a)//2)
            if lo <= hi:
                yield a, k, h, lo, hi


def copying(cap):
    for a, k, h, lo, hi in active(cap):
        for d in range(lo, hi+1):
            e, z = a-3*d, k*h
            yield a+2*d, d, e, z, h


def phases(cap):
    """Key a=3d+e for the spectator condition alone."""
    for u in range(1, isqrt(2*cap)+1):
        s = T(u)
        if s > cap:
            break
        for v in range(1, u):
            if (u-v) % 2 or 5*T(v) < 2*s or (s-T(v)) % 3:
                continue
            d = (s-T(v))//3
            yield s-2*d, d, s-5*d, u, v


def certified(cap):
    # A match of keys is necessary. Also require the same admissible d.
    for a, d, e, u, v in phases(cap):
        for b, k, h, lo, hi in active(cap):
            if a == b and lo <= d <= hi:
                yield T(u), d, e, k*h, h, u, v


def direct(cap):
    """Independent scan of d,e,|z|. Compute squared index gaps by radicals.
    No divisibility by the active gap or triangular-number enumeration is used.
    """
    seen = set()
    zero = set()
    count = 0
    for d in range(1, cap//5+1):
        for e in range(cap-5*d+1):
            s = 5*d+e
            a = 3*d+e
            for z in range(1, d+1):
                count += 1
                assert (8*a-3)**2 >= 128*z*z  # active eigenvalue floor
                delta = (8*a+1)**2-128*z*z
                t = isqrt(delta)
                if t*t != delta:
                    continue
                h = isqrt((8*a+1-t)//2)
                if 2*h*h != 8*a+1-t or h % 2 == 0:
                    continue
                record = s, d, e, z, h
                seen.add(record)
                # 4 * (spectator gap)^2 = X + Y - 2 sqrt(XY)
                X, Y = 8*s+1, 8*(s-3*d)+1
                m = isqrt(X*Y)
                if m*m == X*Y:
                    j = isqrt((X+Y-2*m)//16)
                    if 16*j*j == X+Y-2*m and j > 0:
                        zero.add(record)
    return count, seen, zero


def witness(s, d, e, z, h):
    assert d >= z > 0 and e >= 0 and h % 2 == 1 and z % h == 0
    n = [e, d+z, d-z, d+z, d-z, d]
    assert sum(n) == s == 5*d+e
    a, k = 3*d+e, z//h
    # 2 sqrt(2) k +/- h/2 are the two positive active indices.
    assert 32*k*k+h*h == 8*a+1 and 32*k*k >= (h+2)**2
    assert min(6*d, 8*d, 4*d+2*e, 2*s) >= 1
    X, Y = 8*s+1, 8*(s-3*d)+1
    r, t = isqrt(X), isqrt(Y)
    print("s", s, "multiplicities", n, "active gap", h,
          "spectator squared indices", (X, Y), "/ 4")
    assert X == r*r and Y == t*t
    return (r-t)//2


def residual_interval(record):
    # Twice the distance from the spectator gap to the nearest even integer
    # equals dist(sqrt(X)-sqrt(Y), 4Z). Work in units of 1/scale.
    s, d, *_ = record
    X, Y = 8*s+1, 8*(s-3*d)+1
    x, y = isqrt(X*SCALE*SCALE), isqrt(Y*SCALE*SCALE)
    rem = (x-y) % (4*SCALE)
    r0 = min(rem, 4*SCALE-rem)
    if x*x == X*SCALE*SCALE and y*y == Y*SCALE*SCALE:
        return r0, r0
    return max(0, r0-1), min(2*SCALE, r0+1)


CAP = 351
SCALE = 10**12
aa, bb = list(active(CAP)), list(phases(CAP))
for tag, seq in (("active", aa), ("spectator", bb)):
    print(tag, len(seq), "candidate a keys", sorted(row[0] for row in seq))
assert {r[0] for r in aa} & {r[0] for r in bb} == {257}
assert list(certified(CAP)) == [(351, 47, 116, 24, 3, 26, 20)]
unit = [r for r in certified(946) if r[4] == 1]
assert unit == [(946, 81, 541, 14, 1, 43, 37)]
assert list(copying(6)) == [(6, 1, 1, 1, 1)]
assert witness(6, 1, 1, 1, 1) == 1
assert witness(351, 47, 116, 24, 3) == 6
assert witness(946, 81, 541, 14, 1) == 6
count, allcopy, both = direct(CAP)
assert allcopy == set(copying(CAP)) and len(allcopy) == 449
assert both == {r[:5] for r in certified(CAP)}
print("PASS direct scan", count, "triples,", len(allcopy), "copies,", len(both), "D=0")

# Exact record-low comparisons. The decimal D column alone uses floating point.
bestlo = besthi = 3*SCALE
frontier = []
print("Lowest D so far among exact copies (sign of z fixed positive)")
print("s d e z h | D approximate")
for cost in sorted({r[0] for r in allcopy}):
    batch = sorted((residual_interval(r), r) for r in allcopy if r[0] == cost)
    (lo, hi), design = batch[0]
    if hi < bestlo:
        if len(batch) > 1:
            assert hi < batch[1][0][0]
        bestlo, besthi = lo, hi
        frontier.append(cost)
        estimate = 4/3*sin(pi*(lo+hi)/(8*SCALE))**2
        print(*design, "|", f"{estimate:.10g}")
    else:
        assert lo > besthi
assert frontier == [6, 20, 22, 24, 60, 318, 319, 351]

# 4 delta^2/3 <= D <= 10 delta^2/3 for 0<=delta<=1, pi^2 < 10.
def first_below(record, denominator):
    lo, hi = residual_interval(record)
    assert 10*hi**2*denominator < 3*(2*SCALE)**2
    assert all(4*residual_interval(x)[0]**2*denominator > 3*(2*SCALE)**2
               for x in allcopy if x[0] < record[0])
    print("PASS first exact copy with D < 1/"+str(denominator), "at s =", record[0])


first_below((24, 4, 4, 2, 1), 500)
first_below((319, 31, 164, 24, 3), 40000)

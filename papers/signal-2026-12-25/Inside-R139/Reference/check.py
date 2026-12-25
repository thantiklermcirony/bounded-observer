"""R139. Conserving readout of independent signs. No third-party packages."""
from fractions import Fraction as F
from math import comb, sqrt, pi

if not __debug__:
    raise RuntimeError("Run without -O so the checks are active.")


def choose(n, r):
    return comb(n, r) if 0 <= r <= n else 0


def calc(k, x, a=1, b=1):
    """Integer amplitudes, suppress common normalizations until the last step."""
    d = len(x)
    norm = (a*a+b*b)**k*sum(v*v for v in x)
    u = [choose(k, j)*a**(k-j)*b**j for j in range(k+1)]
    v = [choose(k, j)*a**(2*(k-j))*b**(2*j) for j in range(k+1)]
    def conv(z, powers, t):
        return sum(s**powers*z[t-i] for i, s in enumerate(x) if 0 <= t-i <= k)
    p = []
    w = []
    for t in range(k+d):
        w.append(F(conv(v, 2, t), norm))
        p.append(F(conv(u, 1, t)**2, 2**k*norm))
    assert sum(w) == 1 and all(g <= h for g, h in zip(p, w))
    total = sum(p)
    full = sum(sqrt(float(i*j)) for i, j in zip(p, w))**2
    assert float(total**2)-1e-12 <= full <= float(total)+1e-12
    return total, full


def signs(x, s):
    return (-1)**bin(x & s).count("1")


def exhaustive(k, x, a, b):
    """Direct expansion of each sector and each error word for input sign zero."""
    size = 2**k
    norm = size*(a*a+b*b)**k*sum(v*v for v in x)
    counts = [0]*size
    for t in range(k+len(x)):
        for err in range(size):
            val = 0
            for z in range(size):
                j = bin(z).count("1")
                if 0 <= t-j < len(x):
                    val += signs(z, err)*a**(k-j)*b**j*x[t-j]
            counts[err] += val*val
    assert sum(counts) == norm
    for mask in range(1, size):
        r = bin(mask).count("1")
        good = sum(n for e, n in enumerate(counts) if not e & mask)
        assert F(good, norm) == calc(r, x, a, b)[0]
    return size-1


def perron(k, d):
    """Exact component-ratio enclosure, balanced independent signals."""
    mat = [[choose(2*k, k+i-j) for j in range(d)] for i in range(d)]
    x = [1]*d
    for _ in range(100):
        y = [sum(a*b for a, b in zip(row, x)) for row in mat]
        ratios = [F(b, 4**k*a) for a, b in zip(x, y)]
        lo, hi = min(ratios), max(ratios)
        if hi-lo < F(1, 10**12):
            assert x == x[::-1]
            return x, lo, hi
        x = y
    raise AssertionError("No tight eigenvalue enclosure")


def display_enclosure(lo, hi):
    scale = 10**10
    a = lo*scale // 1
    b = -((-hi*scale) // 1)
    return f"[{a//scale}.{a%scale:010d}, {b//scale}.{b%scale:010d}]"


def source(k, n):
    return F(sum(choose(k, i) for i in range(min(k, n)+1)), 2**k)


tested = sum(exhaustive(k, x, a, b)
             for k in range(1, 6) for x in ([1], [1, 1], [1, 3, 2], [1, 0, 2, 1])
             for a, b in ((1, 1), (4, 1)))
print("Exact checks on all nonempty subsets of five or fewer signs:", tested)
assert calc(1, [1], 4, 1)[0] == F(1, 2)
assert calc(1, [1, 1], 4, 1)[0] == F(21, 34)
print("One weak sign a:b = 4:1. Balanced two-level reference:", calc(1, [1, 1], 4, 1)[0])
# Amplitudes in basis (00,01,10,11), conditioned on the file only by projection.
for s in (-1, 1):
    diag, off = [0, 0], 0
    for g in (-1, 1):
        r = (1+g*s)/sqrt(2)
        v = [1, r, g*r, s]
        assert abs(sum(y*y for y in v)/8 - (0.75 if s == g else 0.25)) < 1e-14
        for j in (0, 1):
            diag[j] += (v[j]**2+v[j+2]**2)/8
        off += (v[0]*v[1]+v[2]*v[3])/8
    assert max(abs(y-0.5) for y in diag) < 1e-14
    assert abs(off-1/(2*sqrt(2))) < 1e-14
print("Balanced two-level reference after one sign, diagonal 1/2, next success:", f"{0.5+off/2:.9f}")
print("Balanced signs. P* is enclosed by exact rational arithmetic.")
print("k  D  P* interval                      one sign    one^k       P           F           F/P")
for k, d in ((2, 2), (10, 3), (100, 1), (100, 2), (100, 9), (100, 33)):
    x, lo, hi = perron(k, d)
    p, full = calc(k, x)
    assert lo <= p <= hi
    one = float(calc(1, x)[0])
    assert one**k <= float(p)+1e-12
    assert p <= F(d*comb(2*k, k), 4**k)
    if d == 1:
        assert p == F(comb(2*k, k), 4**k)
    print(f"{k:3d} {d:2d}", display_enclosure(lo, hi),
          " ".join(f"{v:.8f}" for v in (one, one**k, float(p), full, full/float(p))))
print("Exact pure reference return, 100 signs:", f"{comb(200,100)/4**100:.9f}")
print("Source initially at level N, 100 empty inputs, fixed total charge")
for n in (8, 32, 50, 60, 64, 100):
    print("N =", n, "best joint success for freely designed encoding", f"{float(source(100,n)):.10g}")
for k in range(1, 9):
    assert source(k, k) == 1
    for n in range(k+1):
        words = [z for z in range(2**k) if bin(z).count("1") <= n]
        # Coherent decoder maps all charge back to the same source state.
        counts = [sum(signs(z, s) for z in words)**2 for s in range(2**k)]
        assert sum(counts) == len(words)*2**k
        assert F(counts[0], sum(counts)) == source(k, n)
print("Fixed-source decoders through eight signs passed.")
print("Fixed D = 3, uniform amplitudes, scaled P and conditional return")
for k in (10, 100, 400):
    p, f = calc(k, [1]*3)
    print(k, f"{float(p)*sqrt(pi*k)/3:.8f}", f"{f/float(p):.8f}")
print("Predicted limits", 1, f"{2*sqrt(2)/3:.8f}")
print("All checks passed. Synthetic states only.")

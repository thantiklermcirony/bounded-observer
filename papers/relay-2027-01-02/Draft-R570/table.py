"""R570. Deterministic checks for the polynomial word program. Needs NumPy."""
from functools import cache
from itertools import product, combinations
from math import ceil, log, log2

import numpy as np


@cache
def times(width, x, y):
    """Polynomial basis B, zB at each quadratic extension, z^2 = z + c."""
    if width == 1:
        return x & y
    n = width // 2
    mask = (1 << n) - 1
    a, b = x & mask, x >> n
    u, v = y & mask, y >> n
    c = 1 << (n - 1)  # c starts at 1 and is multiplied by each new z
    bv = times(n, b, v)
    low = times(n, a, u) ^ times(n, c, bv)
    high = times(n, a, v) ^ times(n, b, u) ^ bv
    return low | (high << n)


def power2(width, x, i):
    for _ in range(i):
        x = times(width, x, x)
    return x


def value(width, coefficients, x):
    acc = 0
    for coeff in reversed(coefficients):
        acc = times(width, acc, x) ^ coeff
    return acc


def terms(width, coefficients):
    """Yield control mask, target bit mask for each term of the expansion."""
    for j, coeff in enumerate(coefficients):
        bits = [i for i in range(j.bit_length()) if (j >> i) & 1]
        for indices in product(range(width), repeat=len(bits)):
            mask = 0
            v = coeff
            for i, index in zip(bits, indices):
                mask |= 1 << index
                v = times(width, v, power2(width, 1 << index, i))
            if v:
                yield mask, v


def check_tower():
    for h in (1, 2, 4, 8):
        a = 1 << h
        for x in range(1, a):
            assert len({times(h, x, y) for y in range(a)}) == a
        coefficients = [((j * j + 5 * j + 1) % a) for j in range(11)]
        program = list(terms(h, coefficients))
        for x in range(a):
            acc = 0
            for mask, v in program:
                if x & mask == mask:
                    acc ^= v
            assert value(h, coefficients, x) == acc
        print(f"tower h={h}, checked {a} input addresses, {len(program)} terms")


def distributions(t):
    table = np.array([[times(4, a, b) for b in range(16)]
                      for a in range(16)])
    seeds = np.indices((16,) * t).reshape(t, -1)
    out = np.zeros((16**t, 16), dtype=int)
    for coeff in reversed(seeds):
        out = table[out, np.arange(16)] ^ coeff[:, None]
    for start in range(16):
        addresses = (start + np.arange(t) * 5) % 16
        codes = out[:, addresses] @ (16 ** np.arange(t))
        assert np.all(np.bincount(codes, minlength=16**t) == 1)
    return out


def tr4(x):
    square = x @ x
    return np.sum(abs(square) ** 2, axis=(-1, -2))


def moments():
    # The projectors here are deliberately noncommuting and not isotropic.
    rng = np.random.default_rng(570)
    n, d = 16, 4
    v = rng.normal(size=(n, d)) + 1j * rng.normal(size=(n, d))
    v /= np.linalg.norm(v, axis=1)[:, None]
    p = v[:, :, None] * v.conj()[:, None, :]
    assert np.linalg.norm(p[0] @ p[1] - p[1] @ p[0]) > .01
    H = p.mean(axis=0)
    eye = np.eye(d)
    affine = distributions(2)
    u = d * p[affine].mean(axis=1) - eye
    second = (u @ u).mean(axis=0)
    right = (d*d/n)*(H - H @ H) + (d*H-eye) @ (d*H-eye)
    assert np.linalg.norm(second-right) < 1e-12
    print(f"{len(affine)} affine programs, second moment identity passed")

    cubic = distributions(4)
    x = p - H
    ex2 = (x @ x).mean(axis=0)
    xy = x[:, None] @ x[None, :]
    # iid fourth moment partitions AAAA, AABB, ABBA and ABAB respectively.
    iid = (n * tr4(x).mean()
           + n * (n-1) * (2 * np.trace(ex2 @ ex2)
                          + np.trace(xy @ xy, axis1=-2, axis2=-1).mean()))
    total = 0.0
    for block in np.array_split(cubic, 64):
        total += tr4(x[block].sum(axis=1)).sum()
    actual = total / len(cubic)
    assert abs(actual-iid) < 1e-10
    print(f"{len(cubic)} cubic programs, fourth trace moment {actual:.8f}, "
          f"iid prediction {iid.real:.8f}")
    # Partial address output truncation and two unequal label widths.
    reply = (affine[:, :4] & 7)
    for i in range(4):
        for j in range(i):
            assert np.all(np.bincount(reply[:, i]*8 + reply[:, j]) == 4)
    print("shared polynomial, shorter labels and truncated outputs passed")


def omitted_direction():
    # d = 4. Enumerate all equal-weight lists with one omitted ray.
    counts = np.zeros((4, 4), dtype=int)
    defect = np.zeros(4)
    for omitted in range(4):
        a, b, c = [i for i in range(4) if i != omitted]
        for first in combinations(range(9), 3):
            for second in combinations([j for j in range(9) if j not in first], 3):
                row = [a if j in first else b if j in second else c
                       for j in range(9)]
                counts[row[0], row[1]] += 1
                hist = np.bincount(row, minlength=4)
                assert hist.min() == 0
                defect += (4*hist/9-1)**2
    assert counts.min() == counts.max()
    assert np.allclose(defect/counts.sum(), 1/3)
    print(f"{counts.sum()} lists, uniform pairs, each missing one direction")


def toggle(bits, controls, target, borrow):
    if len(controls) <= 2:
        bits[target] ^= int(all(bits[x] for x in controls))
        return
    cut = (len(controls)+2)//2
    a, b = controls[:cut], controls[cut:]
    for _ in range(2):
        toggle(bits, a, borrow, target)
        toggle(bits, b+[borrow], target, a[0])


def controls():
    count = 0
    for n in range(1, 10):
        for initial in product((0, 1), repeat=n+2):
            bits = list(initial)
            toggle(bits, list(range(n)), n, n+1)
            expected = list(initial)
            expected[n] ^= int(all(initial[:n]))
            assert bits == expected
            count += 1
    print(f"{count} toggle basis cases including nonzero borrowed bits passed")


def sizes():
    print("Example counts for q=2^L and assumed gamma=7/8, no measured gap")
    print("L       k     b     m    s   clean<=   4L   seed2   seed2L")
    for L in (16, 64, 256, 1024):
        k = ceil(6*L*log(2)/(-log(7/8)))
        b = 2*L+2*int(log2(L))
        m = 2*L-6*int(log2(L))
        s = (63*k).bit_length()
        h = 1 << (max(b, 6*k)-1).bit_length()
        print(f"{L:4} {k:6} {b:5} {m:5} {s:4} {b+m+s+16:8} "
              f"{4*L:5} {2*h:7} {2*L*h:10}")


if __name__ == "__main__":
    check_tower()
    moments()
    omitted_direction()
    controls()
    sizes()
    print("All checks passed")

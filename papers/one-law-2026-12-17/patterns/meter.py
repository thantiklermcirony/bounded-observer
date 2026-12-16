"""One meter, many fields.

The same two checks are run on raw counts from unrelated subjects.

  signed sum   add up, over every way of joining k trips into loops, the product of the loop values,
               with a minus sign for each swap. It is zero for every k above the size of the record.
  overlap test compare every trip with every other. No combination may come out negative.

Nothing about the subject is told to the meter. Run:  python meter.py
"""
from fractions import Fraction
from itertools import permutations
from math import factorial
import numpy as np


# ---------- the meter ----------
def signed_sum(value, k):
    """Sum over all permutations of k trips, as in the Lean file. value(n) is the loop made of n steps."""
    total = 0
    for p in permutations(range(k)):
        seen, term, cycles = set(), 1, 0
        for i in range(k):
            if i in seen:
                continue
            n, j = 0, i
            while j not in seen:
                seen.add(j); j = p[j]; n += 1
            term *= value(n); cycles += 1
        total += (-1) ** (k - cycles) * term
    return total


def readings(value, kmax):
    """The same numbers divided by k!, by the short recursion (Newton). Exact for whole numbers."""
    e = [Fraction(1)]
    for k in range(1, kmax + 1):
        e.append(sum((-1) ** (i - 1) * e[k - i] * Fraction(value(i)) for i in range(1, k + 1)) / k)
    return e


def size(value, kmax):
    """The last reading that is not zero."""
    e = readings(value, kmax)
    return max(i for i, x in enumerate(e) if x != 0), e


def least_overlap(value, n):
    """Lowest combination of overlaps among 0..n-1 steps. value(-k) is the echo of value(k)."""
    M = np.array([[value(j - i) if j >= i else np.conj(value(i - j)) for j in range(n)] for i in range(n)], complex)
    return np.linalg.eigvalsh(M)[0]


# ---------- number theory: count the solutions of an equation ----------
POLY = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011, 8: 0b100011101, 9: 0b1000010001}


class Field2:
    """Arithmetic with 2^k numbers, by tables."""
    def __init__(s, k):
        s.q = 1 << k; s.exp = [1] * (2 * s.q); s.log = [0] * s.q; x = 1
        for i in range(s.q - 1):
            s.exp[i] = x; s.log[x] = i; x <<= 1
            if x & s.q: x ^= POLY[k]
        for i in range(s.q - 1, 2 * s.q): s.exp[i] = s.exp[i - (s.q - 1)]
        if k == 1: s.exp = [1] * 4; s.log = [0, 0]

    def pw(s, x, n): return 0 if x == 0 else s.exp[(s.log[x] * n) % (s.q - 1)] if s.q > 2 else x
    def mul(s, a, b): return 0 if a == 0 or b == 0 else s.exp[(s.log[a] + s.log[b]) % (s.q - 1)] if s.q > 2 else a & b


def count(curve, k):
    F = Field2(k); R = range(F.q)
    if curve == "circle":            # y^2 + y = x^3 replaced by a line: y = x, plus one point at infinity
        return F.q + 1
    if curve == "one hole":          # y^2 + y = x^3 + x
        left = {}
        for y in R: left[F.pw(y, 2) ^ y] = left.get(F.pw(y, 2) ^ y, 0) + 1
        return 1 + sum(left.get(F.pw(x, 3) ^ x, 0) for x in R)
    if curve == "two holes":         # y^2 + y = x^5 + x^3
        left = {}
        for y in R: left[F.pw(y, 2) ^ y] = left.get(F.pw(y, 2) ^ y, 0) + 1
        return 1 + sum(left.get(F.pw(x, 5) ^ F.pw(x, 3), 0) for x in R)
    if curve == "Klein's surface":   # x^3 y + y^3 z + z^3 x = 0
        return 2 + sum(1 for x in R for y in R if F.mul(F.pw(x, 3), y) ^ F.pw(y, 3) ^ x == 0)


def rings(n):
    """Rings of n beads, black or white, with no two blacks side by side."""
    return sum(1 for m in range(1 << n) if not any((m >> i) & 1 and (m >> ((i + 1) % n)) & 1 for i in range(n)))


if __name__ == "__main__":
    show = lambda e: " ".join(str(x) if x.denominator == 1 else "%.3g" % float(x) for x in e)
    print("The two ways of computing the signed sum agree:",
          all(signed_sum(lambda n: n * n + 1, k) == factorial(k) * readings(lambda n: n * n + 1, k)[k] for k in range(1, 7)))

    print("\n1. NUMBER THEORY. Count solutions with 2, 4, 8, ... numbers. Loop value = 2^n + 1 - count.")
    for c, kmax in (("circle", 8), ("one hole", 8), ("two holes", 8), ("Klein's surface", 8)):
        N = {k: count(c, k) for k in range(1, kmax + 1)}
        v = lambda n: 2 ** n + 1 - N[n]
        s, e = size(v, kmax)
        low = least_overlap(lambda n: s if n == 0 else v(n) / 2 ** (n / 2), kmax + 1) if s else 0.0
        print("   %-16s counts %s" % (c, list(N.values())))
        print("   %-16s signed sums/k!: %s  -> size %d = 2 x %d holes; lowest overlap %.1e" % ("", show(e), s, s // 2, low))
        if c == "Klein's surface":
            for dn in (1,):
                bad = dict(N); bad[3] += dn; w = lambda n: 2 ** n + 1 - bad[n]
                print("   %-16s one count changed by 1: signed sums %s; lowest overlap %.1e  (both checks fail)" % (
                    "", show(readings(w, kmax)), least_overlap(lambda n: s if n == 0 else w(n) / 2 ** (n / 2), kmax + 1)))

    print("\n2. PATTERNS WITH MEMORY. Count rings of beads with no two blacks touching.")
    s, e = size(rings, 10)
    print("   counts %s\n   signed sums/k!: %s  -> memory of %d states" % ([rings(n) for n in range(1, 11)], show(e), s))

    print("\n3. COLOURS. Ways to give k things k different colours out of q: q(q-1)...(q-k+1).")
    for q in (3, 4, Fraction(5, 2)):
        e = readings(lambda n: q, 6); print("   q = %-4s signed sums/k!: %s%s" % (q, show(e), "  <- negative: no such box of colours" if min(e) < 0 else "  -> size %d" % max(i for i, x in enumerate(e) if x)))

    print("\n4. QUARKS. Measured sizes of the nine mixing numbers (Particle Data Group, 2025). No direction is put in.")
    V = {"ud": (0.97367, 0.00032), "us": (0.22431, 0.00085), "ub": (3.82e-3, 0.20e-3), "cd": (0.221, 0.004),
         "cb": (41.1e-3, 1.2e-3), "td": (8.6e-3, 0.2e-3), "tb": (1.010, 0.027)}
    rng = np.random.default_rng(0); D = {k: rng.normal(m, s, 400000) for k, (m, s) in V.items()}
    row = D["ud"] ** 2 + D["us"] ** 2 + D["ub"] ** 2
    print("   total of the first row, which must be 1: %.4f +- %.4f  (short by %.1f standard errors)" % (row.mean(), row.std(), (1 - row.mean()) / row.std()))
    a, b, c = D["ud"] * D["ub"], D["cd"] * D["cb"], D["td"] * D["tb"]
    flat = c - (b - a); gap = flat.mean() / flat.std()
    ok = (a + b > c) & (a + c > b) & (b + c > a); a, b, c = a[ok], b[ok], c[ok]
    beta = np.degrees(np.arccos((b * b + c * c - a * a) / (2 * b * c))); gamma = np.degrees(np.arccos((a * a + b * b - c * c) / (2 * a * b)))
    print("   three loop sizes that must close up: %.2f, %.2f, %.2f (thousandths). Lying flat is excluded by %.0f standard errors," % (1e3 * a.mean(), 1e3 * b.mean(), 1e3 * c.mean(), gap))
    print("   so the sizes alone say the loops have a direction, with corners")
    print("      %.1f +- %.1f degrees   (measured separately, from directions: 22.6 +- 0.4)" % (beta.mean(), beta.std()))
    print("      %.1f +- %.1f degrees   (measured separately, from directions: 65.7 +- 3.0)" % (gamma.mean(), gamma.std()))

    print("\n5. COUNTS READ FROM A RATE. The signed sum one above the size must vanish.")
    for name, m, s, n in (("kinds of light neutrino", 2.9963, 0.0074, 3), ("colours of quark", 2.89, 0.21, 3)):
        x = rng.normal(m, s, 400000); f = x.copy()
        for j in range(1, n + 1): f = f * (x - j) / (j + 1)
        print("   %-24s measured %.4f +- %.4f  -> signed sum for %d: %+.4f +- %.4f" % (name, m, s, n + 1, f.mean(), f.std()))
    g = (1 + 5 ** .5) / 2
    print("   %-24s expected %.4f            -> signed sum for 3: %+.4f, below zero: only possible in flatland" % ("Fibonacci particles", g, g * (g - 1) * (g - 2) / 6))

    print("\n6. CRYSTALS. Brightness-with-direction of the X-ray spots from atoms at random places on a line.")
    for n in (3, 5):
        x = rng.random(n); F = lambda h: np.sum(np.exp(2j * np.pi * h * x)); e = [1 + 0j]
        for k in range(1, 8): e.append(sum((-1) ** (i - 1) * e[k - i] * F(i) for i in range(1, k + 1)) / k)
        print("   %d atoms: size of signed sums/k!: %s  -> size %d" % (n, " ".join("%.2f" % abs(v) for v in e), max(i for i, v in enumerate(e) if abs(v) > 1e-9)))

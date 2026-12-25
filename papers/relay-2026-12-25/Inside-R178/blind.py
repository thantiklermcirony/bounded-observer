"""Blind.md. Exact comparisons of finite positive spectra. Python 3."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import lcm


# Model rows contain (coupling b, squared mode k^2, multiplicity).
def atom_map(model, h):
    atoms = {}
    for b, k2, multiplicity in model:
        assert h > 0 and k2 > 0 and b >= 0
        assert multiplicity > 0 and isinstance(multiplicity, int)
        if b:
            m = 1 + b*h
            u = F(k2)/m
            atoms[u] = atoms.get(u, 0) + multiplicity*(F(b)/m)**2
    return dict(sorted(atoms.items()))


def show(atoms):
    return "  ".join(f"({u}, {w})" for u, w in atoms.items())


def recover(first, second, h1, h2):
    # Intervals must be disjoint, with the same duration units at both settings.
    assert 0 < h1 < h2
    levels = sorted(first)
    assert all(v*h1 > u*h2 for u, v in zip(levels, levels[1:]))
    counts = {}
    returned = {u: F(0) for u in levels}
    for v, w2 in second.items():
        candidates = [u for u in levels if u*h1 < v*h2 and v < u]
        assert len(candidates) == 1
        u, = candidates
        r = v/u
        b = (1-r)/(h2*r-h1)
        k2 = u*(1+h1*b)
        multiplicity = w2*(1+h2*b)**2/b**2
        assert multiplicity.denominator == 1
        counts[b, k2] = int(multiplicity)
        returned[u] += w2/r**2
    assert returned == first
    return counts


def grouped(model):
    counts = {}
    for b, k2, n in model:
        if b:
            counts[b, k2] = counts.get((b, k2), 0) + n
    return counts


def build_swap(h1, h2, r, z):
    # The three squared frequency ratios are z*r, r and r/z.
    assert h1/h2 < r/z < r < z*r < 1
    def row(ratio, u, w):
        b = (1-ratio)/(ratio*h2-h1)
        return b, u*(1+b*h1), w*((1+b*h1)/b)**2
    raw = [row(z*r, 1, 1), row(r/z, z, z*z), row(r, 1, 1), row(r, z, z*z)]
    factor = lcm(*(n.denominator for _, _, n in raw))
    rows = [(b, k2, int(n*factor)) for b, k2, n in raw]
    return rows[:2], rows[2:]


def work_moment(model, j, h):
    assert j in (0, 2, 4, 6, 8)
    return sum(w*u**((2-j)//2) for u, w in atom_map(model, h).items())


def shape(model, h, gain=1, scale=1):
    def measured(j):
        return gain*scale**(j-1)*work_moment(model, j, h)
    return measured(4)*measured(8)/measured(6)**2


def dec(q):
    return Decimal(q.numerator)/Decimal(q.denominator)


def ratio(model, h):
    # Only j=3 needs a square root. The displayed ratio is illustrative.
    with localcontext() as ctx:
        ctx.prec = 45
        j3 = sum(dec(w)/dec(u).sqrt() for u, w in atom_map(model, h).items())
        return j3*j3/dec(work_moment(model, 6, h)*work_moment(model, 0, h))


def work_curvature(model, h):
    def s(j):
        return sum(n/(h+F(1, b))**j for b, _, n in model if b)
    assert s(2) == work_moment(model, 2, h)
    return s(3)**2-s(2)*s(4)


def echo_curvature(model, h):
    # Coincident squared rates. Sum k^2/b times (h+1/b)^(-3).
    def d(j):
        return sum(n*F(k2)/b/(h+F(1, b))**j for b, k2, n in model if b)
    assert d(3) == work_moment(model, 0, h)
    return d(4)**2-d(3)*d(5)


def check():
    original = [(F(b), F(k*k), 1) for b in (1, 3) for k in (1, 2)]
    copy = [(F(1, 3), F(c*k*k, 3), n)
            for c, n in ((2, 4), (1, 9)) for k in (1, 2)]
    a = atom_map(original, F(1))
    assert a == atom_map(copy, F(1))
    assert sum(n for _, _, n in copy) == 26
    print("One setting h=1, four original modes and 26 one-speed modes")
    print("  identical (frequency squared, weight):", show(a))
    assert atom_map(original, F(2)) != atom_map(copy, F(2))
    for h in (F(1), F(2)):
        print(f"  h={h} raw ratio original={ratio(original,h):.10f} "
              f"copy={ratio(copy,h):.10f}")
    assert ratio(original, F(1)) > ratio(original, F(2))
    assert abs(ratio(copy, F(1))-ratio(copy, F(2))) < Decimal('1e-40')

    multi = [(F(1, 23), F(24, 23), 900), (F(1), F(12, 5), 9)]
    single = [(F(1, 3), F(4, 3), 25), (F(1, 3), F(8, 5), 36)]
    print("Two preassigned settings, one speed and two speeds")
    for h in (F(1), F(2)):
        assert atom_map(multi, h) == atom_map(single, h)
        print(f"  h={h} identical atoms:", show(atom_map(multi,h)))
    assert atom_map(multi, F(3)) != atom_map(single, F(3))
    for model, title in ((multi, "two speeds"), (single, "one speed")):
        values = [work_moment(model, 2, F(h)) for h in (1, 2, 3)]
        print(f"  {title}, raw Q2 at h=1,2,3:", ", ".join(map(str, values)))
    assert work_moment(single, 2, F(3)) == F(61, 36)
    assert work_moment(multi, 2, F(3)) > F(61, 36)
    assert F(40**2, 4*544) == F(25, 34)
    assert shape(multi, F(3))/shape(multi, F(1)) == F(27, 26) > F(251, 249)**4
    for model, title in ((multi, "two speeds"), (single, "one speed")):
        values = [shape(model, F(h)) for h in (1, 2, 3)]
        assert all(shape(model, F(h), h+1, F(3, h+1)) == values[h-1]
                   for h in (1, 2, 3))
        assert (len(set(values)) == 1) == (model == single)
        print(f"  {title}, shape at h=1,2,3:", ", ".join(map(str, values)))
    for h in (F(1), F(5, 4), F(2), F(3)):
        for curve in (work_curvature, echo_curvature):
            assert curve(original, h) < 0 and curve(multi, h) < 0
            assert curve(copy, h) == curve(single, h) == 0

    # Six exact transpositions, including two close preassigned settings.
    for n in (2, 4, 8, 16, 64, 1024):
        z = F(5*n+1, 5*n)
        r = F(5*n-2, 5*n)
        h1, h2 = F(1), F(n+1, n)
        x, y = build_swap(h1, h2, r, z)
        assert len({b for b, _, _ in x}) == 2
        assert len({b for b, _, _ in y}) == 1
        for h in (h1, h2):
            assert atom_map(x, h) == atom_map(y, h)
        assert shape(x, 2*h2) != shape(y, 2*h2)
    print("Six exact two-setting swaps passed, down to h2/h1=1025/1024")

    # First scan can merge contributions that the second splits.
    merged = [(F(1), F(2), 3), (F(3), F(4), 5), (F(1), F(8), 2)]
    assert len(atom_map(merged, F(1))) == 2
    assert len(atom_map(merged, F(11, 10))) == 3
    for model in (original, copy, multi, single, merged):
        h1, h2 = F(1), F(11, 10)
        result = recover(atom_map(model, h1), atom_map(model, h2), h1, h2)
        assert result == grouped(model)
    print("Adaptive h=1,11/10 recovered five active pair lists including a split")
    print("Work inverse-square-root and echo inverse-cube-root curvature signs passed")
    print("PASS. Atom and curvature checks use fractions. Displayed ratios use decimals.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use standard Python with assertions enabled")
    check()

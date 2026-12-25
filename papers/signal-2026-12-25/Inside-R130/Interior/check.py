"""Sharp scalar response forecasts from a certified gap, in rational arithmetic.

Use Fraction or integer arguments. Shifts h are relative to one fixed reference
which need not be measured. Boxes are (h, lower, upper). Rectangles are
(h_low, h_high, m_low, m_high). Row order is irrelevant.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run without -O to keep the certificate checks enabled")


def blocks(rows, left, right):
    rows = [(F(h), F(m)) for h, m in rows]
    l, u = F(left), F(right)
    if not (l <= 0 <= u and l < u):
        raise ValueError("folded support must include zero and have positive width")
    if len(rows) < 2 or len(set(h for h, m in rows)) != len(rows):
        raise ValueError("need at least two distinct shifts")
    if any(min(1+h*l, 1+h*u) <= 0 for h, m in rows):
        raise ValueError("shift outside certified open gap")
    d = len(rows)-2
    den = {h: prod(g-h for g, _ in rows if g != h) for h, _ in rows}
    c = [sum(m*(-h)**(d-j)/den[h] for h, m in rows) for j in range(d+1)]

    def hankel(size, w):
        return [[sum(coef*c[i+j+k] for k, coef in enumerate(w))
                 for j in range(size)] for i in range(size)]

    r = d//2
    if d % 2 == 0:
        return hankel(r+1, [1]), hankel(r, [-l*u, l+u, -1])
    return hankel(r+1, [-l, 1]), hankel(r+1, [u, -1])


def det(matrix):
    a = [[F(x) for x in row] for row in matrix]
    v = F(1)
    for i in range(len(a)):
        j = next((k for k in range(i, len(a)) if a[k][i]), None)
        if j is None:
            return F(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            v = -v
        v *= a[i][i]
        for j in range(i+1, len(a)):
            t = a[j][i]/a[i][i]
            for k in range(i+1, len(a)):
                a[j][k] -= t*a[i][k]
    return v


def minors(pair):
    for a in pair:
        for size in range(1, len(a)+1):
            for ix in combinations(range(len(a)), size):
                yield det([[a[i][j] for j in ix] for i in ix])


def fits(rows, left, right):
    return all(x >= 0 for x in minors(blocks(rows, left, right)))


def minimum_modes(rows, right):
    """Sharp minimum for folded support [0,right]. Excludes the affine term."""
    rows = list(rows)
    if not fits(rows, 0, right):
        raise ValueError("data infeasible")
    a, _ = blocks(rows, 0, right)
    if len(rows) % 2 == 0:
        # H_r(1) shifted by one index gives H_{r-1}(z).
        a = [row[:-1] for row in a[1:]]
    for size in range(len(a), 0, -1):
        if det([row[:size] for row in a[:size]]) > 0:
            return size
    return 0


def forecast(rows, shift, left, right):
    """Return both attainable endpoints or None for data outside the class."""
    rows = list(rows)
    if len(rows) < 2:
        raise ValueError("need at least two input readings")
    a = minors(blocks(rows+[(shift, 0)], left, right))
    b = minors(blocks(rows+[(shift, 1)], left, right))
    lo, hi = None, None
    for p, q in zip(a, b, strict=True):
        if q == p:
            if p < 0:
                return None
        elif q > p:
            t = p/(p-q)
            lo = t if lo is None else max(t, lo)
        else:
            t = p/(p-q)
            hi = t if hi is None else min(t, hi)
    assert lo is not None and hi is not None
    return None if lo > hi else (lo, hi)


def corners(boxes, shift=None):
    """For forecasts, high at slots of the target's parity for its lower bound."""
    boxes = list(boxes)
    if any(lo > hi for h, lo, hi in boxes):
        raise ValueError("inverted interval")
    order = sorted([h for h, lo, hi in boxes]+([] if shift is None else [shift]))
    slot = 0 if shift is None else order.index(shift)
    return [[(h, hi if (order.index(h)-slot) % 2 == flip else lo)
             for h, lo, hi in boxes] for flip in (0, 1)]


def whole_box(boxes, left, right):
    """Are all combinations of the independent raw reading intervals admissible?"""
    return all(fits(rows, left, right) for rows in corners(boxes))


def box_forecast(boxes, shift, left, right):
    """Sharp bounds whenever both required corners are feasible."""
    low, high = (forecast(rows, shift, left, right) for rows in corners(boxes, shift))
    if low is None or high is None:
        raise ValueError("forecast corner infeasible, joint constrained fit needed")
    return low[0], high[1]


def rectangle_corners(rectangles, target=None):
    rows = list(rectangles)
    slots = sorted([(a, b) for a, b, lo, hi in rows]+([] if target is None else [target]))
    if (any(a > b for a, b in slots) or any(lo > hi for a, b, lo, hi in rows)
            or any(p[1] >= q[0] for p, q in zip(slots, slots[1:]))):
        raise ValueError("need nonempty rectangles with strictly separated shift intervals")
    k = 0 if target is None else slots.index(target)
    return [[(b, hi) if (slots.index((a,b))-k) % 2 == flip else (a, lo)
             for a, b, lo, hi in rows] for flip in (0, 1)]


def whole_rectangle(rectangles, left, right):
    return all(fits(rows, left, right) for rows in rectangle_corners(rectangles))


def rectangle_forecast(rectangles, target, left, right):
    """Sharp outermost bounds, even when each energy is only known in a bin."""
    low, high = rectangle_corners(rectangles, target)
    a = forecast(low, target[1], left, right)
    b = forecast(high, target[0], left, right)
    if a is None or b is None:
        raise ValueError("forecast corner infeasible, joint constrained fit needed")
    return a[0], b[1]


def segment_box(k, places):
    """Enclose 7 - 3 k coth(k), h=k^2. Exact Taylor and positive tail bounds."""
    if k == 0:
        lower = upper = F(4)
    else:
        v = F(2*k)
        p = term = F(1)
        for j in range(1, 161):
            term *= v/j
            p += term
        assert v < 162
        q = p + term*v/161/(1-v/162)
        lower = 7 - 3*k*(1 + 2/(p-1))
        upper = 7 - 3*k*(1 + 2/(q-1))
    # Pad by a full unit in the last place, including for the reference.
    s = 10**places
    j = (s*(lower+upper)+1)//2
    lo, hi = F(j-1, s), F(j+1, s)
    assert lo <= lower <= upper <= hi
    return k*k, lo, hi


def display(interval, digits=12):
    s = 10**digits

    def fixed(j):
        return ("-" if j < 0 else "") + f"{abs(j)//s}.{abs(j)%s:0{digits}d}"
    a, b = interval
    return f"[{fixed((a*s)//1)}, {fixed(-((-b*s)//1))}]"


def experiment(ks, places, test):
    boxes = [segment_box(k, places) for k in ks]
    gap = (F(0), F(1, 9))
    t = test**2
    assert whole_box(boxes, *gap)
    # The z-weighted block is PD even at the corner where it is smallest.
    weakest = corners(boxes)[1]
    a, _ = blocks(weakest, *gap)
    assert len(ks) % 2 == 1 and det(a) > 0
    print("shifts", [h for h, lo, hi in boxes], "raw radius 10^-"+str(places))
    assert minimum_modes(weakest, gap[1]) == len(a)
    print("smallest finite fit uses", len(a), "poles even allowing arbitrary b >= 0")
    low, high = box_forecast(boxes, t, *gap)
    print("forecast at", t, display((low, high)))
    _, tl, tu = segment_box(test, 15)
    assert low < tl <= tu < high
    print("held-out", display((tl, tu)))
    if len(boxes) <= 7:
        vertices = [forecast(list(zip([h for h, _, _ in boxes], values)), t, *gap)
                    for values in product(*[(lo, hi) for h, lo, hi in boxes])]
        assert all(v is not None for v in vertices)
        assert (low, high) == (min(v[0] for v in vertices), max(v[1] for v in vertices))
        print("two-corner result agrees with all", len(vertices), "vertices")
    return low, high


def controls():
    gap = F(-1, 4), F(1, 5)
    # One finite pole plus linear background. Both sides of the reference sampled.
    def m(h):
        return 3-F(h, 2)-2*h/(1+F(h, 6))
    rows = [(h, m(h)) for h in (0, 2, -3, 3, -1, 1)]
    assert forecast(rows, -2, *gap) == (m(-2),)*2
    assert forecast([(h, 7*v-11) for h, v in rows], -2, *gap) == (7*m(-2)-11,)*2
    assert minimum_modes(rows, gap[1]) == minimum_modes(rows[:-1], gap[1]) == 1
    assert minimum_modes([(0, 5), (1, 3), (2, 1), (3, -1)], gap[1]) == 0
    assert forecast([(0, 0), (1, 0)], 2, *gap) == (0, 0)
    assert forecast([(0, 0), (1, -1), (2, -10)], 3, *gap) is None
    wide = [(0, 0, 0), (1, -1, -1), (2, -10, -1)]
    assert not whole_box(wide, *gap) and fits([(0, 0), (1, -1), (2, -2)], *gap)
    try:
        box_forecast(wide, 3, *gap)
    except ValueError as err:
        assert "corner infeasible" in str(err)
    else:
        raise AssertionError("an infeasible corner was ignored")
    print("singular, gain/offset, constant, monotone impostor and mixed-box controls passed")


def two_sided_controls():
    gap = F(-1, 4), F(1, 5)

    def m(h):
        return 7-sum(h/(1+h*z) for z in [F(-1, 5), F(-1, 6), F(0), F(1, 7), F(1, 8)])

    eps = F(1, 10**6)
    for hs in [(0, 2, -3, -1), (0, 2, -3, -1, 3)]:
        boxes = [(h, m(h)-eps, m(h)+eps) for h in hs]
        assert whole_box(boxes, *gap)
        for t in (-4, -2, 1):
            a, b = box_forecast(boxes, t, *gap)
            assert a < m(t) < b
            for values in product(*[(lo, hi) for h, lo, hi in boxes]):
                c, d = forecast(list(zip(hs, values)), t, *gap)
                assert a <= c <= d <= b
                assert fits([*zip(hs, values), (t, c)], *gap)
                assert fits([*zip(hs, values), (t, d)], *gap)
                assert not fits([*zip(hs, values), (t, c-eps)], *gap)
                assert not fits([*zip(hs, values), (t, d+eps)], *gap)
    print("two-sided gap, both parities, unsorted readings, exact endpoints and exclusions passed")


def probe_experiment():
    # Replay the companion experiment and consume its outward-rounded intervals.
    # Its own tests print an independent transcript, saved in Probe/check.txt.
    with redirect_stdout(StringIO()):
        p = run_path(str(Path(__file__).resolve().parents[1]/"Probe"/"check.py"))
    data = {}
    for i in (1, 2, 3, 5, 6, 7, 8):
        x, g = p["measure"](i, 15, 0)
        m = g/x
        data[i] = (x.l-2, x.h-2, m.l, m.h)
    # No inference from m_4 or from the value of the omitted knob ratio.
    x4, _ = p["measure"](4, 15, 0)
    x9, _ = p["measure"](9, 15, 0)
    gap = -1/(x9.l-2), F(1, 2)
    assert whole_rectangle(data.values(), *gap)
    _, weak_g = blocks(rectangle_corners(data.values())[0], *gap)
    assert len(weak_g) == 3 and det(weak_g) > 0
    lo, hi = rectangle_forecast(data.values(), (x4.l-2, x4.h-2), *gap)
    print("Probe, seven input rectangles at 15 decimal places and a gap edge from shift nine")
    print("at least three further support points beyond the starting pole")
    print("x_4 bin", display((x4.l, x4.h), 16))
    print("predicted m_4", display((lo, hi)))

    def response(r):
        phase = r*p["pi"] - x4/p["L"]*p["b"]*p["beta"] + p["pm"](4*p["D"])
        return p["beta"]*p["cot"](phase)

    a, b = F(39999, 100000), F(40001, 100000)
    assert response(a).l > hi and response(b).h < lo
    print("required first-turn knob ratio strictly between 0.39999 and 0.40001")
    # Only now compare with the hidden row.
    _, g = p["measure"](4, 15, 0)
    m = g/x4
    assert lo < m.l <= m.h < hi and a < F(4, 10) < b
    print("held-out ratio 0.4, m_4", display((m.l, m.h)))


if __name__ == "__main__":
    controls()
    two_sided_controls()
    probe_experiment()
    experiment((0, 1, 3, 5, 7), 3, 4)
    experiment((0, 1, 3, 5, 7), 3, 10)
    experiment((0, 1, 3, 5, 7, 9, 11), 3, 10)
    experiment((0, 1, 3, 5, 7, 9, 11, 13, 15), 4, 16)

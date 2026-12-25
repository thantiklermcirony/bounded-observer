"""R157. Exact three-turn preparations and moments plus numerical return curves.

Python standard library only. No laboratory data are generated or fitted.
"""
from fractions import Fraction as F
from math import cos, sin, log, pi, sqrt
from cmath import exp
from pathlib import Path
import runpy

N = 16
FULL = N - 1
DELTA = F(1, 2)
ZERO = (0, 0, 0)


def ket(x):
    return [int(y == x) for y in range(N)]


def axis(j, sign=1):
    return tuple(sign * int(i == j) for i in (1, 2, 3))


def target(i):
    return FULL ^ (1 << i)


def H(v, p, delta):
    w = [0] * N
    for x, a in enumerate(v):
        if not a:
            continue
        for i, c in enumerate((1,) + p):
            sign = (-1) ** (x & ((1 << i) - 1)).bit_count()
            w[x ^ (1 << i)] += sign * c * a
    w[FULL] += delta * v[FULL]
    return w


def energy2(p):
    return 1 + sum(c * c for c in p)


def variance(v, p, delta=DELTA):
    z = H(H(v, p, delta), p, delta)
    m2 = sum(x * y for x, y in zip(v, z))
    assert m2 == energy2(p)
    return sum(y * y for y in z) - m2 * m2


def word(i):
    p = [(0, 1, 1), (0, -1, 0), (0, 1, -2)]
    if i == 2:
        p = [(y, x, z) for x, y, z in p]
    return p


def prepare(i):
    v = ket(0)
    assert [energy2(p) for p in word(i)] == [3, 2, 6]
    for p in word(i):
        w = H(v, p, DELTA)
        assert w == H(v, p, 0)
        assert H(w, p, DELTA) == [energy2(p) * x for x in v]
        v = w
    # Three quarter turns without (-i)^3. The product of denominators is 6.
    v = [F(x, 6) for x in v]
    assert abs(v[target(i)]) == sum(x * x for x in v) == 1
    return v


def advance(v, p, delta):
    """One numerical quarter turn, Taylor expansion on four subintervals."""
    dt = pi / (8 * sqrt(energy2(p)))
    for _ in range(4):
        term = v
        for k in range(1, 23):
            term = [(-1j * dt / k) * x for x in H(term, p, delta)]
            v = [x + y for x, y in zip(v, term)]
    assert abs(sum(abs(a)**2 for a in v) - 1) < 1e-12
    return v


def bright(n, delta):
    omega = sqrt(2 + delta**2 / 4)
    T = n * pi / sqrt(2)
    return exp(-1j * delta * T / 2) * (
        cos(omega * T) + 1j * delta / (2 * omega) * sin(omega * T))


def formula(i, j, n, delta):
    A = 0.5 if i == j else 0.0
    return abs((1 - A) * (-1)**n + A * bright(n, delta))**2


def quadrature(i, j, n, delta):
    if i != j:
        return 0.
    return -(-1)**n * bright(n, delta).imag


def projected_difference(z, i):
    v, g = z[target(i)], (-1)**(i+1) * z[target(0)]
    return (abs(v - 1j*g)**2 - abs(v + 1j*g)**2) / 2


def static():
    """Joint invariant space for the R157 graph, including its alarm projector."""
    src = Path(__file__).with_name("check.py")
    lib = runpy.run_path(str(src))
    graphs = [lib["machine"](2, 1, d) for d in (F(0), DELTA)]
    _, _, alarm, ports, size = graphs[0]
    assert graphs[1][2:] == graphs[0][2:] and len(ports)*size == 120
    root = ports[((), "source")] * size

    def dot(v, w):
        return sum(a*w.get(x, 0) for x, a in v.items())

    def remove(v, basis):
        w = v.copy()
        for u in basis:
            t = F(dot(u, w), dot(u, u))
            if t:
                for x, z in u.items():
                    w[x] = w.get(x, 0) - t*z
                    if not w[x]:
                        del w[x]
        return w

    # Split every candidate by alarm before Gram-Schmidt.
    basis, queue = [], [{root: 1}]
    while queue:
        v = remove(queue.pop(0), basis)
        if not v:
            continue
        basis.append(v)
        for g, _, *_ in graphs:
            y = lib["advance"](g, v)
            for side in (False, True):
                queue.append({x: z for x, z in y.items() if (x in alarm) == side})
    m = len(basis)
    assert m == 11 and all(dot(v, w) == 0 for i, v in enumerate(basis) for w in basis[:i])
    fired = [i for i, v in enumerate(basis) if set(v) <= alarm]
    assert len(fired) == 4
    assert all(i in fired or set(v).isdisjoint(alarm) for i, v in enumerate(basis))
    print("R157 d=2 s=1 root space, common to all shifts")
    print("Dimension", m, "alarm basis indices", fired, "root 0")
    print("Basis squared norms", *[str(dot(u, u)) for u in basis])
    for delta, model in zip((0, DELTA), graphs):
        graph, scale, *_ = model
        cols = [lib["advance"](graph, v) for v in basis]
        assert all(not remove(c, basis) for c in cols)
        entries = [[F(dot(u, c), scale) for c in cols] for u in basis]
        print("Upper triangle before norm division for delta", delta)
        print(*[f"({i},{j})={x}" for i, row in enumerate(entries)
                for j, x in enumerate(row) if i <= j and x])
        cross = {(i, j) for i in range(4) for j in range(4,m) if entries[i][j]}
        assert cross == ({(2,4)} if delta else set())
        amp = F(entries[0][1]*entries[1][2]*entries[2][4])
        amp /= dot(basis[1], basis[1])*dot(basis[2], basis[2])
        coefficient = amp**2 / (dot(basis[4], basis[4])*36)
        assert coefficient == F(delta**2, 18)
        print("t^6 alarm coefficient", coefficient)
        h = [[float(x)/sqrt(dot(basis[i], basis[i])*dot(basis[j], basis[j]))
              for j, x in enumerate(row)] for i, row in enumerate(entries)]
        assert h == list(map(list, zip(*h)))
        assert max(sum(map(abs, row)) for row in h) < 12
        v = [1] + [0]*(m-1)
        ts = [20, 40, 86, 172, 258, 344, 430]
        _, ref = lib["readout"](model, [F(k,20) for k in ts], N=760)
        for k in range(1, 431):
            term = v
            for j in range(1, 23):
                term = [(-.05j/j)*sum(a*b for a, b in zip(row, term)) for row in h]
                v = [x+y for x, y in zip(v, term)]
            if k in ts:
                assert abs(sum(abs(a)**2 for a in v) - 1) < 1e-11
                prob = float(ref[ts.index(k)])
                assert abs(prob - sum(abs(v[b])**2 for b in fired)) < 1e-11
                print(f"t {k/20:4.1f} alarm {prob:.10f}")
                if not delta:
                    assert prob == 0
    radius = sqrt(log(2 / .05) / 5000)
    print(f"Two-arm 95% radius with 5000 runs per arm {radius:.6f}, plus 0.01 bias per arm {radius+.02:.6f}")
    assert radius + .02 < prob / 2


def main():
    static()
    print()
    print("Exact preparation and squared-energy variances, delta=1/2")
    for i in (1, 2):
        v = prepare(i)
        print(f"history {i}, target {target(i)}, signed amplitude before i = {v[target(i)]}")
        for j in (1, 2):
            values = [variance(v, p) for p in (ZERO, axis(j), axis(j, -1))]
            excess = (values[1] + values[2]) / 2 - values[0]
            assert excess == DELTA**2 * int(i == j)
            print(f"axis {j}  w(0), w(+), w(-) = {' '.join(map(str, values))}  excess {excess}")
    print("Moment contrast ratios vs R156 axis word and uniform projective mix:",
          DELTA**2 / F(1, 32), DELTA**2 / F(9, 32768))
    worst = 0
    for delta in (0.0, 0.01, 0.5):
        print(f"\nIdeal simulator, delta={delta}, direct numerical propagation")
        cells = {}
        quadratures = {}
        for i in (1, 2):
            v = ket(0)
            for p in word(i):
                v = advance(v, p, delta)
            assert abs(abs(v[target(i)]) - 1) < 1e-12
            for j in (1, 2):
                z = v
                fake = ket(i)  # A misaligned readout swaps target(i) with i.
                for n in range(1, 7):
                    for _ in range(2):
                        z = advance(z, axis(j), delta)
                        fake = advance(fake, axis(j), delta)
                    cells[i, j, n] = R = abs(z[target(i)])**2
                    quadratures[i, j, n] = Q = projected_difference(z, i)
                    worst = max(worst, abs(R - formula(i, j, n, delta)))
                    worst = max(worst, abs(Q - quadrature(i, j, n, delta)))
                    assert abs(Q + quadrature(i, j, n, -delta)) < 1e-12
                    assert abs(abs(fake[i])**2 - 1) < 1e-12
        print("n         R11          R12          R21          R22           C            Q11")
        for n in range(1, 7):
            row = [cells[i, j, n] for i in (1, 2) for j in (1, 2)]
            C = (row[1] + row[2] - row[0] - row[3]) / 2
            assert C > -1e-12
            if abs(C) < 1e-12:
                C = 0.
            print(n, *(f"{x:12.9f}" for x in row + [C, quadratures[1, 1, n]]))
    assert worst < 1e-12
    print("All 72 returns and 72 quadratures agree with formulas within 1e-12.")
    print("Readout-only basis swap gives all returns 1 within 1e-12.")
    print("\nIllustrative design calculations, no measured R157 data")
    maps = 3 + 2 * 6 + 1
    print("Full maps", maps, "nominal waveform time ms", maps * 150 * 4 / 1000)
    shrink = (1 - (1 - .982) * 16 / 15)**maps
    print(f"Independent depolarizing example: multiplier {shrink:.6f}, C {C*shrink:.6f}")
    radius = sqrt(log(2 / .05) / (2 * 200))
    bias = .05
    print(f"95% sampling radius, 200 runs per cell {radius:.6f}")
    print(f"With assumed absolute bias <= 0.05 per cell {radius + 2*bias:.6f}")
    print(f"Half of ideal separation {C/2:.6f}")
    assert 2*bias + radius < C/2


if __name__ == "__main__":
    main()

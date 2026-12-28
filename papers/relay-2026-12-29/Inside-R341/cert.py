"""Exact-decimal interval replay of gate and degree certificates.

Every CSV number is a rational. Each scalar interval [l,h] represents
[l/S,h/S] with directed integer rounding. For exp(i*x), divide x by 64,
enclose the Taylor polynomial and integral remainder, then square six times.
Each phase gate is I + (exp(i*x)-1) aa*/(a*a). Normalize the input by its
squared norm only when reading probabilities. These exact gates are unitary.

For any real degree < d trigonometric polynomial p with 0 <= p <= 1 on
the circle, |c_j| <= 1 by the Fourier integral. Hence |sum_i v_i p(x_i)|
is bounded by |sum_i v_i| plus twice the sum over 1 <= j < d of upper
bounds on |sum_i v_i exp(i*j*x_i)|, using |Re|+|Im|. Subtract this debt
from sum_i v_i y_i and divide by sum_i |v_i| e_i for a lower bound on
max_i |p(x_i)-y_i|/e_i. The upper bound uses the archived degree-d gates.
Only printed numbers are tested. No optimizer or sampling model is used.
"""
from csv import reader
from fractions import Fraction as F
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = 10**128
ZERO = (0, 0)
ONE = (S, S)
N = 96
NAMES = ("MQC_L1_q1", "MQC_L1_q2", "MQC_L1_q3",
         "MQC_L2_para", "MQC_L2_seq", "MQC_L3_para", "MQC_L3_seq", "Bao60")


def scale(a, num, den):
    """Multiply an interval by the exact rational num/den."""
    assert den > 0
    x, y = a[0]*num, a[1]*num
    return min(x, y)//den, -((-max(x, y))//den)


def iv(x):
    return scale(ONE, x.numerator, x.denominator)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    p = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return min(p)//S, -((-max(p))//S)


def plus(z, w):
    return add(z[0], w[0]), add(z[1], w[1])


def times(z, w):
    a, b = z
    c, d = w
    return add(mul(a, c), neg(mul(b, d))), add(mul(a, d), mul(b, c))


def rotation(x):
    t = x/64
    assert abs(t) <= F(1, 2)
    # Remainder <= |t|^(N+1)/(N+1)! <= 1/S since |exp(i*s)|=1 for real s.
    assert S <= 2**(N+1)*factorial(N+1)
    a, b = ONE, ZERO
    for j in range(N, 0, -1):
        a, b = (add(ONE, scale(b, -t.numerator, j*t.denominator)),
                scale(a, t.numerator, j*t.denominator))
    z = add(a, (-1, 1)), add(b, (-1, 1))
    for _ in range(6):
        z = times(z, z)
    return z


def projector(row):
    x, y, u, v = row
    a, b = x*x+y*y, u*u+v*v
    n = a+b
    assert n > 0
    r, s = iv((x*u+y*v)/n), iv((y*u-x*v)/n)
    return (iv(a/n), ZERO), (r, s), (r, neg(s)), (iv(b/n), ZERO)


def probability(z, initial, gates):
    a, b, c, d = initial
    x, y = (iv(a), iv(b)), (iv(c), iv(d))
    n = a*a+b*b+c*c+d*d
    assert n > 0
    shift = add(z[0], neg(ONE)), z[1]
    for p, q, r, s in gates:
        x, y = (plus(x, times(shift, plus(times(p, x), times(q, y)))),
                plus(y, times(shift, plus(times(r, x), times(s, y)))))
    lo, hi = add(mul(x[0], x[0]), mul(x[1], x[1]))
    assert hi >= lo and (hi-lo)*10**50 < n*S
    return F(lo, S)/n, F(hi, S)/n


def debt(phases, weights, d):
    totals = [(ZERO, ZERO)]*(d-1)
    for z, v in zip(phases, weights):
        w = z
        for j in range(d-1):
            term = tuple(scale(a, v.numerator, v.denominator) for a in w)
            totals[j] = plus(totals[j], term)
            w = times(w, z)
    residual = sum(max(abs(lo), abs(hi)) for pair in totals for lo, hi in pair)
    return abs(sum(weights))+F(2*residual, S)


def read_csv(name, columns):
    with (ROOT/(name+".csv")).open(encoding="utf8", newline="") as f:
        src = reader(f)
        assert next(src) == columns
        rows = list(src)
    assert rows and all(len(row) == len(columns) for row in rows)
    return rows


def split_table(name, columns):
    result = {key: [] for key in NAMES}
    for key, index, *entries in read_csv(name, columns):
        assert int(index) == len(result[key])
        result[key].append(tuple(map(F, entries)))
    return result


def verify(name, axes, witness):
    fields = ["k_phi", "k_phi_err"] if name == "Bao60" else ["P0e", "P0e_err"]
    trace = [tuple(map(F, row)) for row in read_csv(name, ["phase_rad"]+fields)]
    weights = [w for (w,) in witness]
    assert len(weights) == len(trace) and all(e > 0 for x, y, e in trace)
    phases = [rotation(x) for x, y, e in trace]
    gates = [projector(v) for v in axes[1:]]
    d = len(gates)
    assert d >= 1
    den = sum(abs(v)*e for v, (x, y, e) in zip(weights, trace))
    dot = sum(v*y for v, (x, y, e) in zip(weights, trace))
    assert den > 0
    lower = (dot-debt(phases, weights, d))/den
    upper = max(abs(p-y)/e for z, (x, y, e) in zip(phases, trace)
                for p in probability(z, axes[0], gates))
    assert upper < 3 < lower
    return len(trace), d, upper, lower


def show(x, up):
    unit = 10**8
    integer = -((-x*unit)//1) if up else (x*unit)//1
    return f"{integer//unit}.{integer%unit:08d}"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    gates = split_table("gates", ["trace", "step", "a_real", "a_imag", "b_real", "b_imag"])
    weights = split_table("witness", ["trace", "row", "weight"])
    print("Trace           rows   d   upper at d   lower below d")
    count = 0
    for name in NAMES:
        n, d, upper, lower = verify(name, gates[name], weights[name])
        count += n
        print(f"{name:14} {n:5d} {d:3d} {show(upper, True):>12} {show(lower, False):>15}")
    print(f"{count} rows. Exact printed decimals. All probability intervals narrower than 1e-50.")
    print("Outward rounding. All schedules below 3 bars. Every lower degree needs more than 3 bars.")

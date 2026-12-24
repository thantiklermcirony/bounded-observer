"""Independent synthetic audit of the June 2026 IDA manuscript.

Default checks require Python 3.10+. Add --demo for the NumPy illustration.
No data files, device drivers, outputs to a controller, or network calls.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
from math import atanh, exp, isclose, log, sqrt, tanh


def check(condition, reason):
    if not condition:
        raise AssertionError(reason)


def history(distances, beta):
    """Evaluate the June appendix's advance predicate for clean synthetic rows.

    Only the advance predicate and moments are reconstructed. No drive level
    is computed. The default 250 ms frame interval gives offsets 4,20,120,480.
    """
    a = exp(-beta / 4)
    level = 0.0
    streak = 0
    for i, distance in enumerate(distances):
        old = level
        level = a * old + (1 - a) * max(0, distance - 0.6)
        fast = i >= 4 and distances[i - 4] > distance
        slow_admitted = i < 480 or distances[i - 480] >= distance
        streak = streak + 1 if fast and slow_admitted and level < 0.8 else 0
        contrary = any(i >= k and distances[i - k] < distance for k in (20, 120))
        yield i / 4, level, streak >= 3, level > old, contrary


def algebra():
    # Test the distinction between composing effects and averaging them.
    odds = lambda p: p / (1 - p)
    e = Q(1, 2)
    single = odds(e)
    pair = 2 * single / (1 + 2 * single)
    check(pair == Q(2, 3) and log(single) == 0, "Hill-1")
    for i in range(1, 100):
        x = Q(i, 100)
        independent = 1 - (1 - x)**2
        check(independent - 2 * x / (1 + x) == x*x*(1-x)/(1+x), "gap")
    root = (sqrt(5) - 1) / 2
    check(isclose(root**2 + root, 1), "stationary point")
    check(atanh(-0.5) + atanh(0.5) == 0, "symmetric sample")
    print(f"Hill-1 half + half = {pair}. Gap peaks at {root:.10f}.")

    # Difference in distances can have either sign, even at fixed drift.
    for b, z, x in product(range(-3, 4), repeat=3):
        check(abs(abs(x-z)-abs(x-b)) <= abs(b-z), "reverse triangle")
    hidden = [abs(x)-abs(x-1) for x in (0, Q(1, 2), 1)]
    check(hidden == [-1, 0, 1], "drift")
    print("Fixed baseline displacement 1. Hidden signed differences -1, 0, 1.")

    # Two segments each carry half the total leak weight. Dead band = 0.
    def moments(values):
        x, y = values
        return Q(x+y, 2), Q(x*x+y*y, 2)
    a, b, c = map(moments, [(2, 2), (0, 3), (0, 4)])
    check(a[0] > b[0] and a[1] < b[1], "ranking reverses")
    check(a[0] == c[0] and a[1] != c[1], "not a function")
    print("Linear / quadratic means (2,4), (1.5,4.5), (2,8).")

    # Distinct unnormalized and normalized integrals.
    beta, dt = 0.3, 0.25
    decay = exp(-beta*dt)
    raw = normalized = 0.0
    for excess in (0.0, 1.0, 3.0, 0.0, 1.5):
        raw = decay*raw + (1-decay)*excess/beta
        normalized = decay*normalized + (1-decay)*excess
        check(isclose(normalized, beta*raw), "normalization")
    for j in range(101):
        z = 4*(j/100 - 0.5)
        check(isclose(atanh(tanh(z)), z, abs_tol=1e-14), "round trip")
    check(Q(35, 36) > Q(4, 10), "confidence floor")
    print("Normalized residue = beta times raw. Band-coordinate round trip passed.")

    rows = list(history([1.2 - 0.05*i for i in range(7)], 0.05))
    check(rows[-1][2:4] == (True, True), "advance during rise")
    print(f"At 1.50 s the predicate advances as residue rises from "
          f"{rows[-2][1]:.9f} to {rows[-1][1]:.9f}.")
    # A 120 s history also permits an advance with rising residue.
    rows = list(history([1.2]*480 + [1.15, 1.10, 1.05, 1.0, 0.95, 0.9], 0.05))
    check(rows[-1][2] and not rows[-1][3], "positive return control")
    full = [1.2]*12 + [0.0]*464 + [1.2 - 0.05*i for i in range(7)]
    row = list(history(full, 0.05))[-1]
    check(row[0] >= 120 and row[2:] == (True, True, True), "full-history witness")
    print("A 120.50 s witness still advances during a rise with both middle windows adverse.")


def illustration():
    import numpy as np
    # Rebuild the seed-zero synthetic signal in Appendix A. Both tails stop
    # after 12 seconds. No human observations enter these statistics.
    rng = np.random.default_rng(0)
    fs = 128
    t = np.arange(240*fs) / fs
    x = 0.6*np.sin(20*np.pi*t) + 0.3*rng.standard_normal(len(t))
    for start, tau in ((60, 4), (180, 40)):
        env = np.where((t >= start) & (t < start + 12), 1.5*np.exp(-(t-start)/tau), 0)
        x += env*rng.standard_normal(len(t))
    windows = np.lib.stride_tricks.sliding_window_view(x, fs)[:-1:32]
    power = abs(np.fft.rfft(windows*np.hanning(fs)))**2
    ratio = power[:, 8:14].sum(1)/(power.sum(1)+1e-12)
    z = 4*(ratio-0.5)
    # Printed code uses a strict upper bound on each start index.
    ref = z[:76]
    d = abs(z-ref.mean())/(ref.std()+1e-9)
    rows = list(history(d, 0.3))
    check(len(rows) == 956, "frame count")
    print("Synthetic June example. Times follow the printed window-start convention.")
    print("Seconds   Mean residue   Advances   Rising on advance   Adverse middle on advance")
    for left, right, expected in [
        (20, 55, (28, 3, 15)), (60, 110, (22, 2, 9)), (180, 230, (4, 0, 1)),
        (60, 72, (0, 0, 0)), (180, 192, (0, 0, 0)), (20, 239, (68, 7, 33)),
    ]:
        selected = [r for r in rows if left <= r[0] < right]
        vals = tuple(int(sum(r[j] for r in selected if r[2])) for j in (2, 3, 4))
        check(vals == expected, f"advance counts {left}-{right} {vals}")
        mean = sum(r[1] for r in selected)/len(selected)
        print(f"{left:3}-{right:3}   {mean:12.6f}   {vals[0]:8}   {vals[1]:17}   {vals[2]:25}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="include NumPy illustration")
    args = parser.parse_args()
    algebra()
    if args.demo:
        illustration()
    print("PASS")

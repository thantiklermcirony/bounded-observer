"""Offline retrospective. See Retrospective.md and ../Adaptation/Replay.md."""
import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "Adaptation"))
from replay import trials, source as first_hash
from second import parse, source as second_hash

M = 64
scale = 10**24
root = isqrt(15 * scale**2)
sqrt15 = (F(root, scale), F(root + 1, scale))


def display(x):
    """Round a nonnegative rational to six decimal places."""
    units = int(x * 10**6 + F(1, 2))
    return f"{units // 10**6}.{units % 10**6:06d}"


def costs(loss, mean_square, inv_v2):
    extra = inv_v2 - mean_square
    minimum = int(extra / (1 - loss)) + 1 if loss < 1 else "none"
    if loss < 1:
        assert loss + extra / minimum < 1
        assert minimum == 1 or loss + extra / (minimum - 1) >= 1
    return display(loss + extra / M), minimum


def report(year, digest, rows, counts):
    histories, gains = {}, {}
    n = slots = 0
    rolling = loss = square = F(0)
    for key, x, y in rows:
        products = histories.setdefault(key, [])
        g = gains.get(key, F(0))
        if len(products) >= 4:
            n += 1
            slots += len(products)
            rolling += (x * F(sum(products[-4:]), 4) - y)**2
            loss += (x * g - y)**2
            square += g**2
        products.append(x * y)
        gains[key] = (3 * g + 2 * x * y) / 5
    assert (len(rows), len(histories), n) == counts
    rolling, loss, square = rolling / n, loss / n, square / n
    # The inverse squared visibility is 31 + 8 sqrt(15) or 25/9.
    # Both rational bounds must give the same rounding and strict threshold.
    low, high = [costs(loss, square, 31 + 8 * q) for q in sqrt15]
    assert low == high
    print("Hensen et al.", year, "4TU.ResearchData", digest)
    print("accepted streams forecasts final_readouts prefix_slots")
    print(len(rows), len(histories), n, n * M, slots * M)
    print("blank last4_mean exact_EWMA mean_g_squared")
    print("1.000000", display(rolling), display(loss), display(square))
    print("source expected_MSE_at_64 min_M_below_blank")
    print("fixed", *low)
    print("intermittent", *costs(loss, square, F(25, 9)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python -B replay_scatter.py first.zip second.zip")
    first, second = map(Path, sys.argv[1:])
    print("Retrospective only. Independent full-prefix replays, final parity only.")
    print("M = 64. Unclipped signed mean squared error. No physical runs.")
    report(2015, first_hash, list(trials(first)), (245, 4, 229))
    report(2016, second_hash, list(parse(second.read_bytes())), (300, 8, 268))

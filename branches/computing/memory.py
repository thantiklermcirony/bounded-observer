"""Two small models of retained state. Standard library only, Python 3.11+.

These are independent reference calculations. Neither upstream package runs
here. All arithmetic is exact, including the simulated rounding of integers.
"""
from fractions import Fraction
from itertools import product


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def rounded(n):
    """Nearest integer representable with 53 significant bits, ties to even.

    Only integer operands in the normal binary64 range, plus zero, occur here.
    Round by exact rational division so intermediate steps are reproducible.
    """
    spacing = 1 << max(0, abs(n).bit_length() - 53)
    return spacing * round(Fraction(n, spacing))


def running_mean(values, width):
    """A deliberately lossy running sum with rounded incoming-minus-outgoing."""
    total = 0
    for i, value in enumerate(values):
        departed = values[i - width] if i >= width else 0
        total = rounded(total + rounded(value - departed))
    return Fraction(total, width)


def window_mean(values, width):
    """Keep the ordered active window and an exact integer accumulator."""
    ring = [0] * width
    total = 0
    for i, value in enumerate(values):
        slot = i % width
        total += value - ring[slot]
        ring[slot] = value
    return Fraction(total, width)


def windows():
    large = 10**19
    clean = (0, 0, 3, 4, 5)
    stale = (large, large, 3, 4, 5)
    check(rounded(large), large)
    check(rounded(large + 3), large)
    check([running_mean(x, 3) for x in (clean, stale)], [4, 0])
    check([window_mean(x, 3) for x in (clean, stale)], [4, 4])
    print("Final mean of [3, 4, 5] after two zeros or two large values")
    print("  Rounded running sum gives 4 and 0. Exact window gives 4 and 4.")

    # A current answer alone need not support the next update. With a
    # width-three window, append zero twice and read after each append.
    words = list(product(range(3), repeat=3))
    signatures = set()
    trials = 0
    for word in words:
        readings = tuple(window_mean(word + (0,) * j, 3) for j in range(3))
        signatures.add(readings)
        totals = tuple(3 * x for x in readings) + (0,)
        check(tuple(a - b for a, b in zip(totals, totals[1:])), word)
        for prefix in product((0, 7, -large, large), repeat=2):
            check(window_mean(prefix + word, 3), Fraction(sum(word), 3))
            trials += 1
    check(len({row[0] for row in signatures}), 7)
    check(len(signatures), len(words))
    print(f"  {trials} prefix checks passed. Seven means, 27 future signatures.")


def reservations():
    # A worker starts with capacity three for A. Only outstanding counts
    # matter for this question. The independent reference keeps task labels.
    trials = failures = 0
    for active in product((False, True), repeat=3):
        held = {i for i, yes in enumerate(active) if yes}
        previous = {"A": len(held)}
        for new_limit in range(1, 4):
            if new_limit < len(held):
                continue
            capacity = {"A": new_limit, "B": 1}
            expected = {"A": len(held), "B": 0}
            # Failure control. Erasing usage on an update loses active work.
            erased = dict.fromkeys(capacity, 0)
            failures += int(erased != expected)
            used = {key: previous.get(key, 0) for key in capacity}
            check(used, expected)
            remaining = held.copy()
            for task in sorted(held):
                remaining.remove(task)
                used["A"] -= 1
                check(used, {"A": len(remaining), "B": 0})
            check(used, {"A": 0, "B": 0})
            trials += 1
    check((trials, failures), (19, 16))
    print("Capacity changes while work is reserved")
    print(f"  Erasing usage fails {failures}/{trials} cases. Retaining it passes all.")


if __name__ == "__main__":
    windows()
    reservations()

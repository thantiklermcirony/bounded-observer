"""Exact event gaps for the R439 cyclic sign table. Python 3.11 and NumPy.

From the repository root run python -B branches/computing/pair.py
"""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from pathlib import Path
import runpy


SOURCE = (Path(__file__).resolve().parents[2]
          / "papers/relay-2026-12-30b/Draft-R439/offsets.py")
N = 17
MASK = 56467


def scan(np, transformed, denominator):
    """Return the best integer event numerator at each prefix."""
    best = []
    seen = 0
    for length in range(1, N + 1):
        prefix = (1 << length) - 1
        masks = np.arange(prefix + 1, dtype=np.int64)
        a = transformed[prefix]
        b = transformed[masks]
        c = transformed[prefix ^ masks]
        # Four signed cell counts times four, total parity first.
        four = np.stack((a+b+c, a-b-c, -a+b-c, -a-b+c))
        assert not np.any(four % 4) and not np.any(four.sum(axis=0))
        gaps = np.maximum(four // 4, 0).sum(axis=0)
        # Independently optimize over events containing one or two cells.
        formula = np.maximum(2 * np.maximum(abs(a), np.maximum(abs(b), abs(c))),
                             abs(a) + abs(b) + abs(c))
        assert np.array_equal(4 * gaps, formula)
        seen += len(masks)
        best.append(int(gaps.max()))
        if length == N:
            assert gaps[MASK] == best[-1]
    assert seen == 262142
    winners = [j for j, x in enumerate(best, 1) if x == max(best)]
    assert winners == [16, 17]
    print("Prefix and mask choices", seen)
    print("Winning prefix lengths", *winners)
    return Fraction(max(best), denominator)


def direct(np, signs_by_visit):
    """Run the winning circuit on every column with integer amplitudes."""
    size = len(signs_by_visit[0])
    # Twice the |++> state, axes path, port, script.
    state = np.ones((2, 2, size), dtype=np.int64)
    flipped = 0
    flips = []
    for tick, signs in enumerate(signs_by_visit, 1):
        bit = (MASK >> (tick - 1)) & 1
        if flipped != bit:
            state[1] = state[1, ::-1].copy()
            flips.append(tick)
            flipped = bit
        state[:, 1] *= signs
    if flipped:
        state[1] = state[1, ::-1].copy()
    assert flips == [1, 3, 5, 6, 8, 9, 11, 14, 15, 17]
    # X readout on both wires. Every script gives one deterministic cell.
    port_plus = state[:, 0] + state[:, 1]
    port_minus = state[:, 0] - state[:, 1]
    read = np.stack((port_plus[0] + port_plus[1], port_plus[0] - port_plus[1],
                     port_minus[0] + port_minus[1], port_minus[0] - port_minus[1]))
    assert np.all((read * read).sum(axis=0) == 16)
    assert np.all(np.count_nonzero(read, axis=0) == 1)
    return tuple(map(int, np.count_nonzero(read, axis=1)))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    source = runpy.run_path(str(SOURCE))
    import numpy as np

    with redirect_stdout(StringIO()):
        signs, words, _ = source["design"](N)
    m, size = len(signs), 1 << N
    assert m == 1742 and np.all(abs(signs) == 1)
    counts = np.bincount(words, minlength=size).astype(np.int64)
    assert counts.sum() == m and np.count_nonzero(counts) == 1736
    denominator = m * size
    gap = size * counts - m
    assert gap.sum() == 0
    # The sum of absolute integer differences bounds every Walsh entry.
    assert 8 * denominator < np.iinfo(np.int64).max
    transformed = source["walsh"](gap)
    assert transformed[0] == 0
    beta = Fraction(int(abs(transformed).max()), denominator)
    whole = Fraction(int(gap[gap > 0].sum()), denominator)
    assert beta == Fraction(7, 67) and whole == Fraction(16167, 16384)
    path = scan(np, transformed, denominator)

    # Build the two ensembles directly, without using words or Walsh sums.
    table = direct(np, [np.roll(signs, -j) for j in range(N)])
    scripts = np.arange(size, dtype=np.int64)
    fair = direct(np, [1 - 2 * ((scripts >> j) & 1) for j in range(N)])
    assert table == (391, 507, 389, 455) and fair == (size // 4,) * 4
    effect = Fraction(table[1] + table[3], m) - Fraction(fair[1] + fair[3], size)
    assert effect == path == Fraction(7, 134)
    print("Direct cell counts for mask", MASK, "in order 00 01 10 11")
    print("Cyclic", *table)
    print("Fair  ", *fair)
    print("Largest sign expectation difference", beta)
    print("Maximum two-path event gap", path)
    print("Direct path-minus event gap", effect)
    print("Whole-script event gap", whole)


if __name__ == "__main__":
    main()

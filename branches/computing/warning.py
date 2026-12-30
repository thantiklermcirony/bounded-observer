"""Exact first-warning event certificate for a synthetic R444 experiment.

Run python -B branches/computing/warning.py with Python 3.11 or later.
All probability calculations use integers and fractions.
"""
from fractions import Fraction
from itertools import product


N = 12
P = (Fraction(15, 16), Fraction(7, 8))
M = 32


def midpoint_cdf(q):
    """Count ties as quiet. The rule is threshold <= survival."""
    return Fraction((M * q + Fraction(1, 2)) // 1, M)


def certificate(n, p, cdf):
    """Find one maximizing word using the lattice of length and ones."""
    assert cdf(Fraction(1)) == 1
    previous_error = [Fraction(0)]
    previous_score = [Fraction(0)]
    choices = []
    powers = [[Fraction(1)], [Fraction(1)]]
    for j in range(1, n + 1):
        for i in (0, 1):
            powers[i].append(powers[i][-1] * p[i])
        errors, scores, row = [], [], []
        for k in range(j + 1):
            q = powers[0][j - k] * powers[1][k]
            e = cdf(q) - q
            # The final bit selects the predecessor. Either is valid on a tie.
            score, bit = max(
                (previous_score[k - i] + abs(previous_error[k - i] - e), i)
                for i in (0, 1) if 0 <= k - i < j
            )
            errors.append(e)
            scores.append(score)
            row.append(bit)
        previous_error, previous_score = errors, scores
        choices.append(row)

    # Include the no-warning outcome once.
    total, k = max((v + abs(previous_error[k]), k)
                   for k, v in enumerate(previous_score))
    reverse_word = []
    for row in reversed(choices):
        bit = row[k]
        reverse_word.append(bit)
        k -= bit
    assert k == 0
    return total / 2, tuple(reversed(reverse_word))


def direct(word):
    """Follow each grid point until it first fails. No rounded CDF here."""
    midpoints = [Fraction(2 * t + 1, 2 * M) for t in range(M)]
    counts = [0] * (len(word) + 1)
    ideal = []
    q = Fraction(1)
    largest = Fraction(0)
    for j, bit in enumerate(word):
        ideal.append(q * (1 - P[bit]))
        q *= P[bit]
        # Surviving points form a sorted prefix, so each is removed at most once.
        while midpoints and midpoints[-1] > q:
            midpoints.pop()
            counts[j] += 1
        largest = max(largest, abs(Fraction(len(midpoints), M) - q))
    counts[-1] = len(midpoints)
    ideal.append(q)
    grid = [Fraction(count, M) for count in counts]
    assert sum(ideal) == sum(grid) == 1
    return ideal, grid, largest


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    # The second survival level on 11 lands exactly on a midpoint.
    assert P[1] ** 2 == Fraction(49, 64)
    assert midpoint_cdf(P[1] ** 2) == direct((1, 1))[1][-1] == Fraction(25, 32)
    assert certificate(N, P, lambda q: q)[0] == 0
    optimum, winner = certificate(N, P, midpoint_cdf)
    best = Fraction(-1)
    largest = Fraction(0)
    winners = []
    tested = 0
    for word in product((0, 1), repeat=N):
        ideal, grid, err = direct(word)
        largest = max(largest, err)
        # Maximize the signed difference over all subsets of flag outcomes.
        gap = sum(y - x for x, y in zip(ideal, grid) if y > x)
        if gap > best:
            best, winners = gap, [word]
        elif gap == best:
            winners.append(word)
        tested += 1
    assert tested == 4096 and winners == [winner]
    assert largest == Fraction(1, 64)
    assert best == optimum == Fraction(121353711433, 1099511627776)
    text = "".join(map(str, winner))
    assert text == "110001111101"

    ideal, grid, _ = direct(winner)
    event = [j for j in range(N + 1) if grid[j] > ideal[j]]
    visits = [j + 1 for j in event]
    assert visits == [3, 5, 7, 9, 10, 12]  # No quiet outcome in this event.
    reference = sum(ideal[j] for j in event)
    observed = sum(grid[j] for j in event)
    assert reference == Fraction(325322887351, 1099511627776)
    assert observed == Fraction(13, 32) and observed - reference == optimum
    print("Words checked directly", tested)
    print("Largest individual survival error", largest)
    print("Unique maximizing word", text)
    print("Accept first warnings at visits", *visits)
    print("Uniform threshold event probability", reference)
    print("Midpoint grid event probability", observed)
    print("Maximum event gap by recurrence", optimum)
    print("Maximum event gap by direct counts", best)


if __name__ == "__main__":
    main()

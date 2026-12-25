"""Optional invitations. Exact population arithmetic on invented tables only.

All contrasts are weighted by bin prevalence. This script never collects
responses, measures a signal, selects an action for a person or sends a cue.
Use Python >= 3.10 with assertions enabled.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def interval(invitation, quiet, total):
    """Both rows are (yes, no, unknown) joint masses on the same scale."""
    if total <= 0 or any(x < 0 for x in (*invitation, *quiet)):
        raise ValueError("Use nonnegative masses and a positive total.")
    if sum(invitation) != sum(quiet) or sum(quiet) > total:
        raise ValueError("Expected the same population bin mass in both conditions.")
    y1, _, m1 = invitation
    y0, _, m0 = quiet
    return F(y1 - y0 - m0, total), F(y1 + m1 - y0, total)


def parts(box):
    """Guaranteed gains of either sign and ambiguous rows (index, a, b)."""
    if any(lo > hi for lo, hi in box):
        raise ValueError("Reversed interval.")
    P = sum(max(0, lo) for lo, hi in box)
    N = sum(max(0, -hi) for lo, hi in box)
    return P, N, [(i, -lo, hi) for i, (lo, hi) in enumerate(box) if lo < 0 < hi]


def floor_gain(box, p):
    """Worst gain of frozen probabilities p, relative to the better coarse rule."""
    if len(box) != len(p) or any(x < 0 or x > 1 for x in p):
        raise ValueError("Supply one probability per bin.")
    return min(sum(x * lo for x, (lo, hi) in zip(p, box)),
               sum((x - 1) * hi for x, (lo, hi) in zip(p, box)))


def best_mixed(box):
    """One maximizer, and its guarantee. At most one nonintegral entry."""
    P, N, amb = parts(box)
    p = [int(lo >= 0) for lo, hi in box]
    left = max(0, P - N + sum(b for i, a, b in amb))
    for i, a, b in sorted(amb, key=lambda row: F(row[1], row[1] + row[2])):
        take = min(a + b, left)
        p[i] = F(take, a + b)
        left -= take
    return tuple(p), floor_gain(box, p)


def best_fixed(box):
    """Best yes/no rule. Exhaustive, intended only for small examples."""
    return max(floor_gain(box, p) for p in product((0, 1), repeat=len(box)))


def known_rates(box):
    """Sharp lower and upper values if the decision maker learns the true rates."""
    P, N, _ = parts(box)
    upper = max(min(sum(hi for (lo, hi), j in zip(box, J) if j),
                    -sum(lo for (lo, hi), j in zip(box, J) if not j))
                for J in product((0, 1), repeat=len(box)))
    return min(P, N), upper


def example():
    rows = [((20, 10, 0), (10, 20, 0)), ((10, 20, 0), (20, 10, 0)),
            ((15, 10, 15), (15, 10, 15))]
    assert all(sum(sum(row[j]) for row in rows) == 100 for j in (0, 1))
    box = [interval(one, zero, 100) for one, zero in rows]
    assert known_rates(box) == (F(1, 10), F(1, 10))
    assert best_fixed(box) == -F(1, 20)
    p, gain = best_mixed(box)
    assert p == (1, 0, F(1, 2)) and gain == F(1, 40)
    print("Invented example. Gains in percentage points before measurement costs.")
    print("Known rates: 10 in every completion. Frozen yes/no: -5. Frozen mixed: 2.5.")
    print("Invitation chances:", " ".join(str(x) for x in p))
    print("Resolved mass (points) | worst yes/no | worst mixed")
    count = 0
    # Allow an arbitrary split of resolved mass in half-point units.
    for s in range(31):
        values = []
        for j in range(2*s + 1):
            smaller = box[:2] + [(F(j-30, 200), F(30-2*s+j, 200))]
            values.append((100 * best_fixed(smaller), 100 * best_mixed(smaller)[1]))
            count += 1
        worst = tuple(map(min, zip(*values)))
        assert worst == (F(s-10, 2), F(s+10, 4))
        if s % 5 == 0:
            print(f"{s:>22} | {float(worst[0]):>12.2f} | {float(worst[1]):>11.2f}")
    print(count, "possible interval refinements checked.")


def verify_reports():
    # Integer completions of unknowns. Population proofs allow divisibility.
    count = 0
    for n in range(1, 9):
        rows = [(yes, n-yes-m, m) for yes in range(n+1) for m in range(n-yes+1)]
        for one, zero in product(rows, repeat=2):
            lo, hi = interval(one, zero, n)
            offsets = {one[0]+s-zero[0]-t for s in range(one[2]+1)
                       for t in range(zero[2]+1)}
            assert offsets == set(range(int(n*lo), int(n*hi)+1))
            assert n*(hi-lo) == one[2]+zero[2]
            count += 1
    print(count, "pairs of response tables through size 8 checked.")


def verify_boxes():
    # Unscaled contrasts in integer units. All boxes here can be rescaled by 1/10.
    intervals = list(combinations_with_replacement(range(-2, 3), 2))
    count = 0
    for size in (1, 2, 3):
        for box in combinations_with_replacement(intervals, size):
            P, N, amb = parts(box)
            W = sum(a+b for i, a, b in amb)
            p, robust = best_mixed(box)
            fixed = best_fixed(box)
            lower, upper = known_rates(box)
            # Grid includes both endpoints and zero whenever it is possible.
            actual = []
            known = []
            for D in product(*(range(lo, hi+1) for lo, hi in box)):
                base = max(0, sum(D))
                actual.append(sum(x*d for x, d in zip(p, D)) - base)
                known.append(sum(max(0, d) for d in D) - base)
            assert min(actual) == robust
            assert (min(known), max(known)) == (lower, upper)
            # An independent upper certificate. Each weighted average of the
            # two safeguards bounds their minimum, even after maximization.
            candidates = [F(0), F(1)] + [F(b, a+b) for i, a, b in amb]
            dual = min(t*P + (1-t)*N - sum(min(t*a, (1-t)*b) for i, a, b in amb)
                       for t in candidates)
            assert dual == robust
            fractions = [i for i, x in enumerate(p) if x not in (0, 1)]
            assert len(fractions) <= 1
            pivot = sum(box[i][1] - box[i][0] for i in fractions)
            assert fixed <= robust <= lower <= upper
            assert robust - fixed <= F(pivot, 4)
            assert lower - robust <= F(W, 4) and lower - fixed <= F(W, 2)
            count += 1
    print(count, "interval boxes checked against grids, deterministic rules and dual bounds.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O.")
    example()
    verify_reports()
    verify_boxes()
    print("PASS. No participant observations.")

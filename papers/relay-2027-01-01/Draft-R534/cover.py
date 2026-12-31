"""Exact finite covers for Cover.md. Python 3.10+ standard library only.

One trial has four target rows x and two possible probes j. A strategy
selects two possible answer strings. Before j it picks one, or declines.
Loss units are 0 on a hit, 1 on a decline and 2 on a miss.
No data files, downloads or numerical optimizers are involved.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, groupby, product

memo = lru_cache(maxsize=None)


def trial_actions():
    # Remove a dominated action at a single row by using an exact match
    # whenever available. Otherwise allow decline or any one-error message.
    out = set()
    for words in combinations(range(4), 2):
        choices = []
        for x in range(4):
            if x in words:
                choices.append([(0, 0)])
                continue
            options = [(1, 1)]
            for word in words:
                d = x ^ word
                if d in (1, 2):
                    options.append((2*(d & 1), 2*(d >> 1)))
            choices.append(options)
        out.update(sum(parts, ()) for parts in product(*choices))
    return sorted(out)


ACTIONS = trial_actions()
FULL = [a for a in ACTIONS if 1 not in a]


def check_actions():
    # Independent enumeration: 16 ordered decoder pairs x 81 writer policies.
    assert len(ACTIONS) == 34 and len(FULL) == 12
    for words in product(range(4), repeat=2):
        for writer in product(range(3), repeat=4):
            action = tuple(1 if writer[x] == 2 else
                           2 * (((x ^ words[writer[x]]) >> j) & 1)
                           for x in range(4) for j in range(2))
            assert any(all(z <= w for z, w in zip(a, action)) for a in ACTIONS)
    # The four constant guesses partition the eight possible failure cells.
    canonical = [tuple(2*int(j == probe and ((x >> j) & 1) != guess)
                       for x in range(4) for j in range(2))
                 for probe, guess in product(range(2), repeat=2)]
    assert all(a in FULL for a in canonical)
    assert all(sum(values) == 2 for values in zip(*canonical))
    assert max(a.count(0) for a in ACTIONS) == 6


@memo
def perfect(t, d):
    """Number of covered banks out of 8**t."""
    if t == 0:
        return int(d > 0)
    b, r = divmod(6*d, 8)
    return (8-r)*perfect(t-1, b) + (r*perfect(t-1, b+1) if r else 0)


def minimum(t):
    d = 1
    for _ in range(t):
        d = (4*d+2)//3
    return d


def balanced_simulation(bank, d):
    # Labels are numbered from zero. After each round all players learn
    # (probe, correct bit). The actual live strategy can infer the correct
    # bit from its own answer on a still-perfect path.
    live = list(range(d))
    for z in bank:
        row, j = divmod(z, 2)
        keep = []
        for rank, label in enumerate(live):
            hidden, guess = divmod(rank % 4, 2)
            sent = (row >> (1-hidden)) & 1
            answer = guess if hidden == j else sent
            if answer == ((row >> j) & 1):
                keep.append(label)
        live = keep
    return bool(live)


def mixed_simulation(bank, d0, d1):
    # A live weight of 2 can afford one decline, a weight of 1 none.
    # Every decoder offers the two strings of parity opposite to assigned p.
    live = [2]*d1 + [1]*d0
    for z in bank:
        row, j = divmod(z, 2)
        updated = []
        offset = 0
        for weight in sorted(live, reverse=True):
            p, risk = divmod(offset % 4, 2)
            offset += weight
            if weight == 2 and row.bit_count() % 2 == p:
                assert risk == 0
                updated.append(1)
                continue
            representation = row if row.bit_count() % 2 != p else row ^ (1 << risk)
            assert representation.bit_count() % 2 == 1-p
            if ((row ^ representation) >> j) & 1 == 0:
                updated.append(weight)
        live = updated
    return bool(live)


def canonical(action):
    # A simultaneous XOR of the two row bits and a possible swap of
    # the axes merely permute the eight equiprobable children.
    return min(tuple(action[2*((x//2 + 2*(x%2) if swap else x) ^ mask) +
                            (j ^ swap)]
                     for x in range(4) for j in range(2))
               for mask in range(4) for swap in range(2))


@memo
def profiles(budgets, allow_declines):
    """All attainable child-budget histograms up to child permutation."""
    # An action declining when its remaining budget is zero is weakly
    # dominated by committing to a message. Fix the first action up to
    # a common relabeling and permute strategy labels of the same budget.
    groups = []
    for b, copies in groupby(budgets):
        count = len(list(copies))
        options = ACTIONS if b and allow_declines else FULL
        shifted = [tuple(b-z for z in a) for a in options]
        if not groups:
            groups.append([(v,) for a, v in zip(options, shifted)
                           if a == canonical(a)])
            count -= 1
        if count:
            groups.append(list(combinations_with_replacement(shifted, count)))
    distinct = set()
    for segments in product(*groups):
        child = tuple(sorted(tuple(sorted(v for v in column if v >= 0))
                             for column in zip(*sum(segments, ()))))
        distinct.add(child)
    return distinct


@memo
def cover(t, budgets, allow_declines=True):
    """Exact numerator of the optimal union of passing banks.

    The input tuple lists each live strategy's remaining loss budget.
    A common public history of earlier rows and probes is allowed.
    """
    if not budgets:
        return 0
    if t == 0 or budgets[-1] >= (t if allow_declines else 2*t):
        return 8**t
    best = 0
    for children in profiles(budgets, allow_declines):
        score = sum(cover(t-1, child, allow_declines) for child in children)
        best = max(best, score)
        if best == 8**t:
            break
    return best


def main():
    check_actions()
    for t in range(1, 5):
        for d in range(1, 9):
            got = sum(balanced_simulation(bank, d)
                      for bank in product(range(8), repeat=t))
            assert got == perfect(t, d)
    print("All 1,296 deterministic one-trial policies dominated by 34 options.")
    print("Balanced construction checked directly for lengths 1..4 and D=1..8.")
    print("Perfect runs. Entries are exact counts out of 8^L.")
    print("L, total, D=1, D=2, D=4, least D covering every bank")
    for t in range(1, 17):
        total = 8**t
        assert perfect(t, 2) == 2*6**t - 4**t
        assert perfect(t, 4) == 4*6**t - 6*4**t + 4*2**t
        d = minimum(t)
        assert perfect(t, d) == total > perfect(t, d-1)
        print(t, total, perfect(t, 1), perfect(t, 2), perfect(t, 4), d)
    for t in range(1, 9):
        for d in range(1, 5):
            assert cover(t, (0,)*d) == perfect(t, d)
            for d1 in range(1, d+1):
                target = perfect(t, d+d1)
                assert cover(t, (0,)*(d-d1) + (1,)*d1) == target
                if t <= 3:
                    got = sum(mixed_simulation(bank, d-d1, d1)
                              for bank in product(range(8), repeat=t))
                    assert target == got
    print("Budget recurrence agrees with perfect and mixed 0/1 decline formulas.")
    print("Allow at most one half-point of loss, i.e. one decline and no miss.")
    print("L, D, covered banks, total banks, fraction, capped union bound")
    for t in (2, 3, 4, 5, 6, 8, 12, 16):
        for d in (1, 2, 4):
            count = cover(t, (1,)*d)
            upper = min(8**t, d*cover(t, (1,)))
            assert perfect(t, d) <= count <= upper
            print(t, d, count, 8**t, Fraction(count, 8**t), Fraction(upper, 8**t))
    print("Allow 2 loss units for D=1. Compare with D=4 perfect.")
    for t in (3, 4, 8):
        print(t, Fraction(cover(t, (2,)), 8**t), Fraction(perfect(t, 4), 8**t))
    assert cover(3, (2,)) < perfect(3,4)
    assert cover(8, (2,)) > perfect(8,4)
    print("Minimum full-cover ratio to pure volume lower bound at L=60:")
    print(float(Fraction(minimum(60)*3**60, 4**60)))


if __name__ == "__main__":
    main()

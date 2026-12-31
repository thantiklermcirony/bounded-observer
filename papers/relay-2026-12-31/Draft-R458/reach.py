"""R458. Chronological scopes of pair gates. Python 3.11, standard library.

Use fixed wires with no added or discarded sites. A path on either incoming
wire at a gate may leave on either outgoing wire. S_i is the set of final
wires reachable from initial wire i. This counts possible influence from
the schedule. Specific gates can have smaller operator supports.

For each final wire y, sum_{i with y in S_i} 2^(1-|S_i|) <= 1.

Proof by pruning. Compute sets backwards from singleton outputs by replacing
both sets at a gate by their union. Call a wire active if its set contains y.
Delete gates joining two active or two inactive wires. Such gates leave all
activity flags unchanged. Retaining the other gates therefore reproduces the
same flags at each step. Deletion can only shrink each set, by monotonicity
of union under inclusion. In the pruned process each retained gate joins an
active wire to an untouched singleton absent from every active set. Indeed
all previously touched wires are active and their sets contain only active
labels. An active set of size k becomes two of size k+1, conserving weight
one in total. The original process has the same active indices with sets
at least as large, proving the bound. Its own weight may increase at a step.

Independent proof. Send one unit of probability from each i separately,
splitting equally at each gate. Pair averaging is doubly stochastic. For a
single initial wire the least positive entry starts at one. Averaging two
positive entries cannot lower the minimum. Averaging a positive entry with
zero adds one reachable site and at worst halves the minimum. Thus y in S_i
receives at least 2^(1-|S_i|). Summing the actual probabilities over i gives
one at y. Either proof also bounds any subset of input wires. At most
2^(L-1) scopes of size <= L can contain y, with equality on doubling trees.
"""

from fractions import Fraction
from itertools import combinations
from random import Random


def merge(sets, i, j):
    """Prepend one pair gate to a suffix described by its reachable sets."""
    result = list(sets)
    result[i] = result[j] = sets[i] | sets[j]
    return tuple(result)


def scopes(n, gates):
    sets = tuple(1 << i for i in range(n))
    for i, j in reversed(gates):
        sets = merge(sets, i, j)
    return sets


def weight(sets, y):
    n = len(sets)
    return Fraction(sum(1 << (n-s.bit_count()) for s in sets if s & (1 << y)),
                    1 << (n-1))


def prune(n, gates, y, original):
    sets = tuple(1 << i for i in range(n))
    bit = 1 << y
    for a, b in reversed(gates):
        if bool(sets[a] & bit) == bool(sets[b] & bit):
            continue
        if sets[b] & bit:
            a, b = b, a
        assert sets[b] == 1 << b and not sets[a] & (1 << b)
        sets = merge(sets, a, b)
    assert all(s & u == s and s & bit == u & bit for s, u in zip(sets, original))
    assert weight(sets, y) == 1


def check_scope(sets):
    """All columns, exact common denominator 2^(n-1)."""
    n = len(sets)
    for y in range(n):
        sizes = sorted(s.bit_count() for s in sets if s & (1 << y))
        assert sizes and sum(1 << (n-k) for k in sizes) <= 1 << (n-1)
        assert all(j <= 1 << (k-1) for j, k in enumerate(sizes, 1))


def exhaustive(n):
    """Explore the finite state graph to closure, including repeated gates."""
    pairs = list(combinations(range(n), 2))
    start = tuple(1 << i for i in range(n))
    seen, pending = {start}, [start]
    while pending:
        state = pending.pop()
        check_scope(state)
        for i, j in pairs:
            new = merge(state, i, j)
            if new not in seen:
                seen.add(new)
                pending.append(new)
    print(f"{n:5d} {len(seen):13d} {len(seen)*len(pairs):15d}")


def forward_check(n, gates):
    """Independent integer path counts, one factor two per gate."""
    sets = scopes(n, gates)
    check_scope(sets)
    denominator = 1 << len(gates)
    columns = [0]*n
    for i in range(n):
        prune(n, gates, i, sets)
        counts = [int(j == i) for j in range(n)]
        for a, b in gates:
            total = counts[a] + counts[b]
            counts = [2*x for x in counts]
            counts[a] = counts[b] = total
        assert sum(counts) == denominator
        assert sets[i] == sum(1 << j for j, x in enumerate(counts) if x)
        for j, x in enumerate(counts):
            if x:
                assert x << (sets[i].bit_count()-1) >= denominator
            columns[j] += x
    assert columns == [denominator]*n
    return sets


def reverse_increase():
    gates = [(1, 2), (0, 1), (1, 2)]
    state = (1, 2, 4)
    values = [weight(state, 0)]
    for i, j in reversed(gates):
        state = merge(state, i, j)
        values.append(weight(state, 0))
    assert values == [1, 1, Fraction(1, 2), Fraction(3, 4)]
    assert state == forward_check(3, gates)
    print("Reverse weight at output 0 for", gates, "is", " -> ".join(map(str, values)))
    print("The last merge copies a larger set over a subset.")


def tree(L):
    # In reverse time, each active wire contacts a distinct untouched wire.
    n = 1 << (L-1)
    reverse = [(i, i + (1 << j)) for j in range(L-1) for i in range(1 << j)]
    gates = reverse[::-1]
    sets = forward_check(n, gates)
    assert all(s.bit_count() == L and s & 1 for s in sets)
    assert weight(sets, 0) == 1
    print(f"{L:3d} {n:8d} {len(gates):8d} {sum(s & 1 for s in sets):11d} {weight(sets, 0)!s}")
    if L == 3:
        assert n > L
        print("Chronological gates", gates, "give four size-three scopes through output 0.")


def main():
    print("Complete reachable-state graphs for arbitrary finite gate sequences")
    print("wires        states     transitions")
    for n in range(1, 6):
        exhaustive(n)
    print()
    reverse_increase()
    rng = Random(458)
    for _ in range(128):
        n = rng.randrange(2, 15)
        gates = [rng.sample(range(n), 2) for _ in range(rng.randrange(201))]
        forward_check(n, gates)
    print("128 seeded schedules agree with pruning and exact forward probabilities.")
    print("\nSaturating trees")
    print("  L    wires    gates   overlap   weight at output 0")
    for L in range(1, 9):
        tree(L)


if __name__ == "__main__":
    main()

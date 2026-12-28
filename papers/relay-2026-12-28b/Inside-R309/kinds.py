"""Exact finite examples for Kinds.md. Standard library only.

Each dictionary is the action of a permutation unitary on the basis of a
single energy shell. Other energy shells can be given the identity.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations


def dark_kind(m):
    """m occupied labels numbered 1 to m. Label zero denotes no packet."""
    g = m*(m-1)
    h = m*g
    gate = {}
    for i in range(1, m+1):
        gate[i, 1] = (1, i)
        for j in range(2, m+1):
            gate[i, j] = (0, (j-2)*m+i)
    for k in range(1, h+1):
        gate[0, k] = (2+(k-1)//m, 1+(k-1)%m) if k <= g else (0, k)
    assert len(gate) == h+m*m
    assert set(gate) == set(gate.values())

    # For a fixed low-body input j, light is independent of the entire
    # incoming quantum state on the m labels. Body outputs are orthogonal.
    for j in range(1, m+1):
        out = [gate[i, j] for i in range(1, m+1)]
        assert len({b for _, b in out}) == m
        assert {l for l, _ in out} == {int(j == 1)}
    ranks = Counter(i for i, _ in gate)
    traffic = Counter((dest[0], src[0]) for src, dest in gate.items())
    prob = lambda i, j: F(traffic[i, j], ranks[j])
    miss = sum(ranks[j]*(1-prob(0, j)) for j in range(1, m+1))
    assert miss == m == ranks[1]
    assert prob(1, 0) == 0
    for j in range(m+1):
        assert prob(0, j) == F(m-1, m)
    # This is two Markov steps WITH uniform redistribution in each sector.
    # It is not the coherent square of the permutation.
    for i in range(m+1):
        target = F(ranks[i], len(gate))
        for j in range(m+1):
            value = sum(prob(i, k)*prob(k, j) for k in range(m+1))
            assert value == target
    print(m, len(gate), prob(0, 1), prob(1, 0), prob(2, 0), F(ranks[1], len(gate)))


def check_short_delays():
    """Exhaust all six-dimensional permutations for several sector sizes."""
    total = 0
    for h, d in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2)]:
        blank = set(range(h))
        kind = set(range(h, h+d))
        for perm in permutations(range(6)):
            rank = sum(perm[x] in blank for x in kind)
            if not rank:
                continue
            total += 1
            out = blank
            for k in range(1, 2+(6-h-d)//rank):
                out = {perm[x] for x in out}
                if not out.isdisjoint(kind):
                    break
            else:
                raise AssertionError("Delay bound violated")
    print("Positive absorption cases checked in dimension six", total)


def cycles(r, L):
    """r independent cycles i -> blank -> L other states -> i."""
    length = L+2
    g = {(a, t): (a, (t+1) % length) for a in range(r) for t in range(length)}
    assert set(g) == set(g.values())
    kind = {(a, 0) for a in range(r)}
    blank = {g[x] for x in kind}
    out = blank
    for lag in range(1, L+2):
        out = {g[x] for x in out}
        assert (out == kind) if lag == L+1 else out.isdisjoint(kind)
    assert len(g) - len(blank) - len(kind) == L*r
    print("Dimension", len(g), "rank", r, "first matching emission", lag)


if __name__ == "__main__":
    print("m shell_dimension absorption dark_emission other_emission two_markov_steps_dark")
    for M in (2, 3, 5, 10, 20):
        dark_kind(M)
    check_short_delays()
    for r0, L0 in ((1, 0), (2, 3), (3, 9), (4, 100)):
        cycles(r0, L0)

"""The very webs of AnyShape.lean: each place has the same number of doors, and a door that leads nowhere else is a wall and leads to itself.
First small webs, reckoned in full. Then large grids with one, two and three ways across, where only the records are counted that come by if all pass each other."""
import itertools
import numpy as np
from check_my_line import rng, op, P
from check_larger import hidden
from check_any_shape import haar, at_places, through_doors, swap_doors


def space(edges, places, k):
    """door (x, j) is the record x * k + j; unused doors are walls"""
    used = [0] * places; pairs = []
    for x, y in edges:
        a = (x, used[x]); used[x] += 1; b = (y, used[y]); used[y] += 1; pairs.append((a[0] * k + a[1], b[0] * k + b[1]))
    assert max(used) <= k
    return pairs


def ball(edges, h):
    near = {0}
    for _ in range(h): near |= {y for e in edges for x, y in (e, e[::-1]) if x in near}
    return near


def grid(ways, h):
    """records in the ball of a grid, and those that come by when all go straight on"""
    near = [p for p in itertools.product(range(-h, h + 1), repeat=ways) if sum(map(abs, p)) <= h]; seen = set()
    for way in range(ways):
        for sign in (1, -1):
            for t in range(-h, h + 1): seen.add((tuple(t * sign if j == way else 0 for j in range(ways)), way, sign))
    return len(near), len(near) * 2 * ways, len(seen)


if __name__ == "__main__":
    for name, edges, places, k, h in (("a row between walls", [(0, 1), (1, 2), (2, 3)], 4, 2, 1), ("the same, longer note", [(0, 1), (1, 2), (2, 3)], 4, 2, 2), ("a round of five", [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], 5, 2, 1), ("a triangle, three doors each", [(0, 1), (1, 2), (2, 0)], 3, 3, 1),
                                     ("two places, four doors each", [(0, 1), (0, 1)], 2, 4, 1), ("three places, two doors to one", [(0, 1), (0, 1), (1, 2)], 3, 3, 1), ("a fork, three doors each", [(0, 1), (0, 2)], 3, 3, 1)):
        pairs = space(edges, places, k); n = places * k; spots = [list(range(x * k, x * k + k)) for x in range(places)]; near = ball(edges, h); outside = (places - len(near)) * k
        for what, g in (("anything", lambda: haar(2 ** k)), ("the same everywhere", None), ("passing by", lambda: swap_doors(k, 1))):
            one = haar(2 ** k); U = through_doors(pairs, n) @ at_places([one if g is None else g() for _ in range(places)], spots, n)
            here = [op(P[a], s, n) for s in spots[0] for a in (1, 3)]; gens = list(here); F = np.eye(2 ** n, dtype=complex)
            for t in range(h): F = U @ F; gens += [F @ m @ F.conj().T for m in here] + [F.conj().T @ m @ F for m in here]
            far = max([np.abs(q @ op(p, s, n) - op(p, s, n) @ q).max() for q in gens for x in range(places) if x not in near for s in spots[x] for p in P[1:3]] + [0])
            print("%-31s %2d records, %d outside, %-20s hidden %5d, outside alone %5d, reach beyond %.0e" % (name, n, outside, what, hidden(gens), 4 ** outside - 1, far), flush=True)
    for ways in (1, 2, 3):
        for h in (1, 3, 10): print("grid with %d way(s) across, note of %2d ticks: %5d places and %5d records in the ball, %4d come by (%.1f %%)" % ((ways, 2 * h + 1) + grid(ways, h) + (100 * grid(ways, h)[2] / grid(ways, h)[1],)))
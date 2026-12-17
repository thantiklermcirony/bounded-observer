"""Places with doors, in any shape. In each tick all records at a place meet, and anything may happen there; then each record steps through its door to the place behind it.
The looker asks all records at their own place, at the ticks -h, ..., h. Claim: they ask about the places at most h steps away, and in almost every web all that is there."""
import numpy as np
from check_my_line import rng, op, P
from check_larger import hidden


def haar(k): q, r = np.linalg.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))); return q * (np.diag(r) / abs(np.diag(r)))


def at_places(gates, spots, n):
    U = np.eye(2 ** n, dtype=complex)
    for g, s in zip(gates, spots):
        k = len(s); T = np.moveaxis(U.reshape([2] * n + [-1]), s, range(k)); sh = T.shape; U = np.moveaxis((g @ T.reshape(2 ** k, -1)).reshape(sh), range(k), s).reshape(2 ** n, 2 ** n)
    return U


def through_doors(pairs, n):
    move = list(range(n))
    for a, b in pairs: move[a], move[b] = b, a
    return np.eye(2 ** n).reshape([2] * n + [-1]).transpose(move + [n]).reshape(2 ** n, 2 ** n)


def shape(edges, places):
    """the records of each place, one for each of its doors, and which doors lead to each other"""
    spots = [[] for _ in range(places)]; pairs = []; n = 0
    for x, y in edges: spots[x].append(n); spots[y].append(n + 1); pairs.append((n, n + 1)); n += 2
    return spots, pairs, n


def swap_doors(k, turn):
    """the records only change doors: the first goes where the second was, and so on"""
    m = np.zeros((2 ** k, 2 ** k))
    for i in range(2 ** k): b = [(i >> j) & 1 for j in range(k)]; m[sum(b[(j + turn) % k] << j for j in range(k)), i] = 1
    return m


def away(edges, places, h):
    near = {0}
    for _ in range(h): near |= {y for e in edges for x, y in (e, e[::-1]) if x in near}
    return near


SHAPES = {"three ways, each two long": ([(0, 1), (0, 2), (0, 3)], 4, 1), "three ways, one of them longer": ([(0, 1), (0, 2), (0, 3), (1, 4)], 5, 1), "four ways and a far place": ([(0, 1), (0, 2), (0, 3), (0, 4), (1, 5)], 6, 1),
          "four ways, all far places seen": ([(0, 1), (0, 2), (0, 3), (1, 4)], 5, 2), "a triangle with a tail": ([(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)], 5, 1), "two places with three doors between them": ([(0, 1), (0, 1), (0, 1), (1, 2)], 3, 1), "all four joined to all, less one": ([(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)], 4, 1)}
if __name__ == "__main__":
    for name, (edges, places, h) in SHAPES.items():
        spots, pairs, n = shape(edges, places); near = away(edges, places, h); here = [op(P[a], s, n) for s in spots[0] for a in (1, 3)]; outside = sum(len(spots[x]) for x in range(places) if x not in near)
        for what, g in (("anything", lambda k: haar(2 ** k)), ("doors changed only", lambda k: swap_doors(k, 1))):
            U = through_doors(pairs, n) @ at_places([g(len(s)) for s in spots], spots, n); gens = list(here); F = np.eye(2 ** n, dtype=complex)
            for t in range(h): F = U @ F; gens += [F @ m @ F.conj().T for m in here] + [F.conj().T @ m @ F for m in here]
            far = max([np.abs(q @ op(p, s, n) - op(p, s, n) @ q).max() for q in gens for x in range(places) if x not in near for s in spots[x] for p in P[1:3]] + [0])
            print("%-40s %2d records, %d outside, %-18s hidden %6d, outside alone there would be %d. Reach beyond %.0e" % (name, n, outside, what, hidden(gens), 4 ** outside - 1, far), flush=True)
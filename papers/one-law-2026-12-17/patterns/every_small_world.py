"""A census of every small world.

A world is: a few things that can be done, a rule for doing one after the other, and an account that says what each loop leaves.
Staying put leaves 1, 2 or 3, and every other loop a whole number from minus that to plus that. This script lists all of them, names not counted, and asks each one whether it obeys the one law:

    nothing is ever less than nothing, however many alike travellers go.

It asks in two ways.
  1. It sends crowds of one, two, three and four alike travellers and looks for a total below zero.
  2. It asks for the three old rules: loops have no start, one traveller is never below zero, and the signed sum of one
     traveller too many is always zero. Those are the rules of quantum records (`rules_iff_quantum`).
The theorem `one_law_iff_quantum` says that both ways must pick out the same worlds. One single world that came out differently
would show that the theorem, or this script, is wrong.

Then it looks for the smallest world that obeys the law and in which it matters what is done first, as far as loops can tell. And
it checks, for every world that obeys the law, that no two yes-or-no questions quarrel. The theorem `no_quarrel_among_few` says
that they cannot, as long as there are only finitely many things to do.

Run:  python every_small_world.py [largest number of things, 4 or 5]        (4: seconds, 5: a few minutes)
"""
import itertools
import math
import sys
import time
from collections import Counter

import numpy as np

TOL = 1e-7
BIGGEST = 3                                                         # staying put leaves 1, 2 or 3


# ---------------------------------------------------------------- all ways of doing one thing after another
def monoids(n, echo=None):
    """all ways to join n things, thing 0 being 'stay put'; one for each pattern, names not counted.
    With an echo given, only those in which the echo turns the order round and 'out, back, out' is 'out'."""
    if n == 1:
        return [((0,),)]
    T = [[j if i == 0 else i if j == 0 else -1 for j in range(n)] for i in range(n)]
    cells = [(i, j) for i in range(1, n) for j in range(1, n)]
    found = set()
    names = [(0,) + p for p in itertools.permutations(range(1, n))]
    if echo:
        names = [p for p in names if all(p[echo[i]] == echo[p[i]] for i in range(n))]

    def fits():
        for a in range(1, n):
            Ta = T[a]
            for b in range(1, n):
                ab = Ta[b]
                if ab < 0:
                    continue
                for c in range(1, n):
                    bc = T[b][c]
                    if bc >= 0:
                        l, r = T[ab][c], Ta[bc]
                        if l >= 0 and r >= 0 and l != r:
                            return False
            if echo:
                out = Ta[echo[a]]
                if out >= 0 and T[out][a] >= 0 and T[out][a] != a:
                    return False
        return True

    def least():
        best = None
        for p in names:
            q = [0] * n
            for i, x in enumerate(p):
                q[x] = i
            t = tuple(tuple(p[T[q[i]][q[j]]] for j in range(n)) for i in range(n))
            if best is None or t < best:
                best = t
        return best

    def go(k):
        while k < len(cells) and T[cells[k][0]][cells[k][1]] >= 0:
            k += 1
        if k == len(cells):
            found.add(least())
            return
        i, j = cells[k]
        for v in range(n):
            T[i][j] = v
            other = (echo[j], echo[i]) if echo else (i, j)
            if echo and other != (i, j):
                T[other[0]][other[1]] = echo[v]
            elif echo and echo[v] != v:                             # the cell is its own echo, so its entry must be too
                T[i][j] = -1
                continue
            if fits():
                go(k + 1)
            T[i][j] = T[other[0]][other[1]] = -1

    go(0)
    return sorted(found)


def echoes(T):
    "all ways to give each thing an echo: twice is nothing, staying put echoes itself, and the order turns round"
    n, out = len(T), []
    for p in itertools.permutations(range(1, n)):
        e = (0,) + p
        if all(e[e[i]] == i for i in range(n)) and all(e[T[i][j]] == T[e[j]][e[i]] for i in range(n) for j in range(n)):
            out.append(e)
    return out


# ---------------------------------------------------------------- crowds
def crowd_loops(T, e, k):
    """For each exchange of k travellers: which loops are left if they go out by way b, change places, and come home by the echo
    of way a. `a` and `b` run over everything that k travellers can do."""
    n = len(T)
    T, e = np.array(T), np.array(e)
    ways = np.array(list(itertools.product(range(n), repeat=k)))
    out = []
    for t in itertools.permutations(range(k)):
        sign = (-1) ** sum(t[i] > t[j] for i in range(k) for j in range(i + 1, k))
        part = [T[e[ways[:, t[i]]][:, None], ways[:, i][None]] for i in range(k)]
        seen, loops = set(), []
        for i in range(k):
            if i not in seen:
                j, v = i, 0
                while j not in seen:
                    seen.add(j)
                    v = T[part[j], v]                               # what is done later stands to the left
                    j = t[j]
                loops.append(v)
        out.append((sign, loops))
    return out


def crowd_is_fine(loops, w):
    "the total of a crowd, for every mixture of ways against its own echo: never below zero?"
    K = sum(s * math.prod(w[l] for l in L) for s, L in loops)
    if not np.allclose(K, K.T, atol=1e-9):
        return False
    return np.linalg.eigvalsh(K)[0] > -TOL * max(1.0, abs(K).max())


def joined(T, W, a):
    "the signed sum over all ways in which the travellers can be joined into loops"
    if not a:
        return 1
    x, rest = a[0], a[1:]
    return W[x] * joined(T, W, rest) - sum(joined(T, W, rest[:j] + (T[rest[j]][x],) + rest[j + 1:]) for j in range(len(rest)))


def old_rules(T, e, W):
    n = len(T)
    if any(W[T[i][j]] != W[T[j][i]] for i in range(n) for j in range(n)):
        return False
    if np.linalg.eigvalsh(np.array([[W[T[e[i]][j]] for j in range(n)] for i in range(n)], float))[0] < -TOL:
        return False
    return all(joined(T, W, a) == 0 for a in itertools.product(range(n), repeat=W[0] + 1))


def accounts(n):
    for N in range(1, BIGGEST + 1):
        yield from ((N,) + r for r in itertools.product(range(-N, N + 1), repeat=n - 1))


def told_apart(T, W, i, j):
    "can any loop tell thing i from thing j?"
    return any(W[T[i][b]] != W[T[j][b]] for b in range(len(T)))


def order_matters(T, W):
    n = len(T)
    return any(told_apart(T, W, T[i][j], T[j][i]) for i in range(n) for j in range(i))


def quarrel(T, e, W):
    "does it matter which of two yes-or-no questions is asked first? a question is a way e with: out, then its echo, is e"
    q = [i for i in range(len(T)) if T[e[i]][i] == i]
    return any(told_apart(T, W, T[i][j], T[j][i]) for i in q for j in q)


def look(T, c, wholes):
    "ask every account of one way of joining"
    n = len(T)
    Ws = np.array(list(accounts(n)), float)
    Tn = np.array(T)
    A = Ws[:, Tn]                                                   # the table: what is left if first j is done and then i
    rank = np.linalg.matrix_rank
    moves = rank(np.concatenate([A, A.transpose(0, 2, 1)], 2)) == rank(A)
    c["worlds"] += len(Ws)
    c["the cut can be moved round the loop"] += int(moves.sum())
    one, whole = np.zeros(len(Ws), bool), np.zeros(len(Ws), bool)
    for e in echoes(T):
        en = np.array(e)
        G = Ws[:, Tn[en]]
        mirror = np.abs(G - G.transpose(0, 2, 1)).max((1, 2)) < 1e-9
        ok = mirror & (np.linalg.eigvalsh((G + G.transpose(0, 2, 1)) / 2)[:, 0] > -TOL)
        one |= ok
        loops = {}
        for i in np.flatnonzero(ok):
            w, N, caught = Ws[i], int(Ws[i][0]), 0
            for k in range(2, N + 2):
                if k not in loops:
                    loops[k] = crowd_loops(T, e, k)
                if not crowd_is_fine(loops[k], w):
                    caught = k
                    break
            c["passes alone, caught by a crowd of %d" % caught if caught else "never caught"] += 1
            if old_rules(T, e, tuple(int(v) for v in w)) != (caught == 0):
                c["THE TWO TESTS DIFFER"] += 1
                print("   DIFFERENT:", T, e, w)
            if not caught:
                whole[i] = True
                wholes.append((n, T, e, tuple(int(v) for v in w)))
    c["one traveller is never below zero"] += int(one.sum())
    c["no crowd is ever below zero: a whole"] += int(whole.sum())
    for i in np.flatnonzero(whole):
        W = tuple(int(v) for v in Ws[i])
        c["... and in it, order matters"] += order_matters(T, W)
        c["... and in it, two questions quarrel"] += any(quarrel(T, e, W) for e in echoes(T))


ORDER = ["ways to join", "worlds", "the cut can be moved round the loop", "one traveller is never below zero",
         "no crowd is ever below zero: a whole", "... and in it, order matters", "... and in it, two questions quarrel", "passes alone, caught by a crowd of 2",
         "passes alone, caught by a crowd of 3", "passes alone, caught by a crowd of 4", "THE TWO TESTS DIFFER"]


def out_and_back():
    "six things: stay, stop, out, back, out-and-back, back-and-out"
    unit = {(i, j): np.array([[(a, b) == (i, j) for b in (0, 1)] for a in (0, 1)], int) for i in (0, 1) for j in (0, 1)}
    things = [np.eye(2, dtype=int), np.zeros((2, 2), int), unit[1, 0], unit[0, 1], unit[0, 0], unit[1, 1]]
    at = lambda M: next(i for i, x in enumerate(things) if (x == M).all())
    return tuple(tuple(at(a @ b) for b in things) for a in things), tuple(at(a.T) for a in things)


def two_by_hand(T, e, W, g, s):
    """two journeys of two travellers: both stay at home, taken s times, less: one goes by g, the other comes back by its echo, and
    they finish in each other's places"""
    n, journeys = len(T), ((1, (0, 1), (0, 0), s), (1, (1, 0), (g, e[g]), -1))
    total = 0
    for _, s1, a1, c1 in journeys:
        for _, s2, a2, c2 in journeys:
            inv = [s1.index(t) for t in range(2)]
            go = [s2[inv[t]] for t in range(2)]
            x = [T[e[a1[inv[t]]]][a2[inv[t]]] for t in range(2)]
            total += c1 * c2 * (W[x[0]] * W[x[1]] if go == [0, 1] else W[T[x[1]][x[0]]])
    return total


def main(top=4):
    grand, wholes = Counter(), []
    for n in range(1, top + 1):
        t0, c = time.time(), Counter()
        Ms = monoids(n)
        c["ways to join"] = len(Ms)
        for T in Ms:
            look(T, c, wholes)
        print("worlds with %d thing%s to do   (%.0f s)" % (n, "s" * (n > 1), time.time() - t0))
        for k in ORDER:
            print("   %-42s %8d" % (k, c[k]))
        grand.update(c)
    print("\nall together")
    for k in ORDER:
        print("   %-42s %8d" % (k, grand[k]))
    assert grand["THE TWO TESTS DIFFER"] == grand["... and in it, two questions quarrel"] == 0, "a theorem, or this script, is wrong"

    print("\nhow large a crowd is needed: one question with two alike answers, so each has half of the whole")
    T, e = ((0, 1), (1, 0)), (0, 1)
    for N in (1, 3, 5):
        first = next(k for k in range(1, 6) if not crowd_is_fine(crowd_loops(T, e, k), np.array((N, 0), float)))
        print("   share %.1f: the first crowd that comes out below zero has %d travellers" % (N / 2, first))

    print("\nwhere does order begin to matter?  worlds with an echo in which 'out, back, out' is 'out':")
    for n in range(1, 7):
        t0, every = time.time(), set()
        for pairs in range((n - 1) // 2 + 1):
            e = list(range(n))
            for q in range(pairs):
                e[2 * q + 1], e[2 * q + 2] = 2 * q + 2, 2 * q + 1
            for T in monoids(n, tuple(e)):
                once = [i for i in range(n) if T[i][i] == i]
                if all(T[e[i]][e[j]] == e[T[j][i]] for i in range(n) for j in range(n)) and \
                        all(T[T[i][e[i]]][i] == i for i in range(n)) and all(T[i][j] == T[j][i] for i in once for j in once):
                    every.add((T, tuple(e)))
        free = [w for w in every if all(w[0][i][j] == w[0][j][i] for i in range(n) for j in range(n))]
        print("   %d things: %3d such worlds, order matters in %d   (%.0f s)" % (n, len(every), len(every) - len(free), time.time() - t0))
        if len(every) > len(free):
            for T, e in sorted(every - set(free)):
                kinds = Counter("is its own echo" if e[i] == i else "has another echo" for i in range(n))
                twice = sum(T[i][i] == i for i in range(n))
                print("      ", "the six ways to change the places of three things" if twice == 1 else
                      "stay, stop, out, back, out-and-back, back-and-out", "|", dict(kinds), "| doing it twice is doing it once for", twice)

    print("\nthe second of these, 'out and back', asked for all its accounts:")
    T, e = out_and_back()
    c, w = Counter(), []
    look(T, c, w)
    for k in ORDER[1:]:
        print("   %-42s %8d" % (k, c[k]))
    for _, _, e2, W in w:
        if e2 == e and W[1] == 0 and W[0] == 2 and order_matters(T, W):
            print("    the smallest whole of this kind: staying leaves %d, stopping %d, out %d, back %d, out-and-back %d, back-and-out %d" % W)
    parts = [W for W in accounts(6) if W[1] == 0 and W[2] == W[3] == 0 and W[4] > 0 and W[5] > 0 and W[4] != W[5] and W[4] + W[5] == W[0]]
    for W in parts:
        ok = np.linalg.eigvalsh(np.array([[W[T[e[i]][j]] for j in range(6)] for i in range(6)], float))[0] > -TOL
        print("    a part of this kind: out-and-back leaves %d, back-and-out leaves %d; alone never below zero: %s; arrow log(%d/%d) = %.3f"
              % (W[4], W[5], bool(ok), W[4], W[5], math.log(W[4] / W[5])))
        first = next(k for k in range(1, 5) if not crowd_is_fine(crowd_loops(T, e, k), np.array(W, float)))
        print("        taken for the whole, it is found out by a crowd of %d" % first)

    print("\ntwo travellers are enough, if staying put counts as one (`two_are_enough`):")
    stay, stop, out, back, p_, q_ = range(6)
    for p in (1 / 2, 2 / 3, 3 / 4, 9 / 10):
        W = np.array((1, 0, 0, 0, p, 1 - p))
        one = two_by_hand(T, e, W, out, p)
        other = two_by_hand(T, e, W, back, 1 - p)
        print("    out and back leaves %.3f, back and out %.3f: the two counts are %+.4f and %+.4f, together %+.4f = -(p - q)^2"
              % (p, 1 - p, one, other, one + other))
        assert abs(one + other + (2 * p - 1) ** 2) < 1e-12
    return grand


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 4)

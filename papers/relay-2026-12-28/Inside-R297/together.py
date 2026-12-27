"""R297. One finite energy-preserving interaction for all offered modes.

Exact counts, a direct small Hamiltonian check, serial-order comparisons
and an exchange-symmetry obstruction. See Together.md for the assumptions.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import acos, comb, factorial, prod, sqrt

import numpy as np


COSTS = (1, 1, 3, 3, 5, 5)
ROOM = tuple(round(2**(10*(m/14)**2)) for m in range(15))


def words(costs):
    return list(product((0, 1), repeat=len(costs)))


def charge(costs, word):
    return sum(a*n for a, n in zip(costs, word))


def law(room, costs, mass):
    counts = {word: room[mass-charge(costs, word)]
              for word in words(costs) if charge(costs, word) <= mass}
    Z = sum(counts.values())
    return Z, {word: F(n, Z) for word, n in counts.items()}


def serial(room, costs, mass, order, complete=False):
    # The 'complete' rule includes the entire menu still unread.
    cache = {}

    def count(r, future):
        if r < 0:
            return 0
        if not complete or not future:
            return room[r]
        key = r, future
        if key not in cache:
            cache[key] = count(r, future[1:])+count(r-costs[future[0]], future[1:])
        return cache[key]

    out = {}
    for word in words(costs):
        if charge(costs, word) > mass:
            continue
        p = F(1)
        r = mass
        for j, i in enumerate(order):
            a, tail = costs[i], order[j+1:]
            x, y = count(r, tail), count(r-a, tail)
            p *= F(y if word[i] else x, x+y)
            r -= a*word[i]
        out[word] = p
    assert sum(out.values()) == 1
    return out


def rectangles(room, costs, mass):
    for i, j in combinations(range(len(costs)), 2):
        rest = [a for k, a in enumerate(costs) if k not in (i, j)]
        a, b = costs[i], costs[j]
        for state in words(rest):
            r = mass-charge(rest, state)
            if r >= max(a, b):
                both = room[r-a-b] if r >= a+b else 0
                if room[r]*both != room[r-a]*room[r-b]:
                    return False
    return True


def order_tests():
    menus = [(1, 1), (1, 2), (1, 1, 2), (1, 2, 3)]
    total = 0
    for room in product((1, 2, 3), repeat=4):
        for costs in menus:
            _, simultaneous = law(room, costs, 3)
            orders = list(permutations(range(len(costs))))
            seq = [serial(room, costs, 3, order) for order in orders]
            same = all(p == seq[0] for p in seq)
            assert same == rectangles(room, costs, 3)
            assert same == all(p == simultaneous for p in seq)
            for order in orders:
                assert serial(room, costs, 3, order, True) == simultaneous
            total += 1
    print(total, "integer menus passed the serial-order and completion tests.")


def rotation(room, costs, mass):
    # Coordinates are a word and one of the residual body's basis labels.
    Z, p = law(room, costs, mass)
    labels = [word for word in p for _ in range(room[mass-charge(costs, word)])]
    vacuum = np.array([not any(w) for w in labels])
    assert len(labels) == Z and vacuum.sum() == room[mass]
    start = vacuum.astype(float)/sqrt(room[mass])
    H = np.zeros((Z, Z), complex)
    if Z > room[mass]:
        bright = (~vacuum).astype(float)/sqrt(Z-room[mass])
        angle = acos(sqrt(room[mass]/Z))
        H = 1j*angle*(np.outer(bright, start)-np.outer(start, bright))
    values, V = np.linalg.eigh(H)
    assert abs(np.ptp(values)-2*acos(sqrt(room[mass]/Z))) < 1e-12
    U = (V*np.exp(-1j*values))@V.conj().T
    assert np.max(abs(U.conj().T@U-np.eye(Z))) < 1e-12
    out = U@start
    assert np.max(abs(out-1/sqrt(Z))) < 1e-12
    offset = 0
    for word, chance in p.items():
        d = room[mass-charge(costs, word)]
        residual = out[offset:offset+d]
        assert abs(np.vdot(residual, residual)-float(chance)) < 1e-12
        assert np.max(abs(residual/sqrt(float(chance))-1/sqrt(d))) < 1e-12
        offset += d
    # Equal-energy binary tensor factors exchange, with no fermionic sign.
    for i, j in combinations(range(len(costs)), 2):
        if costs[i] == costs[j]:
            def swap(w):
                v = list(w)
                v[i], v[j] = v[j], v[i]
                return tuple(v)
            locations = defaultdict(list)
            for k, w in enumerate(labels):
                locations[w].append(k)
            perm = [k for w in p for k in locations[swap(w)]]
            assert np.max(abs(U[np.ix_(perm, perm)]-U)) < 1e-12


def exchange():
    # Physical swaps of fermionic doublets, with signs on double occupation.
    signs = list(product((1, -1), repeat=3))
    patterns = defaultdict(list)
    for n in product(range(3), repeat=3):
        e = charge((1, 3, 5), n)
        if e <= 14:
            patterns[e].append(n)

    def covers(character, n):
        return all(x == 1 or c == (1 if x == 0 else -1)
                   for c, x in zip(character, n))

    minimum = {}
    for e, states in sorted(patterns.items()):
        minimum[e] = next(size for size in range(1, len(signs)+1)
                          if any(all(any(covers(c, n) for c in chars) for n in states)
                                 for chars in combinations(signs, size)))
    short = [e for e in minimum if minimum[e] > ROOM[14-e]]
    assert short == [11, 12, 13] and all(minimum[e] == 2 for e in short)
    print("Fermionic swap symmetry needs extra capacity at emitted energies", short)
    print("Minimum character counts at energies 0 through 14:",
          *(minimum[e] for e in range(15)))


def profile():
    # Exact nearest-integer check by raising the rounding bounds to 196.
    for m, d in enumerate(ROOM):
        assert (2*d-1)**196 < 2**(196+10*m*m) < (2*d+1)**196
    Z, p = law(ROOM, COSTS, 14)
    vacuum = (0,)*6
    assert Z == 2464 and p[vacuum] == F(32, 77)
    assert sum(p.values()) == 1
    sums = Counter()
    for word, chance in p.items():
        n = tuple(sum(word[j:j+2]) for j in (0, 2, 4))
        sums[n] += chance
        for i, bit in enumerate(word):
            if bit:
                off = word[:i]+(0,)+word[i+1:]
                r = 14-charge(COSTS, off)
                assert chance/p[off] == F(ROOM[r-COSTS[i]], ROOM[r])
    for n, chance in sums.items():
        e = charge((1, 3, 5), n)
        assert chance == F(prod(comb(2, k) for k in n)*ROOM[14-e], Z)
    p0 = prod(F(ROOM[14], ROOM[14]+ROOM[14-a]) for a in COSTS)
    assert p0 > p[vacuum]
    print("Initial room", ROOM[14], "total shell", Z, "affordable words", len(p))
    print("Simultaneous vacuum", p[vacuum], "serial vacuum", p0)
    print("Every serial-order mixture has total variation error at least %.9f"
          % float(p0-p[vacuum]))
    threshold = (p0+p[vacuum])/2
    exponent = 12000*(p0-p[vacuum])**2
    assert sum(exponent**j/factorial(j) for j in range(30)) > 1000
    print("24000 starts. Choose together for at most", int(24000*threshold),
          "vacua. Each directional error is below 0.001.")
    for name, table in [("together", p), ("light first", serial(ROOM, COSTS, 14, range(6))),
                        ("heavy first", serial(ROOM, COSTS, 14, range(5, -1, -1)))]:
        mean = sum(charge(COSTS, w)*v for w, v in table.items())
        assert table[vacuum] == (p[vacuum] if name == "together" else p0)
        print("%-12s mean emitted grains %.9f   vacuum %.9f"
              % (name, float(mean), float(table[vacuum])))
    for order in (tuple(range(6)), tuple(reversed(range(6))), (3, 5, 0, 2, 1, 4)):
        assert serial(ROOM, COSTS, 14, order, True) == p


if __name__ == "__main__":
    for M in range(7):
        rotation((1, 1, 2, 2, 3, 4, 5), (1, 1, 3, 3), M)
    print("Seven complete finite shell rotations verified, including the vacuum-only case.")
    order_tests()
    profile()
    exchange()

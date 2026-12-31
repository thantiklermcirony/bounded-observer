"""R526. Finite flag compatibility, ticket witnesses and operator checks.
Run with Python 3.10+ and numpy, without -O. No random numbers or data.
"""
from fractions import Fraction
from itertools import product
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
J = (1, 2, 4, 8, 16, 20)
T = ((1, 1), (2, 2), (4, 4), (8, 8), (16, 4))
XY = tuple(product(range(2), repeat=2))
LOSE = {xy: tuple((a, b) for a, b in XY if (a ^ b) != xy[0]*xy[1])
        for xy in XY}
L = tuple((xy, ab, 2-xy[0]) for xy in XY for ab in LOSE[xy])
FLAGS = tuple(dict(zip(J, bits)) for bits in product(range(2), repeat=6))
POS = {j: sum(f[j] << n for n, f in enumerate(FLAGS)) for j in J}


def bits(values):
    return sum(int(v) << i for i, v in enumerate(values))


def lost(plan):
    return bits((plan[xy[0]], plan[2+xy[1]]) == ab for xy, ab, j in L)


def triple_masks():
    """For each set of possible six-bit records, retain smallest loss."""
    options = []
    for i, k in T:
        allowed = []
        for mask in range(8):
            def feasible(f):
                desired = bits((f[i], f[k], 1-f[i+k]))
                return any((desired ^ label) & mask == 0 for label in (1, 2, 4))
            allowed.append(bits(feasible(f) for f in FLAGS))
        options.append(allowed)
    result = {}
    for masks in product(range(8), repeat=5):
        support = (1 << len(FLAGS)) - 1
        for allowed, mask in zip(options, masks):
            support &= allowed[mask]
        if all(support & pos for pos in POS.values()):
            cost = 15 - sum(m.bit_count() for m in masks)
            result[support] = min(result.get(support, 16), cost)
    return result


def game_masks(patterns):
    """Full chains only. Each broken chain costs at least one link."""
    allowed = [0] * 256
    for n, f in enumerate(FLAGS):
        desired = bits(f[j] for xy, ab, j in L)
        possible = patterns if f[20] else {0}
        for mask in range(256):
            if any((p ^ desired) & mask == 0 for p in possible):
                allowed[mask] |= 1 << n
    return allowed


def search():
    tri = triple_masks()
    assert min(tri.values()) == 5
    assert all(not (s & POS[1] & ~POS[2]) for s, c in tri.items() if c == 5)
    plans = {lost(p) for p in product(range(2), repeat=4)}
    assert {p.bit_count() for p in plans} == {1, 3}
    central = {sum(d << (2*i) for i, d in enumerate(ds))
               for ds in product(range(3), repeat=4)}
    single = {p for p in plans if p.bit_count() == 1}
    any_game, local, one = map(game_masks, (central, plans, single))
    print("Searched 32768 triple masks and 256 full-chain masks.")
    print("Calibration flags upper bound:", 23-min(tri.values()), "of 23")
    for label, table, expected in (("central", any_game, 9),
                                   ("local", local, 10), ("local one-loss", one, 12)):
        best = 31
        for m, allowed in enumerate(table):
            for s, c in tri.items():
                if not all(s & allowed & pos for pos in POS.values()):
                    continue
                drop = c + 8 - m.bit_count()
                best = min(drop, best)
                if table is local and drop <= 11:
                    # On a whole positive E1 or E2, every enabled local
                    # plan must be a three-loss plan on a valid start.
                    assert any(not (s & one[m] & POS[j]) for j in (1, 2))
        assert best == expected
        print(label, "upper bound:", 31-best, "of 31")


def tickets():
    for mode, keep, score in (("central", 22, Fraction(17, 20)),
                             ("local", 21, Fraction(29, 40)),
                             ("local one-loss", 19, Fraction(3, 4))):
        counts = np.zeros(31, dtype=int)
        win = 0
        histogram = {xy: [0]*4 for xy in XY}
        for t in range(20):
            eq = []
            for i, k in T:
                eq.extend((True, (i <= t < i+k) == (t < k), True))
            for xy in XY:
                x, y = xy
                j = 2-x
                if mode == "central":
                    if t < 2*j:
                        pair = LOSE[xy][t//j]
                    else:
                        pair = [ab for ab in XY if ab not in LOSE[xy]][(t-2*j)//(8+x)]
                else:
                    p = (1, 1, 1, 1)
                    if t < 2:
                        p = (0, 0, 1, 0) if t == 0 and mode == "local" else (0, 1, 1, 0)
                    pair = p[x], p[2+y]
                histogram[xy][XY.index(pair)] += 1
                win += int(pair not in LOSE[xy])
                for ab in LOSE[xy]:
                    eq.extend((True, (pair == ab) == (t < j)))
            counts += eq
        if mode == "central":
            assert tuple(histogram.values()) == ([8, 2, 2, 8], [8, 2, 2, 8],
                                                 [9, 1, 1, 9], [1, 9, 9, 1])
        assert sum(counts == 20) == keep and Fraction(win, 80) == score
        print(mode + " ticket witness:", keep, "of 31, score", score)


def operators():
    def check(u, v):
        np.testing.assert_allclose(u, v, rtol=0, atol=2e-14)

    I = np.eye(4)
    phi = np.array([1., 0, 0, 1])/np.sqrt(2)
    H = np.outer(phi, phi)
    C = lambda i: I - H + np.sqrt((20-i)/20)*H
    recorded = []
    a = 0
    for b in J:
        click = np.sqrt((b-a)/(20-a))*H
        wait = I - H + np.sqrt((20-b)/(20-a))*H
        check(click.T@click + wait.T@wait, I)
        check(click@C(a), np.sqrt((b-a)/20)*H)
        check(wait@C(a), C(b))
        recorded.append(click@C(a))
        check(sum(np.kron(k, k) for k in recorded), (b/20)*np.kron(H, H))
        a = b

    X = np.array([[0., 1], [1, 0]])
    Z = np.diag([1., -1])
    for (x, y), (a, b), j in L:
        A = (Z, X)[x]
        B = (3*Z+(-1)**y*4*X)/5
        P = np.kron(np.eye(2)+(-1)**a*A, np.eye(2)+(-1)**b*B)/4
        target = P@phi / np.sqrt(j/20)
        v = phi - target
        U = I - 2*np.outer(v, v)/(v@v)
        check(U.T@U, I)
        check(U@(np.sqrt(j/20)*H), P@H)
        psi = (phi+I[:, 1])/np.sqrt(2)
        rho = np.outer(psi, psi)
        difference = C(j)@(rho-H@rho@H-(I-H)@rho@(I-H))@C(j)
        check(np.abs(np.linalg.eigvalsh(difference)).sum()/2, np.sqrt(1-j/20)/2)
    print("All six first-click stages, eight loss rotations and coherence witnesses passed.")


if __name__ == "__main__":
    search()
    tickets()
    operators()

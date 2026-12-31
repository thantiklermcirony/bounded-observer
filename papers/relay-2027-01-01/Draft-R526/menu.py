"""Coherent R526 menu with pairwise basis rotations. No input files."""
from collections import Counter, defaultdict
from itertools import product
from math import pi, sqrt
import numpy as np

I = np.eye(4)
Z, X = np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])
h = (I[0] + I[3])/sqrt(2)
H = np.outer(h, h)
N = I-H
bits = tuple(product(range(2), repeat=2))


def check(flag):
    if not flag:
        raise ArithmeticError("menu check failed")


def same(a, b):
    check(np.allclose(a, b, atol=1e-11, rtol=0))


def game(x, y, a, b, swapped):
    z, t = (4, 3) if swapped else (3, 4)
    pa = (np.eye(2) + (-1)**a*(Z, X)[x])/2
    pb = (np.eye(2) + (-1)**b*(z*Z + (-1)**y*t*X)/5)/2
    return np.kron(pa, pb) @ H


def ref(j):
    return f"R{j}", sqrt(j/20)*H


def comp(j):
    return f"C{j}", N + sqrt(1-j/20)*H


def menu(swapped):
    groups, names, scores, maps = [], [], [], []
    kinds = Counter()
    rows = 0

    def add(kind, n, entries):
        nonlocal rows
        same(sum(k.T @ k for _, k, _ in entries), I)
        kinds[kind] += 1
        rows += n
        for _ in range(n):
            for mark, k, score in entries:
                names.append(mark)
                groups.append(kind)
                scores.append(score)
                maps.append(k)

    for x, y in bits:
        entries = [(*comp(20), 0)]
        for a, b in bits:
            lose = int((a ^ b) != (x & y))
            mark = f"J{x}{y}{a}{b}"
            k = game(x, y, a, b, swapped)
            j = (1 if x ^ swapped else 2) if lose else (9 if x ^ swapped else 8)
            same(k.T @ k, j*H/20)
            entries.append((mark, k, lose))
            if lose:
                fixed = game(x, y, a, b, False)
                add("L", 5, [(mark, fixed, -1), (*comp(2-x), -1)])
        add("G", 5, entries)
    for j, n in zip((1, 2, 4, 8, 16, 20), (20, 30, 15, 6, 3, 3)):
        add("B", n, [(*ref(j), int(j != 20)), (*comp(j), 1)])
    for i, k, n in ((1, 1, 10), (2, 2, 15), (4, 4, 6), (8, 8, 3), (16, 4, 3)):
        add("T", n, [(*ref(i), -1), (*ref(k), -1), (*comp(i+k), -1)])
    check(kinds == Counter(G=4, L=8, B=6, T=5) and rows == 174)
    check(Counter(scores) == Counter({1: 191, -1: 191, 0: 63}))
    check(Counter(groups) == Counter(G=100, L=80, B=154, T=111))
    maps = np.array(maps)
    same(np.einsum("ijk,ijl->kl", maps, maps), 174*I)
    return np.array(groups), names, np.array(scores), maps


def pairing(names, scores, maps):
    plus, minus = defaultdict(list), defaultdict(list)
    for idx, (name, sign) in enumerate(zip(names, scores)):
        if sign:
            (plus if sign == 1 else minus)[name].append(idx)
    counts = {name: len(indices) for name, indices in plus.items()}
    check(counts == {name: len(indices) for name, indices in minus.items()})
    check(len(counts) == 19)
    p, m = np.array([(a, b) for k in sorted(plus) for a, b in zip(plus[k], minus[k])]).T
    swap = np.arange(len(names))
    swap[p], swap[m] = m, p
    check(np.array_equal(swap[swap], np.arange(len(names))))
    check(np.array_equal(swap == np.arange(len(names)), scores == 0))
    same(scores[swap], -scores)
    same(maps[swap], maps)
    print("Positive and negative multiplicities per named mark")
    print(" ".join(f"{k}={counts[k]}" for k in sorted(counts)))
    return p, m


def chain(s, c, d, n):
    # Nonzero pair overlaps are real and nonnegative in these menus.
    check(n % 2 == 0)
    angles = np.broadcast_to(np.linspace(0, pi/2, n+1), (len(s), n+1)).copy()
    mid = (c > 0) & (d > 0)
    step = np.arccosh(s[mid]/(2*c[mid]))
    logs = step[:, None] * (np.arange(1, n)-n/2)
    angles[mid, 1:-1] = np.arctan(np.exp(np.clip(logs, -700, 700)))
    angles[c == 0, 1:] = pi/2
    left, right = angles[:, :-1], angles[:, 1:]
    x = np.cos(left)*np.sin(right)
    y = np.sin(left)*np.cos(right)
    cost = s[:, None]*(x-y)**2 + 2*(s-2*c)[:, None]*x*y
    lower = d[:, None]*(np.sin(right)**2-np.sin(left)**2)
    check(np.all(cost >= lower-1e-13))
    same(cost[mid, 1:-1], lower[mid, 1:-1])
    return float(cost.sum())


def evaluate(kind, maps, groups, scores, p, m, q):
    psi = sqrt(q)*h + 1j*sqrt(1-q)*I[1]
    # Store only the nonzero diagonal label blocks |ii> of the state.
    state = maps @ psi / sqrt(174)
    masses = np.sum(abs(state)**2, axis=1)
    same(masses.sum(), 1)
    score = scores @ masses
    same(score, 0)
    game_loss = (groups == "G") & (scores == 1)
    win = 1-masses[game_loss].sum()*174/(20*q)
    same(win, 17/20)
    u, v = state[p], state[m]
    if kind == "tagged":
        # Orthogonal per-label tags reduce to a two-tag subspace per pair.
        u, v = np.pad(u, ((0, 0), (0, 4))), np.pad(v, ((0, 0), (4, 0)))
    s = masses[p]+masses[m]
    c = np.sum(u.conj()*v, axis=1)
    same(c.imag, 0)
    check(np.min(c.real) >= -1e-13)
    c = abs(c)
    equal = np.linalg.norm(u-v, axis=1) < 1e-14
    c[equal] = s[equal]/2
    d = np.sqrt(np.maximum(0, (s-2*c)*(s+2*c)))
    uu = u[:, :, None]*u[:, None, :].conj()
    vv = v[:, :, None]*v[:, None, :].conj()
    same(d, abs(np.linalg.eigvalsh(uu-vv)).sum(axis=1))
    tv = abs(masses[p]-masses[m]).sum()
    same(masses[p].sum()+masses[m].sum(), 154/174)
    if kind == "ideal":
        same(d.sum(), 0)
    elif kind == "swapped":
        check(np.sum(~equal) == 40)
        same(s[~equal], 15*q/(100*174))
        same(c[~equal], 7*q/(100*174))
        same(d.sum(), 2*sqrt(29)*q/(5*174))
        same(tv, 2*q/174)
        check(d.sum() > tv)
    else:
        same(d.sum(), s.sum())
        same(tv, 0)
    edges = [chain(s, c, d, n) for n in (8, 128, 1024)]
    check(edges[0]+1e-12 >= edges[1] >= edges[2]-1e-12 >= d.sum()-2e-12)
    print(f"{q:.2f} {kind:7s} {win:.6f} {abs(score):.6f} {tv:.9f} {d.sum():.9f} "
          + " ".join(f"{v:.9f}" for v in edges))


if __name__ == "__main__":
    groups, names, scores, ideal = menu(False)
    groups2, names2, scores2, control = menu(True)
    same(scores, scores2)
    check(names == names2 and np.array_equal(groups, groups2))
    same(ideal[groups != "G"], control[groups != "G"])
    print("23 menus, 174 rows, 445 labels, 191 swaps, 63 fixed labels")
    p, m = pairing(names, scores, ideal)
    print("q    case    win      |score|  TV          infimum     edges=8     edges=128   edges=1024")
    for q in (0.25, 1.0):
        for kind in ("ideal", "swapped", "tagged"):
            evaluate(kind, control if kind == "swapped" else ideal, groups, scores, p, m, q)
    print("PASS. Synthetic matrix checks only.")

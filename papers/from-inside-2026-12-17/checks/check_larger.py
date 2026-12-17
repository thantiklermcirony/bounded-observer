"""A ball within a larger web. A round of N places with two records each; the looker asks at the place 0, at the ticks -h, ..., h.
Claim: whatever happens at the meetings, the questions never leave the places -h, ..., h. And in almost every web they make up all that can be asked there.
Then just the records outside stay hidden: 4 ^ (2 N - 2 (2 h + 1)) - 1 things."""
import numpy as np, sys
import check_my_line as c
from check_my_line import rng, op, P, PASS, meet, haar


def line(U, mine, h):
    out = list(mine); F = np.eye(len(U), dtype=complex)
    for t in range(h): F = U @ F; out += [F @ m @ F.conj().T for m in mine] + [F.conj().T @ m @ F for m in mine]
    return out


def hidden(gens):
    """as how_many_hidden in check_my_line.py, for questions that are given"""
    keep = c.meet; n = len(gens[0])
    mix = lambda: sum(rng.normal() * g for g in gens)
    def rich(): a, b, d = mix(), mix(), mix(); x = a @ b @ d + a @ d + 1j * (b @ d @ a); x = x @ x + a; return x + x.conj().T
    X, Y = rich(), rich(); e, v = np.linalg.eigh(X); lev = np.concatenate([[0], np.cumsum(np.diff(e) > 1e-8 * (e[-1] - e[0]))]); Z = abs(v.conj().T @ Y @ v); m = lev[-1] + 1
    B = np.zeros((m, m)); np.maximum.at(B, (lev[:, None], lev[None]), Z); B = B > 1e-7 * Z.max(); size = np.bincount(lev); left = set(range(m)); total = 0
    while left:
        todo = [left.pop()]; mult = size[todo[0]]
        while todo:
            for j in np.nonzero(B[todo.pop()])[0]:
                if j in left: left.remove(j); todo.append(j)
        total += mult ** 2
    return int(total) - 1


def out_of_ball(gens, N, h):
    """how far any question fails to commute with the records outside"""
    n = 2 * N; places = [x for x in range(N) if min(x, N - x) > h]
    return max([np.abs(g @ op(p, s, n) - op(p, s, n) @ g).max() for g in gens for x in places for s in (2 * x, 2 * x + 1) for p in P[1:3]] + [0])


def near_light(x, l):
    h = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); e, v = np.linalg.eigh(h + h.conj().T); return (v * np.exp(.3j * e)) @ v.conj().T @ PASS


if __name__ == "__main__":
    for N, h, tries in ((2, 1, 4), (3, 1, 4), (4, 1, 4), (5, 1, 2)):
        n = 2 * N; here = [op(P[a], s, n) for s in (0, 1) for a in (1, 3)]; inside = min(N, 2 * h + 1); want = 4 ** (2 * N - 2 * inside) - 1
        for what, g in (("light", lambda x, l: PASS), ("nearly light", near_light), ("anything at each meeting", lambda x, l: haar(4)), ("nothing at any meeting", lambda x, l: np.eye(4))):
            got, far = set(), 0
            for _ in range(1 if what in ("light", "nothing at any meeting") else tries): q = line(meet(N, g), here, h); got.add(hidden(q)); far = max(far, out_of_ball(q, N, h))
            print("round of %d, ticks -%d to %d, %-26s hidden %s, outside alone there would be %d. Reach beyond the ball %.0e" % (N, h, h, what, sorted(got), want, far), flush=True)
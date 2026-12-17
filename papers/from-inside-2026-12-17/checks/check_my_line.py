"""What can be asked on my own line during a note, against what can be asked in the whole ball. Small webs of smallest records in a row.
The looker is one place (or two records at one place). Each tick turns neighbours together. All that is asked at the looker's place, at all ticks of the note,
makes an algebra. Its size is compared with the size of everything on the places that were reached. usage: check_my_line.py"""
import numpy as np, itertools
rng = np.random.default_rng(5); P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def op(m, at, n):
    out = np.eye(1)
    for j in range(n): out = np.kron(out, m if j == at else P[0])
    return out


def haar(k): q, r = np.linalg.qr(rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k))); return q * (np.diag(r) / abs(np.diag(r)))


def two(g, j, n): return np.kron(np.kron(np.eye(2 ** j), g), np.eye(2 ** (n - j - 2)))


def reached(gens, n):
    """the places on which any of them does something"""
    return [j for j in range(n) if any(np.linalg.norm(g @ op(p, j, n) - op(p, j, n) @ g) > 1e-9 for g in gens for p in P[1:3])]


def hidden(gens, n, places):
    """how many independent things on these places commute with all that is asked: 1 means only the trivial one, so nothing is hidden (then, in a finite room, all can be asked)"""
    basis = []
    for c in itertools.product(range(4), repeat=len(places)):
        out = np.eye(1); it = dict(zip(places, c))
        for j in range(n): out = np.kron(out, P[it.get(j, 0)])
        basis.append(out)
    G = np.zeros((len(basis),) * 2, complex)
    for g in gens:
        C = np.array([(g @ b - b @ g).ravel() for b in basis]); G += C @ C.conj().T
    v = np.linalg.eigvalsh(G); return int((v < 1e-9 * max(1, v.max())).sum())


def note(U, mine, n, k):
    gens = []; V = np.eye(2 ** n, dtype=complex)
    for t in range(k + 1):
        gens += [V @ m @ V.conj().T for m in mine] + ([V.conj().T @ m @ V for m in mine] if t else []); V = U @ V
    return gens


def row(label, make, n, at, k, tries, mine=None):
    out = []
    for _ in range(tries):
        U = make(n); g = note(U, mine or [op(P[1], at, n), op(P[3], at, n)], n, k); r = reached(g, n); out.append((len(r), hidden(g, n, r)))
    print("%-58s places reached %s, independent hidden things %s" % (label, sorted({a for a, _ in out}), sorted({b - 1 for _, b in out})))


def brick(n, g=None):
    U = np.eye(2 ** n, dtype=complex)
    for s in (0, 1):
        for j in range(s, n - 1, 2): U = two(haar(4) if g is None else g(j), j, n) @ U
    return U


def mirrored(n):
    """the same links to the left and to the right of the middle place: a link and its mirror image"""
    S = np.eye(4)[[0, 2, 1, 3]]; m = n // 2; U = np.eye(2 ** n, dtype=complex)
    for i in range(m):  # links at the same distance, one after the other from the middle out; those on both sides commute, or are made to
        if i == 0:
            h = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); h = h + h.conj().T; H = two(h, m, n) + two(S @ h @ S, m - 1, n); e, v = np.linalg.eigh(H); U = (v * np.exp(1j * e)) @ v.conj().T @ U
        else: g = haar(4); U = two(g, m + i, n) @ two(S @ g @ S, m - 1 - i, n) @ U
    return U


zz = lambda j: np.diag(np.exp(1j * rng.uniform(.3, 1.2) * np.array([1, -1, -1, 1])))
# The web of meetings of Meetings.lean, built anew: a round of N places, at each a record on its way right (spot 2x) and one on its way left (spot 2x + 1).
PASS = np.eye(4)[[0, 2, 1, 3]]


def apart(g, i, j, n):
    """a meeting of the records at the spots i and j"""
    T = np.moveaxis(np.eye(2 ** n, dtype=complex).reshape([2] * n + [-1]), [i, j], [0, 1]); s = T.shape
    return np.moveaxis((g @ T.reshape(4, -1)).reshape(s), [0, 1], [i, j]).reshape(2 ** n, 2 ** n)


def meet(N, g):
    U = np.eye(2 ** (2 * N), dtype=complex)
    for x in range(N): U = apart(g(x, 0), 2 * x, 2 * x + 1, 2 * N) @ U
    for x in range(N): U = apart(g(x, 1), 2 * x + 1, (2 * x + 2) % (2 * N), 2 * N) @ U
    return U


def how_many_hidden(U, mine, k):
    """a random mixture of all that I can ask: its levels tell what stays hidden. Levels that always come m at a time hide m * m things, and blocks that never mix hide one each."""
    n = len(U); gens = []; V = np.eye(n, dtype=complex)
    for t in range(k + 1): gens += [V @ m @ V.conj().T for m in mine]; V = U @ V
    mix = lambda: sum(rng.normal() * g for g in gens)
    def rich():
        a, b, c = mix(), mix(), mix(); x = a @ b @ c + a @ c + 1j * (b @ c @ a); x = x @ x + a; return x + x.conj().T
    X, Y = rich(), rich(); e, v = np.linalg.eigh(X); gap = np.diff(e) > 1e-7 * (e[-1] - e[0]); lev = np.concatenate([[0], np.cumsum(gap)]); Z = abs(v.conj().T @ Y @ v); m = lev[-1] + 1
    B = np.zeros((m, m)); np.maximum.at(B, (lev[:, None], lev[None]), Z); B = B > 1e-7 * Z.max(); size = np.bincount(lev); left = set(range(m)); total = 0
    while left:
        todo = [left.pop()]; mult = size[todo[0]]
        while todo:
            for j in np.nonzero(B[todo.pop()])[0]:
                if j in left: left.remove(j); todo.append(j)
        total += mult ** 2
    return int(total) - 1


if __name__ == "__main__":
    row("any links, looker in the middle, 1 tick each way", brick, 5, 2, 1, 12)
    row("any links, looker at one end, 1 tick each way", brick, 5, 0, 1, 12)
    row("any links, looker at one end, 2 ticks each way", brick, 5, 0, 2, 8)
    row("links that only compare (one kind of question)", lambda n: brick(n, zz), 5, 2, 2, 6)
    row("left and right alike, looker in the middle, 1 tick", mirrored, 3, 1, 1, 8)
    row("left and right alike, looker in the middle, 4 ticks", mirrored, 3, 1, 4, 8)
    row("left and right alike, looker in the middle, 5 places", mirrored, 5, 2, 3, 4)
    print()
    for N in (2, 3, 4):
        n = 2 * N; here = [op(P[a], s, n) for s in (0, 1) for a in (1, 3)]; twin = [here[0] + here[2], here[1] + here[3], here[0] @ here[2], here[1] @ here[3], here[0] @ here[3] + here[2] @ here[1]]; t = 3 if N < 4 else 1
        show = lambda what, f: print("round of %d, %-52s hidden things %s" % (N, what, sorted({f() for _ in range(t)})))
        show("light, %d ticks" % N, lambda: how_many_hidden(meet(N, lambda x, l: PASS), here, N - 1))
        if N > 2: show("light, %d ticks: the note is too short" % (N - 1), lambda: how_many_hidden(meet(N, lambda x, l: PASS), here, N - 2))
        show("any meetings, %d ticks" % N, lambda: how_many_hidden(meet(N, lambda x, l: haar(4)), here, N - 1))
        show("nothing happens at any meeting", lambda: how_many_hidden(meet(N, lambda x, l: np.eye(4)), here, N - 1))
        show("light, looker alike on both sides, %d ticks" % (3 * N), lambda: how_many_hidden(meet(N, lambda x, l: PASS), twin, 3 * N))
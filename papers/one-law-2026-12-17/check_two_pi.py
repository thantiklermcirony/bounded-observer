"""Where does 2 pi come from, if nobody may draw a circle?  python check_two_pi.py [file for the figure]

A chain at rest is asked. It is given as a table of zeros and ones: who is whose neighbour. As many travellers sit on it as make it rest
lowest, one for every two places. No circle goes in, no temperature and no pi. Cut the chain. The side that is left has a clock of its own, made of
nothing but how unsure the cut leaves it. How many links does this clock pass in one unit of its own time?

Part 1 asks at the distance x from the cut. The answer should be 2 pi x (formal/InsideKernel/Bets.lean, why_two_pi), and in a finite room nearly so.
Part 2 cuts a ball out of a ring. At the distance r from its middle the answer should be 2 pi (1 - r^2) / 2, if its radius is 1.
Part 3 takes two cuts, one inside the other, and takes one clock off the other. A plain step should be left, the same everywhere.

The links to farther places count too. All numbers are carried with up to 264 digits, because the clock hangs on chances as small as one in
10^114. Needs numpy. Takes half a minute."""
import json, math, sys
from decimal import Decimal as D, getcontext
import numpy as np


def table(places, ring=False):
    "who is whose neighbour: a row for every odd place, a column for every even one"
    n = places // 2; B = np.array([[D(int(a == b or a == b + 1)) for b in range(n)] for a in range(n)], dtype=object)
    if ring: B[0, n - 1] += 1
    return B


def undo(X):
    n = len(X); E = np.array([[D(int(i == j)) for j in range(n)] for i in range(n)], dtype=object); X = np.hstack([X, E])
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(X[r, c])); X[[c, p]] = X[[p, c]]; X[c] = X[c] / X[c, c]
        for r in range(n):
            if r != c and X[r, c] != 0: X[r] = X[r] - X[r, c] * X[c]
    return X[:, n:]


def at_rest(B):
    "what two places share when the chain rests: the turn that is hidden in the table. Half of X, half of X undone, again and again"
    X = B.copy()
    while True:
        Y = (X + undo(X).T) / 2
        if max(abs(v) for v in (Y - X).ravel()) < D(10) ** (12 - getcontext().prec): return Y
        X = Y


def own_clock(M):
    "the clock of the part: artanh of what its places share. Turn columns in pairs until they are strangers (Jacobi's way)"
    W, V = M.copy(), np.array([[D(int(i == j)) for j in range(len(M))] for i in range(len(M))], dtype=object); tiny = D(10) ** (20 - getcontext().prec); busy = True
    while busy:
        busy = False
        for p in range(len(M) - 1):
            for q in range(p + 1, len(M)):
                a, b, g = W[:, p].dot(W[:, p]), W[:, q].dot(W[:, q]), W[:, p].dot(W[:, q])
                if abs(g) < tiny: continue
                busy = True; z = (b - a) / (2 * g); t = (1 if z >= 0 else -1) / (abs(z) + (1 + z * z).sqrt()); c = 1 / (1 + t * t).sqrt(); s = c * t
                for X in (W, V): X[:, p], X[:, q] = c * X[:, p] - s * X[:, q], s * X[:, p] + c * X[:, q]
    size = [W[:, k].dot(W[:, k]).sqrt() for k in range(len(M))]; art = [((1 + s) / (1 - s)).ln() / 2 for s in size]
    return (W * np.array([a / s for a, s in zip(art, size)], dtype=object)).dot(V.T).astype(float)


def speeds(T):
    """Links passed in one unit of the own time, at every link of the part. The ripple that this chain carries makes a quarter turn from one place to
    the next. So links to the third, seventh ... neighbour count backwards."""
    n = 2 * len(T); out = []
    for m in range(1, n):
        v = 0.
        for r in range(1, n, 2):
            i, j = m - (r - 1) // 2, m + (r + 1) // 2
            if i < 1 or j > n: break
            a, b = (i, j) if i % 2 else (j, i); v += 4 * r * (-1) ** ((r - 1) // 2) * T[(a - 1) // 2, b // 2 - 1]
        out.append(v)
    return out


def part(U, size): return speeds(own_clock(U[:size // 2, :size // 2]))


digits = lambda size: int(3.4 * size) + 60
if __name__ == "__main__":
    two_pi = 2 * math.pi; data = {}
    print("1. One cut. The speed of the own clock at the distance x, divided by x. Foretold: %.4f" % two_pi); last = None
    for places in (20, 40, 80, 120):
        getcontext().prec = digits(places // 2); U = at_rest(table(places)); v = part(U, places // 2)[::-1]
        short = two_pi - v[0]; print("   a room of %3d places: next to the cut %.4f, two links off %.4f, three %.4f, four %.4f. Short by %.4f%s" % (places, v[0], v[1] / 2, v[2] / 3, v[3] / 4, short, "" if last is None else ", %.1f times less than before" % (last / short))); last = short
        if places == 80: data["near"] = v; U80 = U
    assert 0 < short < 6e-4

    print("2. A ball of 20 places, cut out of a ring. Its clock at the distance r from the middle, against 2 pi (1 - r^2) / 2")
    for places in (42, 82, 162):
        getcontext().prec = digits(20); v = part(at_rest(table(places, ring=True)), 20); r = [(m - 10) / 10 for m in range(1, 20)]; w = [x / 10 for x in v]; best = [two_pi * (1 - q * q) / 2 for q in r]
        print("   a ring of %3d places: in the middle %.4f, half way out %.4f, at the last link %.4f. Foretold %.4f, %.4f, %.4f. Off by at most %.1f%%" % (places, w[9], w[14], w[18], best[9], best[14], best[18], 100 * max(abs(a / b - 1) for a, b in zip(w, best))))
    data["ball"] = [r, w]; assert max(abs(a / b - 1) for a, b in zip(w, best)) < .03
    space = [2 * places * math.sin(math.pi * m / places) * math.sin(math.pi * (20 - m) / places) / math.sin(math.pi * 20 / places) / 10 for m in range(1, 20)]
    print("   Reckoned for a room of just this size instead of an endless one, the rest of the gap closes: off by at most %.2f%%" % (100 * max(abs(a / b - 1) for a, b in zip(w, space)))); assert max(abs(a / b - 1) for a, b in zip(w, space)) < 2e-3

    print("3. Two cuts in a room of 80 places, one 4 links further in. One clock taken off the other, at the distance x from the inner cut")
    getcontext().prec = digits(40); inner = part(U80, 36)[::-1]; outer = data["near"]; left = [outer[x + 4] - inner[x] for x in range(30)]
    print("   " + ", ".join("%.2f" % left[x - 1] for x in (1, 2, 4, 8, 16, 24)) + "   for x = 1, 2, 4, 8, 16, 24. Foretold: 4 times 2 pi, which is %.2f" % (4 * two_pi))
    print("   Meanwhile each clock alone goes from %.1f to %.1f and from %.1f to %.1f" % (inner[0], inner[23], outer[4], outer[27])); data["inner"] = inner; data["left"] = left
    assert max(abs(v / (4 * two_pi) - 1) for v in left) < .08
    if len(sys.argv) > 1: json.dump(data, open(sys.argv[1], "w"))

"""More ways than two. The looker is one record in the middle, with several arms of records round it. In each tick the looker meets the first record of each arm in turn,
and then the neighbours along each arm meet. What can be asked at the looker alone, at the ticks -h, ..., h, against all that can be asked of the records reached."""
import numpy as np
from check_my_line import rng, op, P, haar, apart, PASS, reached
from check_larger import line, hidden


def star(arms, long, g):
    n = 1 + arms * long; spot = lambda a, j: 1 + a * long + j; U = np.eye(2 ** n, dtype=complex)
    for a in range(arms): U = apart(g(), 0, spot(a, 0), n) @ U
    for a in range(arms):
        for j in range(long - 1): U = apart(g(), spot(a, j), spot(a, j + 1), n) @ U
    return U, n


if __name__ == "__main__":
    one = haar(4)
    for arms, long, h in ((2, 2, 1), (3, 1, 1), (3, 2, 1), (3, 2, 2), (4, 2, 1), (4, 2, 2), (6, 1, 1)):
        for what, g, tries in (("anything at each meeting", lambda: haar(4), 3), ("the same at every meeting", lambda: one, 1), ("all pass each other", lambda: PASS, 1)):
            got = set()
            for _ in range(tries):
                U, n = star(arms, long, g); q = line(U, [op(P[1], 0, n), op(P[3], 0, n)], h); r = reached(q, n); got.add((len(r), hidden(q) + 1 - 4 ** (n - len(r))))
            print("%d arms of %d, ticks -%d to %d, %-26s" % (arms, long, h, h, what), "; ".join("reached %d of %d, hidden among them %d" % (a, n, b) for a, b in sorted(got)), flush=True)
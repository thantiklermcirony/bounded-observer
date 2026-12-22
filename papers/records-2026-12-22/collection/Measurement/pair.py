"""Equilibrium sharing of fixed total charge between two identical copies.

Conditional on (Q,Q) or either ordering of (Q-j,Q+j), estimate the
probability of unequal sharing. This reconstructs static probabilities
from the single-ring data. No exchange dynamics are simulated.
"""
from functools import lru_cache
import numpy as np
from analyze import read, tasks, offsets
from predict import level
from finite import arb, energy


def sharing(row, j, cut=slice(None)):
    Q = row[0][4]
    a, b, c = [sum(dict(block).get(q, 0) for block in row[2][cut])
               for q in (Q-j, Q, Q+j)]
    assert min(a, b, c) > 0
    return 2*a*c/(b*b+2*a*c), min(a, b, c)


@lru_cache(None)
def total(Q, M, xi, modified):
    if Q % 2:
        return level(Q, M, xi, modified)
    L = arb(M)/arb(str(xi))
    return Q*energy(Q, L, "modified" if modified else "reference")


def forecast(Q, M, xi, T, j, modified):
    # Energies here are total ring energies in units of the rest mass.
    lo, mid, hi = [total(q, M, xi, modified) for q in (Q-j, Q, Q+j)]
    probability = 2/(2+((lo+hi-2*mid)*T/arb(str(xi))).exp())
    value = format(float(probability.mid()), ".6f")
    assert abs(probability-arb(value)) < arb("0.000002")
    return value


def rows():
    for path, design, n in [("streams.txt", tasks(), 6), ("offsets.txt", offsets(), 3)]:
        stream = read(path, design)
        for i in range(0, len(stream), n):
            group = stream[i:i+n]
            M, T, F, xi, Q, bias = group[0][0][:6]
            assert len(group) == n and all(r[0][:6] == group[0][0][:6] for r in group)
            for j in (1, 2):
                estimates, counts = zip(*(sharing(r, j) for r in group))
                p = np.array(estimates)
                halves = [np.mean([sharing(r, j, cut)[0] for r in group])
                          for cut in (slice(2), slice(2, None))]
                values = [p.mean(), p.std(ddof=1)/np.sqrt(n), *halves, p.min(), p.max()]
                pred = [forecast(Q, M, xi, T, j, b) for b in (False, True)]
                yield (M, T, Q, bias, n, j, *(format(x, ".6f") for x in values),
                       min(counts), *pred)


if __name__ == "__main__":
    print("M T Q bias runs j unequal se first second min max min_count reference modified")
    for row in rows():
        print(*row, flush=True)

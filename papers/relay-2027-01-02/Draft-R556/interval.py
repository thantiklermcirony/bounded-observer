"""Integer check for all 0.45 <= m <= 0.55 at n=48 and W=5.1.

Oriented counts from pair.py are diagonally similar to the symmetric graph.
With D_ii the number (one or two) of ordered gap pairs in class i, and
A_ji counting directed moves from i to j, A_ji D_ii = A_ij D_jj.
Thus D^(-1/2) A D^(1/2) has entries sqrt(A_ij A_ji). Both move types use
the same D, so polynomial diagonal entries are independent of this change.

For u=20m, the scaled directed matrix is X=(20 A + u B)/102, A hops,
B makes. Calculate the diagonal polynomial of 102^48 T_48(X) exactly.
Returning to a start of size at most 36 requires at least 50 moves to visit
size 61, so these entries agree with the unbounded graph.
"""
from collections import defaultdict
from math import comb
from pair import Ring, destinations, require


DEGREE, SCALE = 48, 102
DENOM = SCALE ** DEGREE


def diagonal_poly(start, graph):
    """Coefficient k at state s in SCALE^n T_n(X) |start> has key (s,k)."""
    previous, current = {}, {(start, 0): 1}
    for n in range(DEGREE):
        following = defaultdict(int)
        for (state, k), a in current.items():
            for j, row in enumerate(graph[state]):
                factor = a * (1 if j else 20) * (1 if n == 0 else 2)
                for target, count in row.items():
                    following[target, k + j] += count * factor
        for key, a in previous.items():
            following[key] -= SCALE ** 2 * a
        previous, current = current, following
    p = [current[start, k] for k in range(DEGREE + 1)]
    require(not any(p[1::2]), "odd number of changes in a closed walk")
    return p


def derivative_range(poly):
    # P(9+x) = sum_j c_j x^j / DENOM, for 0 <= x <= 2.
    c = [sum(poly[i] * comb(i, j) * 9**(i-j)
             for i in range(j, DEGREE + 1)) for j in range(DEGREE + 1)]
    # Bound the derivative termwise, keeping the constant term exactly.
    lo = c[1] + sum(min(c[j], 0) * j * 2**(j-1) for j in range(2, DEGREE + 1))
    hi = c[1] + sum(max(c[j], 0) * j * 2**(j-1) for j in range(2, DEGREE + 1))
    return lo, hi


def check():
    ring = Ring(60)
    graph = {s: destinations(*s, ring.cap) for s in ring.gaps}
    def orbit(s):
        return 1 if s[0] == s[1] else 2
    for s, rows in graph.items():
        for j, row in enumerate(rows):
            for t, a in row.items():
                require(a * orbit(s) == graph[t][j][s] * orbit(t), "similarity")
    p = diagonal_poly((1, 34), graph)
    q = diagonal_poly((1, 35), graph)
    delta = [a - b for a, b in zip(p, q)]
    lo, hi = derivative_range(delta)
    require(-10 * DENOM < 1000 * lo <= 1000 * hi < -7 * DENOM, "slope")
    minimum = sum(a * 11**k for k, a in enumerate(delta))
    maximum = sum(a * 9**k for k, a in enumerate(delta))
    require(773763 * DENOM < 10**6 * minimum < 10**6 * maximum < 791270 * DENOM,
            "contrast range")
    require(derivative_range(p)[0] > 0 and derivative_range(q)[0] > 0,
            "single mean monotonicity")
    separate = sum(a * 9**k - b * 11**k for k, (a, b) in enumerate(zip(p, q)))
    require(761043 * DENOM < 10**6 * separate < 761044 * DENOM,
            "separate parameter minimum")
    print("Exact polynomial comparison, n=48, W=5.1, U=0, h=1")
    print("Throughout 9 <= u = 20m <= 11, -0.010 < d(mean35-mean36)/du < -0.007.")
    print("Throughout 0.45 <= m <= 0.55, 0.773763 < mean35-mean36 < 0.791270.")
    print("Minimum at m=0.55, maximum at m=0.45.")
    print("Both individual means increase with m.")
    print("Even for independent choices in this interval, mean35-mean36 > 0.761043.")


if __name__ == "__main__":
    check()

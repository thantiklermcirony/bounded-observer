"""R412. Exact one-letter obstruction at the last required moment."""
from fractions import Fraction as F
from math import comb, factorial


def solve(a, b):
    # Independent rational recovery from a finite table of scalar returns.
    n = len(b)
    u = [[F(x) for x in row] + [F(y)] for row, y in zip(a, b)]
    for j in range(n):
        k = next(k for k in range(j, n) if u[k][j])
        u[k], u[j] = u[j], u[k]
        p = u[j][j]
        u[j] = [x/p for x in u[j]]
        for k in range(n):
            if k != j:
                u[k] = [x-u[k][j]*y for x, y in zip(u[k], u[j])]
    return [row[-1] for row in u]


def moments(r, t):
    v = [(-1)**i*comb(r-1, i) for i in range(r)]
    x = [F(1)]*r
    result = []
    for _ in range(4*r):
        result.append(sum(x))
        scale = t*sum(a*b for a, b in zip(v, x))
        x = [i*a+scale*b for i, (a, b) in enumerate(zip(x, v))]
    return result


def recovered_trace(s, r):
    # The coefficient of x^(r-1) in the reduction of x^r is the trace.
    c = solve([s[i:i+r] for i in range(r)], s[r:2*r])
    for j in range(r, len(s)):
        assert s[j] == sum(a*b for a, b in zip(c, s[j-r:j]))
    return c[-1]


for r in range(2, 17):
    original = moments(r, F(0))
    assert original == [sum(i**k for i in range(r)) for k in range(4*r)]
    assert recovered_trace(original, r) == original[1]
    for t in (F(1), F(-1, 13), F(1, 1000000)):
        rival = moments(r, t)
        assert original[:2*r-1] == rival[:2*r-1]
        diff = rival[2*r-1]-original[2*r-1]
        assert diff == t*factorial(r-1)**2
        gap = recovered_trace(rival, r)-rival[1]
        assert gap == t*comb(2*r-2, r-1) and gap
    print(f"rank {r:2d}  agree through {2*r-2:2d}  split at {2*r-1:2d}  three exact tests passed")
print("45 one-letter pairs. All arithmetic rational. No observations of physical systems.")

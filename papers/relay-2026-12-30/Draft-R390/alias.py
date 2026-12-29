"""R390. Exact clock and exchange tests. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


# A single random wait dephases the one moving qubit by the same amount.
cs = [1, 0, -1, 0]
sn = [0, 1, 0, -1]
for k in (1, 2):
    assert sum(cs[k*t % 4] for t in (1, 2, 3)) == -1
    assert sum(sn[k*t % 4] for t in (1, 2, 3)) == 0
    keep = [sorted(row)[1] for row in product((1, 2, 3), repeat=3)
            if len(set(row)) == 3]
    score = sum(F(1+cs[k*t % 4], 2) for t in keep) / len(keep)
    assert F(len(keep), 27) == F(2, 9) and score == k-1
    print("Lattice frequency in quarter-turns", k,
          "channel -1/3, retained fraction", F(len(keep), 27),
          "conditional mean", score)
for k in range(2, 7):
    ok = [t for t in product(range(1, k+1), repeat=k+1)
          if sum(t[:-1]) <= t[-1]]
    assert ok == [(1,)*k+(k,)]
print("Shortest intervals forced for K=2 through 6.")


def solve(a, b):
    """Exact square system. A singular leading Hankel block is skipped."""
    rows = [list(map(F, row))+[F(y)] for row, y in zip(a, b)]
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return None
        rows[i], rows[pivot] = rows[pivot], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j, row in enumerate(rows):
            if i != j:
                rows[j] = [x-row[i]*y for x, y in zip(row, rows[i])]
    return [row[-1] for row in rows]


def recurrence(values, dim):
    """Return monic coefficients, ascending degree, from 2*dim observations."""
    assert len(values) == 2*dim
    for h in range(1, dim+1):
        coeff = solve([values[i:i+h] for i in range(h)], [-v for v in values[h:2*h]])
        if coeff is None:
            continue
        c = coeff+[F(1)]
        if all(sum(y*x for y, x in zip(c, values[j:])) == 0
               for j in range(len(values)-h)):
            return c
    raise AssertionError("No recurrence")


def extrapolate(c, values, length):
    result = values[:]
    while len(result) < length:
        result.append(-sum(x*y for x, y in zip(c[:-1], result[1-len(c):])))
    return result


def finite_mix(rates, weights, w):
    """Two exponential rates. Compute from source parameters, then invert records."""
    def phi(x):
        return sum(p*F(r, r+x) for r, p in zip(rates, weights))
    a = sum(p*F(r*r, r*r+w*w) for r, p in zip(rates, weights))
    b = sum(p*F(r*w, r*r+w*w) for r, p in zip(rates, weights))
    assert (a, b) == (F(7, 10), F(2, 5))
    lap = []
    for m in (1, 2):
        terms = []
        for combo in product(range(2), repeat=m):
            z = sum(rates[i] for i in combo)
            terms.append((prod(weights[i] for i in combo), phi(z),
                          (1+F(z*z, z*z+w*w))/2))
        d = m+1
        p = [sum(a*r**n for a, r, q in terms) for n in range(2*d)]
        b = [sum(a*r**n*q for a, r, q in terms) for n in range(2*d)]
        c = recurrence(p, d)
        # Here the roots are known exactly. Check factorization and dominance.
        roots = sorted({r for a, r, q in terms})
        assert len(roots) == len(c)-1
        assert all(sum(x*r**i for i, x in enumerate(c)) == 0 for r in roots)
        lap.append(roots[-1])
        v = [[r**i for r in roots] for i in range(d)]
        q = solve(v, b)[-1]/solve(v, p)[-1]
        assert q == (1+F(m*m, m*m+w*w))/2
        if m == 1:
            print("Two-rate source", rates, "ordinary", b[0],
                  "aged n=1,2", b[1]/p[1], b[2]/p[2], "limit", q)
    # The normalized two-pole transform is (a*s+b)/((s+1)*(s+b)).
    a, b = solve([[x, 1-(x+1)*y] for x,y in enumerate(lap, 1)],
                 [x*(x+1)*y for x,y in enumerate(lap, 1)])
    assert b == rates[1] and (b-a)/(b-1) == weights[0]
    return lap


assert finite_mix([1,3], [F(1,2),F(1,2)], 1) == [F(5,8),F(7,15)]
assert finite_mix([1,4], [F(1,6),F(5,6)], 2) == [F(3,4),F(11,18)]


def erlang(m, n, w):
    """K=2 repeated slow pole. Compute survival and joint sign mean analytically."""
    # E[e^(-m A_n) (1+A_n+x)^m], in ascending powers of x, A_n ~ Gamma(2n,1).
    moments = [F(prod(range(2*n, 2*n+j)), (1+m)**(2*n+j)) for j in range(m+1)]
    polynomial = [comb(m,i)*sum(comb(m-i,j)*moments[j] for j in range(m-i+1))
                  for i in range(m+1)]
    re, im = F(1), F(0)
    integral = F(0)
    for i, coef in enumerate(polynomial):
        re, im = (m*re-w*im)/(m*m+w*w), (w*re+m*im)/(m*m+w*w)
        integral += factorial(i)*coef*im
    return polynomial[0], polynomial[0]-F(w,2)*integral


for m in range(1, 5):
    dim = m+1
    rows = [erlang(m, n, 3) for n in range(2*dim+8)]
    p, b = map(list, zip(*rows))
    r = F(1, (m+1)**2)
    for values in (p, b):
        first = values[:2*dim]
        c = recurrence(first, dim)
        assert c == [comb(dim,j)*(-r)**(dim-j) for j in range(dim+1)]
        assert extrapolate(c, first, len(rows)) == values
    # Divide out r^n then take m-th differences to isolate the leading coefficients.
    def lead(seq):
        return sum((-1)**(m-i)*comb(m,i)*seq[i]/r**i for i in range(m+1))
    q = lead(b)/lead(p)
    assert q == (1+F(m*m,m*m+9))/2
    print("Erlang-2", m, "survivors, pole", r, "multiplicity", dim,
          "filtered mean", q)
print("64 additional exact predictions agreed for the repeated-pole tests.")

"""Independent finite checks. Uses the cycle order in traces.tex, not project code.

The full Gram matrix for a finite basis includes every choice of k labels and
permutation. A negative eigenvalue disproves positivity. Finite examples do not
prove the general theorem. NumPy is needed only for eigenvalues.
"""
import itertools as it
import math
from fractions import Fraction

import numpy as np


def cycles(sigma):
    remaining = set(range(len(sigma)))
    while remaining:
        j = max(remaining)
        cycle = []
        while j in remaining:
            remaining.remove(j)
            cycle.append(j)
            j = sigma[j]
        yield cycle


def adjoint_product(x, y):
    a, sigma = x
    b, tau = y
    inverse = tuple(sigma.index(i) for i in range(len(sigma)))
    return ([(a[i], b[i]) for i in inverse], tuple(tau[i] for i in inverse))


def gram(basis, k, loop):
    rows = list(it.product(it.product(basis, repeat=k), it.permutations(range(k))))
    result = np.empty((len(rows), len(rows)))
    for i, x in enumerate(rows):
        for j, y in enumerate(rows):
            products, shift = adjoint_product(x, y)
            result[i, j] = math.prod(loop([products[t] for t in orbit])
                                     for orbit in cycles(shift))
    assert np.array_equal(result, result.T)
    return result


def two_element_monoid(n, weight):
    # 0 encodes identity, 1 the nontrivial projection. Product is logical OR.
    return lambda terms: weight if any(a or b for a, b in terms) else n


def matrix_units(lam):
    # E_ab^* E_cd = delta_ac E_bd. The largest starting index matters here.
    def loop(terms):
        if any(a[0] != b[0] for a, b in terms):
            return 0
        if any(terms[j - 1][1][1] != t[0][1] for j, t in enumerate(terms)):
            return 0
        return lam[terms[0][0][1]]
    return loop


def sign(s):
    return (-1) ** sum(a > b for i, a in enumerate(s) for b in s[i + 1:])


def signed_norm(t, k):
    # Evaluate the signed vector directly over all pairs of permutations.
    rows = [((1,) * k, p) for p in it.permutations(range(k))]
    return sum(sign(x[1]) * sign(y[1]) * t ** len(list(cycles(adjoint_product(x, y)[1])))
               for x in rows for y in rows)


def main():
    print("Two-element monoid. Eigenvalues use the basis {1,p}.")
    print("n  W(p)  k tested  minimum eigenvalues from 1 through k   signed norm at k+1")
    for n in range(1, 9):
        m = (n + 1) // 2
        t = Fraction(2 * m - 1, 2)
        values = []
        for k in range(1, m + 1):
            mat = gram((0, 1), k, two_element_monoid(n, float(t)))
            lowest = np.linalg.eigvalsh(mat)[0]
            assert lowest > 0
            values.append(f"{lowest:.8g}")
        failure = signed_norm(t, m + 1)
        assert failure == math.factorial(m + 1) * math.prod(t - i for i in range(m + 1)) < 0
        print(n, t, m, ", ".join(values), failure)
    print("Full M2 test via all 4 matrix units. Lowest eigenvalue at k=1,2,3.")
    for lam in ((1, 1), (1, 2), (0.5, 1.5), (1.5, 1.5)):
        values = []
        for k in (1, 2, 3):
            mat = gram(tuple(it.product(range(2), repeat=2)), k, matrix_units(lam))
            lowest = np.linalg.eigvalsh(mat)[0]
            expected = (k == 1 or (k == 2 and min(lam) >= 1) or lam == (1, 1))
            assert (lowest >= -1e-9) == expected
            values.append(f"{lowest:.8g}")
        print(lam, ", ".join(values))
    print("All checks passed.")


if __name__ == "__main__":
    main()

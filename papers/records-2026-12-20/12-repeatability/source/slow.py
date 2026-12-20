"""An independent exact test with 30 slow dust velocities.

No files or libraries from the other rank calculation are used.  All matrix
entries and the determinant itself are computed over the integers.  The final
decimal speed is for display only.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import sqrt


def determinant(matrix):
    """Bareiss elimination with row swaps and exact division."""
    m = [row[:] for row in matrix]
    assert len(m) > 0 and all(len(row) == len(m) for row in m)
    sign = previous = 1
    for k in range(len(m) - 1):
        r = next((j for j in range(k, len(m)) if m[j][k]), None)
        if r is None:
            return 0
        if r != k:
            m[k], m[r] = m[r], m[k]
            sign = -sign
        pivot = m[k][k]
        for i in range(k + 1, len(m)):
            for j in range(k + 1, len(m)):
                num = pivot * m[i][j] - m[i][k] * m[k][j]
                m[i][j], remainder = divmod(num, previous)
                assert remainder == 0
            m[i][k] = 0
        previous = pivot
    return sign * m[-1][-1]


def profiles():
    """X is a contravariant normal. L is a covector, with arbitrary sign."""
    for n in range(2, 32):
        a, b, c, d, e, f = ((n**j + 58) % 117 - 58 for j in range(1, 7))
        x = (1, a, b, c)
        ell = (-a*d - b*e - c*f, d, e, f)
        assert sum(p*q for p, q in zip(x, ell)) == 0
        assert a*a + b*b + c*c > 1  # spacelike normal in signature (-,+,+,+)
        speed2 = Fraction(d*d + e*e + f*f, ell[0]**2)
        assert 0 <= speed2 < Fraction(1, 16)
        yield n, x, ell, speed2


def main():
    pairs = list(combinations_with_replacement(range(4), 2))
    # Gauge-fix each output by adding a multiple of g to zero its 00 entry.
    # Columns are ordered by output component, then input component.
    columns = [(i, j, r, s) for i, j in pairs[1:] for r, s in pairs]
    rows = []
    speeds = []
    for n, x, ell, speed2 in profiles():
        speeds.append((speed2, n))
        for k in (1, 2, 3):
            # If w = (DF[LL^T]) X, then w is parallel to (-1,a,b,c)
            # exactly when w_k + X_k w_0 = 0 for k=1,2,3.
            row = []
            for i, j, r, s in columns:
                # Action of the symmetric output basis matrix on X.
                w = [0, 0, 0, 0]
                w[i] = x[j]
                w[j] = x[i]
                row.append((w[k] + x[k]*w[0]) * ell[r] * ell[s])
            rows.append(row)
    assert len(rows) == len(columns) == 90
    # The identity followed by projection H -> H+H_00 g is a right null vector.
    projected_identity = [int((i, j) == (r, s)) + int(i == j and r == s == 0)
                          for i, j, r, s in columns]
    assert any(projected_identity)
    assert all(sum(a*b for a, b in zip(row, projected_identity)) == 0 for row in rows)
    value = determinant([row[:-1] for row in rows[:-1]])
    assert value != 0 and value % 1009 == 1008
    largest, index = max(speeds)
    print("30 spacelike normals, each orthogonal to its timelike dust covector.")
    print(f"Maximum speed at n={index}: sqrt({largest}) = {sqrt(largest):.15f} < 1/4.")
    print(f"Leading 89 by 89 determinant = {value}")
    print(f"Determinant modulo 1009 = {value % 1009}")
    print("PASS  Integer determinant and projected identity certify rank 89 of 90.")


if __name__ == "__main__":
    main()

"""Exact Taylor ranks and leading lifetime coefficients at the critical coin."""

from fractions import Fraction as F
from math import factorial, pi, sqrt


def coefficient(a, b, n):
    """Coefficient of u**n in a product. Missing entries are zero."""
    return sum((a[j] * b[n - j] for j in range(max(0, n + 1 - len(b)),
                                               min(n + 1, len(a)))), F(0))


def exponential(rate, size):
    return [F(rate**j, factorial(j)) for j in range(size)]


def polarization(size):
    """Taylor coefficients of W = sqrt(3) w, with W(0) = 1."""
    t = exponential(-2, size)
    W = [F(1)]

    def residual(n):
        square = [coefficient(W, W, j) for j in range(n + 1)]
        return (coefficient(t, square, n) + coefficient(t, W, n)
                + (W[n] if n < len(W) else 0) - 3 * (n == 0))

    # t W**2 + (1 + t) W - 3 has derivative 4 in W at u = 0.
    for n in range(1, size):
        W.append(-residual(n) / 4)
    assert all(residual(n) == 0 for n in range(size))
    # Independently, W exp(-u) + cosh(u) = sqrt(3 + cosh(u)**2).
    shift = exponential(-1, size)
    ch = [F(j % 2 == 0, factorial(j)) for j in range(size)]
    root = [coefficient(W, shift, j) + ch[j] for j in range(size)]
    for j in range(size):
        assert coefficient(root, root, j) == coefficient(ch, ch, j) + 3 * (j == 0)
    return W


def taylor_gram(m):
    """Gram of the first 2m coefficient rows in the original source norm."""
    size = 2 * m
    W = polarization(size)
    right = [exponential(-2 * r, size) for r in range(m)]
    left = [[coefficient(W, col, j) for j in range(size)] for col in right]
    return [[sum(col[i] * col[j] for col in right)
             + sum(col[i] * col[j] for col in left) / 3
             for j in range(size)] for i in range(size)]


def moment_gram(size):
    """Integral moments divided by the zeroth moment 1/(2 pi sqrt(3))."""
    # h_n = cos(n pi/6) / sqrt(3)**n.
    h = [F(1), F(1, 2)]
    for _ in range(2, size):
        h.append(h[-1] - h[-2] / 3)
    return [[F(factorial(i + j + 2), 2 * 3**min(i, j)) * h[abs(i - j)]
             for j in range(size)] for i in range(size)]


def pivots(matrix):
    """Ratios of consecutive leading principal determinants, without pivoting."""
    a = [row[:] for row in matrix]
    n = len(a)
    result = []
    for k in range(n):
        d = a[k][k]
        assert isinstance(d, F) and d > 0
        result.append(d)
        for i in range(k + 1, n):
            scale = a[i][k] / d
            for j in range(k + 1, n):
                a[i][j] -= scale * a[k][j]
    return result


def main():
    print("Critical coin, lifetime probability eigenvalues in descending order")
    print("Coefficients below multiply 1/(2 pi sqrt(3)). All pivots are exact.")
    for m in range(1, 6):
        n = 2 * m
        launch = pivots(taylor_gram(m))
        moments = pivots(moment_gram(n))
        constants = [a * b for a, b in zip(launch, moments)]
        if m == 1:
            assert constants == [F(4, 3), F(7, 16)]
        assert constants[0] == F(4 * m, 3)
        powers = [3 + 2 * j for j in range(n)]
        print(f"m={m}  ranks={len(launch)},{len(moments)}  inverse powers={powers}")
        if m == 2:
            assert constants == [F(8, 3), F(133, 24), F(4), F(2145, 2128)]
            # Fixed source P = -7 - t and Q = sqrt(3) (3 + 5 t).
            t = exponential(-2, n)
            W = polarization(n)
            response = [-7 * (j == 0) - t[j] + 3 * W[j]
                        + 5 * coefficient(W, t, j) for j in range(n)]
            assert response == [0, 0, 0, F(3, 2)]
            fixed = response[3]**2 * moment_gram(n)[3][3] / 152
            assert fixed == F(210, 19)
            print(f"  fixed two-site multiplier at power 9 = {fixed}")
        if m <= 2:
            print("  rational multipliers", " ".join(map(str, constants)))
            print("  leading constants   ", " ".join(
                f"{float(x)/(2*pi*sqrt(3)):.10g}" for x in constants))
    print("PASS  positive exact source and moment pivots for m=1 through 5")


if __name__ == "__main__":
    main()

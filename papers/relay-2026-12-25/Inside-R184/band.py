"""R184 Band.md. Integer polynomials and rational Newton sums, no root sampling."""
from fractions import Fraction as F
from itertools import zip_longest


def add(a, b, scale=1):
    return [x+scale*y for x, y in zip_longest(a, b, fillvalue=0)]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def derivative(a):
    return [i*x for i, x in enumerate(a) if i]


def check(n):
    # Q(y)=(1-T_n(1-2y))/2. Coefficients in ascending powers of y.
    s, t = [1], [1, -2]
    for _ in range(1, n):
        s, t = t, add(mul([2, -4], t), s, -1)
    assert all(x % 2 == 0 for x in add([1], t, -1))
    q = [x//2 for x in add([1], t, -1)]
    dq = derivative(q)
    assert q[0] == 0 and dq[0] == n*n and sum(dq) == (-1)**(n-1)*n*n
    # Positive interpolation nodes are all roots of P=(y-1)Q'(y).
    p = mul([-1, 1], dq)
    assert len(p) == n+1 and p[0] == -n*n
    # NU takes the value 2 at interior nodes and 1 at the endpoint.
    nu = add([2], dq, -F(1, sum(dq)))
    # Lagrange weights at zero are (2Q-1)*NU at these nodes.
    lam = mul(add([-1], q, 2), nu)
    # Verify y*P'(y)*lam(y)=-P(0) modulo P by exact long division.
    test = add([p[0]], mul([0] + derivative(p), lam))
    while len(test) >= len(p):
        test = add(test, [0]*(len(test)-len(p))+p, -F(test[-1], p[-1]))
        assert test.pop() == 0
    assert not any(test)

    # Newton sums over every root. This includes irrational nodes exactly.
    c = [F(a, p[-1]) for a in reversed(p)]
    power_sums = [n]
    for k in range(1, 3*n+1):
        power_sums.append(-(k*c[k] if k <= n else 0) -
                          sum(c[j]*power_sums[k-j] for j in range(1, min(k, n+1))))

    def trace(poly):
        return sum(a*power_sums[i] for i, a in enumerate(poly))

    assert trace(nu) == 2*n-1
    assert [trace([0]*k+lam) for k in range(n)] == [1]+[0]*(n-1)
    # q(y)/y is polynomial. q at the nodes is the indicator of odd j.
    assert trace(mul(lam, q[1:])) == n*n
    assert trace(mul(nu, q[1:])) == n*n
    print(f"n={n:2d}  L={n+2:2d}  sum(nu)={2*n-1:2d}  "
          f"odd sum(nu/y)={n*n:4d}  bandwidth factor={8*n*n:5d}")


if __name__ == "__main__":
    for degree in (1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32):
        check(degree)
    print("All checked interpolation and cancellation identities hold exactly.")

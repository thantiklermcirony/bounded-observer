"""Exact finite checks for Range.md. Only Python's standard library is needed."""
from fractions import Fraction
from itertools import product
from math import factorial


def coefficient(poly, order):
    # Taylor coefficient in the variable i*kappa.
    return Fraction(sum(a * x**order for x, a in poly.items()), factorial(order))


def multiply(p, q):
    out = {}
    for x, a in p.items():
        for y, b in q.items():
            out[x+y] = out.get(x+y, 0) + a*b
    return out


def fold(poly, length):
    return tuple(sum(a for x, a in poly.items() if x % length == j)
                 for j in range(length))


m = {-1: -1, 0: 2, 1: -1}
square = multiply(m, m)
cubic = multiply(m, {0: 1, 1: -1})
cross = multiply(m, cubic)
assert [coefficient(square, j)/8 for j in range(5)] == [0, 0, 0, 0, Fraction(1, 8)]
assert [coefficient(cross, j) for j in range(6)] == [0, 0, 0, 0, 0, -1]
# At period four, distinct radius-two Laurent polynomials can agree.
assert fold(square, 4) == fold({0: 6, -1: -4, 1: -4, 2: 2}, 4)
assert fold(square, 5) != fold({0: 6, -1: -4, 1: -4, 2: 2}, 5)
print("Target fourth coefficient 1/8. A quadratic times a cubic has zero fourth coefficient.")
print("Opposite radius-two endpoints alias at period four and separate at five.")

for a, b, c in product(range(-6, 7), repeat=3):
    u1, u2, u3 = a+b, a+c, b+c
    assert (u1+u2-u3, u1+u3-u2, u2+u3-u1) == (2*a, 2*b, 2*c)
print("Three trace equations inverted on 2197 triples.")


def lift(x, length):
    return (x + length//2) % length - length//2


count = 0
for u in range(7):
    for v in range(u, 9):
        radius = u+v
        for length in range(2*(radius+1)+1, 2*(radius+1)+7):
            for z, dx, dy in product(range(-u, u+1), range(-u, u+1), range(-v, v+1)):
                x = lift(z+dx, length)
                y = lift(z+dy, length)
                assert (x, y) == (z+dx, z+dy)
                assert abs(y-x) <= radius
                assert lift(y-x, length) == y-x
                count += 1
print(count, "unwrapped one-coordinate triples passed.")

count = 0
for length, r, ell in product(range(5, 130), range(6), range(6)):
    minimum = max(0, (length-4*r-2*ell-2+3)//4)
    for h in (minimum, minimum-1):
        if h < 0:
            continue
        radius = 2*(r+h)+ell
        assert (length > 2*(radius+1)) == (h < minimum)
    count += 1
print(count, "radius thresholds checked.")
assert (128-4*2-2*1-2+3)//4 == 29
print("At L=128, r=2 and tick growth 1 the necessary radius is at least 29.")

"""Exact integer check for Soft.md. Python 3 standard library, no data files."""
from fractions import Fraction

STEPS = 72
B = Fraction(7, 5)
RADIUS = 0
SPEED = 2
SIDE = 593


def canonical(x, y, z):
    # The 11 response is even on all axes and invariant under swapping 2 and 3.
    y, z = abs(y), abs(z)
    return abs(x), max(y, z), min(y, z)


def orbit(x, y, z):
    return 2 ** ((x > 0) + (y > 0) + (z > 0) + (y > z))


def advance3(last, now, radius):
    # Store 8 * 4**(n-1) times the response at tick n.
    # Four times 2C has coefficient two here and one per neighbour.
    nxt = {}
    for x in range(radius + 1):
        for y in range(radius - x + 1):
            for z in range(min(y, radius - x - y) + 1):
                p = (x, y, z)
                value = 2 * now.get(p, 0) - 16 * last.get(p, 0)
                for sign in (-1, 1):
                    value += now.get(canonical(x + sign, y, z), 0)
                    value += now.get(canonical(x, y + sign, z), 0)
                    value += now.get(canonical(x, y, z + sign), 0)
                if value:
                    nxt[p] = value
    return nxt


def advance1(last, now, radius):
    # Independent axial recurrence, summing over coordinates one and three.
    return [6 * now[j] + now[abs(j - 1)] + now[j + 1] - 16 * last[j]
            for j in range(radius + 1)] + [0, 0]


def project(now, radius):
    # Sum each orbit, splitting between y and z when they differ.
    bins = [0] * (radius + 3)
    for (x, y, z), value in now.items():
        total = value * orbit(x, y, z)
        bins[y] += total
        bins[z] += total
    return [Fraction(w, 2 if j == 0 else 4) for j, w in enumerate(bins)]


def check():
    assert SIDE > 4 * (2 * RADIUS + max(1, SPEED) * STEPS + SPEED + 2)
    colors = (4 * RADIUS + 2 * SPEED + 1) ** 3
    ceiling = 2 * B**2 * colors
    # By Cauchy-Schwarz the idle floor squared is at most 80/24.
    assert B**4 > Fraction(80, 24)
    # First impulse times eight is the square of the planar Laplacian.
    last = {}
    now = {(0, 0, 0): 20, (0, 1, 0): -8, (0, 2, 0): 1, (0, 1, 1): 2}
    old_axis = [0] * 5
    axis = [6, -4, 1, 0, 0]
    first = None
    print("tick    3D absolute sum     axial absolute sum")
    for n in range(1, STEPS + 1):
        scale = 8 * 4**(n - 1)
        assert project(now, n + 1) == axis
        assert sum(orbit(*p) * v for p, v in now.items()) == 0
        assert 2 * sum(j**4 * v for j, v in enumerate(axis)) == 3 * n * scale
        full = Fraction(sum(orbit(*p) * abs(v) for p, v in now.items()), scale)
        sliced = Fraction(2 * sum(map(abs, axis)) - abs(axis[0]), scale)
        assert sliced <= full
        if full > ceiling and first is None:
            first = n
        if n in (1, 2, 4, 8, 16, 32, 64, first, STEPS):
            print(f"{n:4d}    {float(full):16.10f}     {float(sliced):16.10f}")
        if n < STEPS:
            last, now = now, advance3(last, now, n + 2)
            old_axis, axis = axis, advance1(old_axis, axis, n + 2)
    assert full > ceiling
    print(f"ceiling = {ceiling}, first crossing = {first}, side = {SIDE}")
    print(f"tick {STEPS} exact sum = {full}")


if __name__ == "__main__":
    check()

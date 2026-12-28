"""Integer pulse test on the cover, equivalently on any L x L torus with L > 128."""
from fractions import Fraction
from itertools import product

I = (1, 0, 0, 1)
X = (4, 1, 1, 2)
Y = (2, 1, 1, 4)
Z = (0, 0, 0, 0)


def mul(a, b):
    w, x, y, z = a
    p, q, r, s = b
    return w*p+x*r, w*q+x*s, y*p+z*r, y*q+z*s


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(m, a):
    return tuple(m*x for x in a)


C = add(scale(32, I), scale(-2, add(X, Y)))
stencil = {(0, 0): C, (-1, 0): X, (1, 0): X, (0, -1): Y, (0, 1): Y}


def advance(prev, curr):
    # Q(t) = 32**t R(t), hence Q(t+1) = 2 (32 T) Q(t) - 1024 Q(t-1).
    out = {r: scale(-1024, a) for r, a in prev.items()}
    for (x, y), a in curr.items():
        for (i, j), b in stencil.items():
            r = x+i, y+j
            out[r] = add(out.get(r, Z), scale(2, mul(b, a)))
    return out


def boundary(t, curr):
    assert all(abs(x)+abs(y) <= t for x, y in curr)
    # Enumerate all shortest axis words up to t = 12. Signs only choose the quadrant.
    if t <= 12:
        sums = [Z]*(t+1)
        for word in product((X, Y), repeat=t):
            a = I
            for m in word:
                a = mul(m, a)
            k = word.count(X)
            sums[k] = add(sums[k], a)
    for i in range(t+1):
        for e, f in product((-1, 1), repeat=2):
            block = curr[e*i, f*(t-i)]
            assert min(block) > 0
            if t <= 12:
                assert block == scale(2**(t-1), sums[i])


def mass(t, curr, n, d):
    m = [sum(a[i]**2 for (x, y), a in curr.items() if d*x >= t*n)
         for i in range(4)]
    return tuple(Fraction(x, 1024**t) for x in m)


def report(t, curr):
    a, b, c, d = mass(t, curr, -1, 1)
    assert 0 < a+c <= 1 and 0 < b+d <= 1
    for n, d in [(9, 20), (3, 5)]:
        fractions = mass(t, curr, n, d)
        assert all(x > 0 for x in fractions)
        # Exact floors in units of 10^-12. No floating point.
        print(f"{t:2}  {n}/{d:<2}   " + "  ".join(
            f"{int(x*10**12):12}" for x in fractions))


def polynomial(s):
    # det(s I - A_x)
    return s**2 - Fraction(6, 16)*s + Fraction(7, 256)


def main():
    assert add(mul(X, Y), scale(-1, mul(Y, X))) == (0, 4, -4, 0)
    assert C == (20, -4, -4, 20)
    assert polynomial(Fraction(9, 20)**2) < 0
    assert polynomial(Fraction(3, 5)**2) > 0 and Fraction(3, 5)**2 > Fraction(3, 16)
    print("One-step neighbour probabilities x,y in units of 1/1024")
    for m in [X, Y]:
        print(tuple(x*x for x in m))
    print("Axis speeds satisfy c- < 9/20 < c+ < 3/5")
    print("Unconditional mass with x/t >= u, floored in units of 10^-12")
    print(" t  u              1<-1          1<-2          2<-1          2<-2")
    prev, curr = {(0, 0): I}, stencil
    for t in range(1, 65):
        boundary(t, curr)
        if t in [16, 32, 64]:
            report(t, curr)
        if t < 64:
            prev, curr = curr, advance(prev, curr)
    print("Exact shortest-word sums agree through t=12.")
    print("Zero outside each diamond and positive in all four ports at its rim through t=64.")


if __name__ == "__main__":
    main()

"""Exact examples for Port.md. Python 3.10+, standard library only."""
from fractions import Fraction as F
from itertools import product


def r(j):
    return F(1) if j >= 5 and j % 2 else F(-1, 3) ** j


def score(u):
    return sum(a * b * r((i ^ j).bit_count())
               for i, a in u.items() for j, b in u.items())


def add(u, v):
    return {i: u.get(i, 0) + v.get(i, 0) for i in set(u) | set(v)}


def q(v):
    x, t, y, z = v
    return t*t + y*y + 2*x*y + z*z


def click(u, v):
    x, t, y, z = u
    a, b, d, e = v
    return (q(u) + q(v) + 2*(t*b + y*d + x*d + y*a + z*e)) * F(1, 20)


def main():
    a = -r(1)
    A = (r(0) - r(2))/2
    D = r(5) + a*r(4)
    assert (A, D) == (F(4, 9), F(244, 243))
    c, delta = A/10, 2*D/10
    assert F(1, 10) + c + delta < 1
    print("A", A, "D(4)", D)
    for m in (1, 2, 7, 31):
        L = {1 << i: F(1, 2*m) for i in range(2*m)}
        for j, h, t in product(range(7), range(3), (a, F(m//3, m))):
            W = {((1 << j) - 1) << (2*m): F(1)}
            W = add(W, {0: h})
            Z = add(L, {0: t})
            R, B, J = score(Z), score(W), score(add(Z, W))
            assert R == A/m + (t-a)**2
            assert B == 1 + 2*h*r(j) + h*h
            assert J == B + R + 2*(r(j+1) + a*r(j)) + 2*(t-a)*(r(j)+h)
            if (j, h, t) == (4, 0, a):
                # Hidden flag and coordinate-token examples.
                assert (R/10, B/10, J/10) == (c/m, F(1,10), F(1,10)+c/m+delta)
                # The compact example with disappearing baseline.
                x, f, scale = F(1, m), c/m**2, F(1, 10*m)
                assert f == c*x*x
                assert (scale*R, scale*B, scale*J) == (f, scale, scale+f+delta*x)
                print("m", m, "fixed-scale joint change", (J-B)/10,
                      "vanishing-scale change", scale*(J-B))

    grid = tuple(F(i, 2) for i in range(3))
    vectors = [(x,t,y,z) for x,t,y,z in product(grid,grid,grid,(-1,0,1)) if x*x <= t]
    for u, v in product(vectors, repeat=2):
        joined = tuple(a+b for a,b in zip(u,v))
        assert 0 <= click(u,v) == q(joined)/20 <= 1
        assert bool(q(u)) == any(u)
    print(len(vectors)**2, "bounded joint probabilities on grid")
    for n in (1, 10, 100, 1000):
        s = F(1, n)
        u, v = (s,s*s,0,0), (0,0,s*s,0)
        assert q(u) == q(v) == s**4
        gain = 20*click(u,v)/(q(u)+q(v))
        assert gain == 1+n
        print("eta", s, "gain", gain)


if __name__ == "__main__":
    main()

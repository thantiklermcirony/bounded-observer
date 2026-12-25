"""Exact R170 recoil checks. Standard Python, no data or network."""
from fractions import Fraction as F


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def inverse(matrix):
    n = len(matrix)
    assert all(len(row) == n for row in matrix)
    a = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(matrix)]
    for j in range(n):
        k = next(k for k in range(j, n) if a[k][j])
        a[j], a[k] = a[k], a[j]
        lead = a[j][j]
        a[j] = [x/lead for x in a[j]]
        for i in range(n):
            if i == j:
                continue
            v = a[i][j]
            a[i] = [x-v*y for x, y in zip(a[i], a[j])]
    out = [row[n:] for row in a]
    assert all(dot(row, col) == (i == j) for i, row in enumerate(out)
               for j, col in enumerate(zip(*matrix)))
    return out


def circle(t):
    return [(1-t*t)/(1+t*t), 2*t/(1+t*t)]


def angular():
    nodes = [F(0)] + [s*t for t in [F(1, 4), F(1, 2), F(1), F(2), F(4)]
                      for s in (-1, 1)]
    dirs = list(map(circle, nodes))
    assert len(set(map(tuple, dirs))) == 11
    assert all(dot(x, x) == 1 for x in dirs)
    pairs = [([F(1, 3), F(0)], [F(1), F(0)]),
             ([F(0), F(1, 4)], [F(0), F(1)])]

    def row(n, h):
        out = [F(1)] + n  # constant and a simple zero-velocity pole
        for v, d in pairs:
            a = 1-dot(v, n)
            b = a-h*dot(d, n)
            out.extend(x/a for x in n)
            # Difference quotient, including its h=0 limit.
            out.extend(x*dot(d, n)/(a*b) for x in n)
        return out

    print("Two pairs and one rest pole. Eleven rational directions.")
    print("Separation, weight norm for total, norm for one unmerged coefficient")
    for h in [F(1, 16), F(1, 256), F(1, 4096), F(0)]:
        mat = [row(n, h) for n in dirs]
        w = inverse(mat)
        total = sum(map(abs, w[0]))
        if h:
            # Recover outgoing coefficient from the scaled difference column.
            individual = sum(map(abs, w[5]))/h
            assert all(dot(w[0], [n[j]/(1-dot(v, n)-h*dot(d, n)) for n in dirs]) == 0
                       for v, d in pairs for j in range(2))
            print(str(h), "%.5f %.5f" % (total, individual))
        else:
            print("limit %.5f individual unavailable" % total)

    # A cluster of four distinct velocities approaching one point.
    for h in [F(1, 4), F(1, 32), F(1, 512)]:
        for n in dirs:
            contracted = [F(0)]*3
            total = [F(0)]*3
            for j, t in enumerate([-F(1), 1-h/2]):
                for s in (-1, 1):
                    v = [h*s*(i == j) for i in range(2)]
                    u = [(h*t-F(1, 2))*s*(i == j) for i in range(2)]
                    T = [[t] + u] + [[u[i]]+[v[i]*x for x in u] for i in range(2)]
                    assert all(T[i][k] == T[k][i] and abs(T[i][k]) <= 1
                               for i in range(3) for k in range(3))
                    for k in range(3):
                        total[k] += T[0][k]
                        contracted[k] += (T[0][k]-n[0]*T[1][k]-n[1]*T[2][k])/(1-dot(n, v))
            assert total == [-h, 0, 0]
            assert contracted[1:] == [0, 0]
            assert 0 <= contracted[0] <= h**3/(1-h*h)
    print("Four-pole cluster. 33 exact symmetric-tensor comparisons passed.")

def recoil_bounds(h, moving):
    # Initial signal (1,0) and target (0,q). Transfer (x,h) to the signal.
    q = F(3, 4) if moving else F(0)
    m = F(5, 4) if moving else F(1)
    def u(x):
        return 4*((1+x)**2+h*h)
    def v(x):
        return 1+x*x+(q-h)**2
    def sign(x):
        l = (2+m)**2-u(x)-v(x)
        assert l > 0
        return 4*u(x)*v(x)-l*l
    a, b = -h, h
    assert sign(a) < 0 < sign(b)
    for _ in range(65):
        x = (a+b)/2
        if sign(x) < 0:
            a = x
        else:
            b = x
    # Bound the square root in target energy at the unique root.
    vlo, vhi = (q-h)**2+1, max(v(a), v(b))
    if a*b > 0:
        vlo = min(v(a), v(b))
    lo, hi = F(0), F(2)
    for _ in range(110):
        y = (lo+hi)/2
        if y*y < vlo:
            lo = y
        else:
            hi = y
    lower = (lo-m)*F(3, 4)
    lo, hi = F(0), F(2)
    for _ in range(110):
        y = (lo+hi)/2
        if y*y <= vhi:
            lo = y
        else:
            hi = y
    upper = (hi-m)*F(3, 4)
    assert 0 < upper-lower < h*h*F(1, 10**12)
    return lower, upper


def strokes():
    print("Kick h, rest defect / h^2, moving deficit / h, maximal strokes at unit budget")
    for k in (4, 8, 12, 16, 20):
        h = F(1, 2**k)
        a, b = recoil_bounds(h, False)
        c, d = recoil_bounds(h, True)
        assert F(37, 100) < a/(h*h) < b/(h*h) < F(38, 100)
        assert F(42, 100) < -d/h < -c/h < F(45, 100)
        m = int(1/(-c))
        assert m*(-c) <= 1 < (m+1)*(-d)
        print(str(h), "%.8f %.8f" % (a/(h*h), -d/h), m)
    # N cells with two types of counterpropagating pair at identical energy.
    for n in [1, 3, 16, 31]:
        free = [(k, j) for k in range(n+1) for j in (0, 1)]
        def gate(k, j):
            if j == 0 and k < n:
                return (k+1, 1)
            if j == 1 and k:
                return (k-1, 0)
            return (k, j)
        assert all(gate(*gate(*x)) == x for x in free)
        # Source difference in units of 3X/4.
        assert all(k-j == gate(k, j)[0]-gate(k, j)[1] for k, j in free)
        assert all(gate(k, 0) == (k+1, 1) for k in range(n))
        assert gate(n, 0) == (n, 0)
    print("Four charge ladders, involutions and exact budget saturation passed.")


def triangle():
    # Exact affine derivative data at three anchors and one collinear projectile.
    # Calibration M=I, rho=c=1, b=0. Each measured derivative is a 3x2 matrix.
    vel = [(F(0), F(0)), (F(3, 5), F(0)), (F(0), F(4, 5)), (F(1, 3), F(0))]
    A = [[[x, y], [F(1), F(0)], [F(0), F(1)]] for x, y in vel]
    dv = lambda i, j: [x-y for x, y in zip(vel[i], vel[j])]
    def err(i, j):
        u, v = dv(i, j)
        return [dot([x-y for x, y in zip(l, r)], [-v, u])
                for l, r in zip(A[i], A[j])]
    assert all(err(i, j) == [0, 0, 0] for i in range(4) for j in range(i))
    A[3][0][0] += 1
    assert err(3, 0) == err(3, 1) == [0, 0, 0] and err(3, 2)[0] != 0
    print("A collinear projectile can fool two differential readings at one point.")
    print("PASS. Exact rational controls. Printed decimals rounded.")


if __name__ == "__main__":
    angular()
    strokes()
    triangle()

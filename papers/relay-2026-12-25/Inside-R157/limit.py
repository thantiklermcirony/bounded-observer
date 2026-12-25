"""Synthetic checks for Limit.md, Python standard library."""
from math import sin, cos, sqrt, pi, ceil, log
from random import Random


def matrix(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


def eye(n):
    return matrix(n, lambda i, j: int(i == j))


def scaled(a, m):
    return [[a*z for z in r] for r in m]


def plus(*ms):
    return [[sum(z) for z in zip(*r)] for r in zip(*ms)]


def mul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(r, c)) for c in cols] for r in a]


def vec(a, v):
    return [sum(x*y for x, y in zip(r, v)) for r in a]


def kron(a, b):
    n = len(b)
    return matrix(len(a)*n, lambda i, j: a[i//n][j//n]*b[i % n][j % n])


def close(a, b, tol=1e-10):
    assert max(abs(x-y) for r, s in zip(a, b) for x, y in zip(r, s)) < tol


def norm2(v):
    return sum(abs(z)**2 for z in v)


X, Y, Z = [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]
gamma = [kron(Z, eye(2))]+[kron(X, m) for m in (X, Y, Z)]
I = eye(12)


def system(angle, p):
    t, y, z = 2*p[0]-1, p[1], p[2]
    c, s = cos(angle/2), sin(angle/2)
    ell = plus(*(scaled(v, m) for v, m in zip([1, t, y, z], gamma)))
    first, second = sqrt(3)*s*(1-1j*t), sqrt(3)*c*(1+1j*t)
    mix = [[0, 0, first], [0, 0, second], [first.conjugate(), second.conjugate(), 0]]
    h = plus(kron([[1, 0, 0], [0, 1, 0], [0, 0, -1]], ell), kron(mix, eye(4)))
    u = [c, -s*(1+1j*t)/(1-1j*t), 0]
    proj = kron(matrix(3, lambda i, j: u[i]*u[j].conjugate()), eye(4))
    other = plus(I, scaled(-1, proj))
    e2 = 1+t*t+y*y+z*z
    f2 = e2+3*(1+t*t)
    close(mul(h, h), plus(scaled(e2, proj), scaled(f2, other)))
    close(mul(h, proj), kron(matrix(3, lambda i, j: u[i]*u[j].conjugate()), ell))
    return h, proj, other, sqrt(e2), sqrt(f2)


def pulse(data, duration):
    h, proj, other, e, f = data
    return plus(scaled(cos(duration*e), proj), scaled(cos(duration*f), other),
                mul(h, plus(scaled(-1j*sin(duration*e)/e, proj),
                            scaled(-1j*sin(duration*f)/f, other))))


def settings():
    points = [(0, 0, 0)]
    for i in range(3):
        for value in (-2, -1, 1, 2):
            points.append(tuple(value*int(j == i) for j in range(3)))
        for j in range(i):
            for sign in (-1, 1):
                points.append(tuple(int(j == k)+sign*int(i == k) for k in range(3)))
    assert len(set(points)) == 19
    return points


def trial(theta, steps):
    systems = [system(theta, (p, 0, 0)) for p in (0, 1)]
    start = [cos(theta/2), 1j*sin(theta/2), 0]
    v = [z*w for z in start for w in (0.5, -0.5j, 0.5, 0.5j)]
    actions = [pulse(q, pi/sqrt(2)) for q in systems]
    for point, data in zip(actions, systems):
        close(point, plus(I, scaled(-2, data[1])))
    survivor = v
    for j in range(steps+1):
        survivor = vec(systems[(j+1) % 2][1], survivor)
        assert abs(norm2(survivor)-cos(theta)**(2*(j+1))) < 1e-11
    for j in range(steps+1):
        prob = norm2(vec(systems[(j+1) % 2][2], v))
        assert abs(prob-sin((j+1)*theta)**2) < 1e-11
        if j != steps:
            v = vec(actions[(j+1) % 2], v)
    return prob


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("N     theta          depth-3 optimum   trials for TV>=0.95   depth-N optimum")
    for n in (7, 15, 31, 63, 127, 255):
        theta = pi/(2*(n+1))
        q = trial(theta, 3)
        reps = ceil(log(0.05)/log(cos(4*theta)**2))
        assert (1-q)**reps <= 0.05 < (1-q)**(reps-1)
        best = trial(theta, n)
        assert abs(best-1) < 1e-11
        assert n*pi/sqrt(2) >= (pi/2-theta)/(sqrt(6)*sin(theta/2))
        print(f"{n:<5} {theta:.10f}   {q:.10f}        {reps:6d}             {best:.10f}")
    rng = Random(157)
    n = 63
    theta = pi/(2*(n+1))
    data = [system(theta, p) for p in settings()]
    assert max(z[-1] for z in data) <= sqrt(104)
    h0, h1 = data[0][0], system(theta, (1, 0, 0))[0]
    slope = plus(h1, scaled(-1, h0))
    sq = mul(slope, slope)
    close(mul(sq, sq), plus(scaled(20, sq), scaled(-64, I)))
    assert abs(sum(sq[i][i] for i in range(12))-144) < 1e-10
    print("19 settings checked. Slope square eigenvalues 4 and 16, multiplicities 4 and 8.")
    checked = 0
    for _ in range(10):
        v = [z*w for z in (cos(theta/2), 1j*sin(theta/2), 0) for w in (1, 0, 0, 0)]
        ps = [rng.choice(data) for j in range(3)]
        for p in ps:
            v = vec(pulse(p, 5*rng.random()), v)
        for h, proj, other, e, f in data:
            q = norm2(vec(other, v))
            assert q <= sin(4*theta)**2 + 1e-12
            second = norm2(vec(h, v))
            fourth = norm2(vec(h, vec(h, v)))
            assert abs(second-e*e-(f*f-e*e)*q) < 1e-10
            assert abs(fourth-second**2-(f*f-e*e)**2*q*(1-q)) < 1e-8
            checked += 1
    print(checked, "additional three-pulse and readout cases checked.")
    print("PASS. Floating-point matrix checks. The adaptive bound is a written proof.")


if __name__ == "__main__":
    main()

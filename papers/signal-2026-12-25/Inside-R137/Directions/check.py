"""R137, independent directions. Synthetic rational checks, no dependencies."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active.")


def step(h, alpha, state, i, t):
    """Curvature parameter alpha[i], direction i, rational signed setting t."""
    energy, q = state
    m = h[i][i]
    assert m > 0
    den = 1 - F(1, 4)*alpha[i]*m*t*t
    assert den > 0
    k, x = m*t*t/(2*den), t/den
    p = sum(a*b for a, b in zip(h[i], q))
    factor = 1 + alpha[i]*energy
    out = list(q)
    out[i] += x*factor + alpha[i]*k*p/m
    return energy + k*factor + x*p, tuple(out)


def run(h, alpha, actions):
    """Actions listed in chronological order."""
    z = (F(0), (F(0),)*len(h))
    for i, t in actions:
        z = step(h, alpha, z, i, t)
    return z


def invert(actions):
    return [(i, -t) for i, t in reversed(actions)]


def loop(i, j, t, sign):
    # A B A^-1 B^-1 with products read from right to left
    return [(j, -sign*t), (i, -t), (j, sign*t), (i, t)]


def delta(h, alpha, t, sign):
    a, b = (0, t), (1, sign*t)
    return run(h, alpha, [b, a])[0]-run(h, alpha, [a, b])[0]


def coeffs(h, alpha, sign, reverse):
    """Interpolate D(t) E(t) / t^2 as a cubic in t^2 at four settings."""
    values = []
    for t in [F(1, k) for k in (4, 5, 6, 7, 8)]:
        actions = loop(0, 1, t, sign)
        if reverse:
            actions = invert(actions)
        z = run(h, alpha, actions)
        assert run(h, alpha, actions+invert(actions)) == (0, (0, 0))
        den = (1-h[0][0]*alpha[0]*t*t/4)**2 * (1-h[1][1]*alpha[1]*t*t/4)**2
        values.append((t*t, den*z[0]/(t*t)))
    c = [F(0)]*4
    for u, f in values[:4]:
        p = [f]
        for v, _ in values[:4]:
            if u == v:
                continue
            p = [(a-b*v)/(u-v) for a, b in zip([0]+p, p+[0])]
        c = [a+b for a, b in zip(c, p)]
    u, f = values[4]
    assert f == sum(x*u**k for k, x in enumerate(c))
    return c


count = 0
for m, n, a, b, h, k in product((1, 2), (1, 3), (-1, 0, 1), (-1, 0, 1),
                                 (-1, 0, F(1, 3)), (-1, 0, F(1, 3))):
    mat = ((m, h), (k, n))
    alpha = (a, b)
    t = F(1, 5)
    ki, xi = m*t*t/(2*(1-a*m*t*t/4)), t/(1-a*m*t*t/4)
    kj, xj = n*t*t/(2*(1-b*n*t*t/4)), t/(1-b*n*t*t/4)
    for sign in (-1, 1):
        assert delta(mat, alpha, t, sign) == (a-b)*ki*kj + sign*xi*xj*(h-k)
        for reverse in (False, True):
            c = coeffs(mat, alpha, sign, reverse)
            assert c[0] == (-1 if reverse else 1)*sign*(h-k)
            if h == k:
                f = (b-a)*(m*n + 2*h*h + sign*2*h*(m+n))/4
                assert c[1] == (-f if reverse else f)
            count += 1
print("Exact four-setting reconstructions with independent fifth checks:", count)
print("Two-order formula and loop coefficients passed, including all three branches.")

# Same single-axis mass coefficient m_i, different branches, no overlap h.
mat = ((1, 0), (0, 1))
alpha = (0, 1)
t = F(1, 2)
actions = loop(0, 1, t, 1)
costs = [run(mat, alpha, word)[0] for word in (actions, invert(actions))]
assert min(costs) < 0 < max(costs)
print("Galilean and hyperbolic directions, t=1/2, loop and inverse:", *costs)
assert costs == [F(1, 60), F(-1, 60)]
commands = tuple(product((0, 1), (F(1, 2), F(-1, 2), F(1, 3), F(-1, 3))))
for length in range(1, 4):
    assert all(run(mat, alpha, word)[0] >= 0 for word in product(commands, repeat=length))
for d in range(3, 15):
    rho = F(2, 2*d-3)
    assert 1-(d-2)*rho > 0 > 1-(d-1)*rho
    mat = tuple(tuple(F(1) if i == j else -rho for j in range(d)) for i in range(d))
    actions = [(i, F(1, 100)) for i in range(d)]
    assert run(mat, (1,)*d, actions)[0] < 0
    assert run(mat, (1,)*d, actions[:-1])[0] > 0
print("Length obstruction: 584 short words passed; all-axis violations for d=3..14.")

# Each two-direction restriction of H is positive definite. The full H is not.
H = tuple(tuple(F(1) if i == j else F(-3, 5) for j in range(3)) for i in range(3))
A = (1, 1, 1)
assert 1-H[0][1]**2 == F(16, 25)
assert sum(map(sum, H)) == F(-3, 5)


def gain_setting(g):
    return F(2*(g-1), g+1)


for gain in (256, 16, 4, 2):
    t = gain_setting(gain)
    d = (F(gain)+F(1, gain))/2-1
    e = run(H, A, [(i, t) for i in range(3)])[0]
    assert e == d*(4*d*d-12*d-15)/25
    assert (e < 0) == (gain in (4, 2))
    print("Three distinct positive launches, gain", gain, "endpoint", e)


def coarse_tests(scale, g, depth):
    """Finite sample supporting the all-length cone proof in the paper."""
    h = tuple(tuple(g[i][j]*scale[j] for j in range(3)) for i in range(3))
    alpha = tuple(F(1, x) for x in scale)
    t = gain_setting(256)
    totals = [0]*depth

    def visit(z, last, level):
        if level == depth:
            return
        for i, sign in product(range(3), (-1, 1)):
            if last == (i, -sign):
                continue
            w = step(h, alpha, z, i, sign*t)
            e, q = w
            p = [q[j]*scale[j] for j in range(3)]
            assert e >= 127 and e >= 32*z[0]
            assert 20*abs(sign*p[i]-e) <= e
            assert all(20*abs(p[j]) <= e for j in range(3) if j != i)
            assert step(h, alpha, w, i, -sign*t) == z
            totals[level] += 1
            visit(w, (i, sign), level+1)
    visit((F(0), (F(0),)*3), None, 0)
    assert totals == [6*5**i for i in range(depth)]
    return sum(totals)


G = ((1, F(1, 2), 0), (F(-1, 2), 1, 0), (0, 0, 1))
print("Reduced coarse words through length 5, indefinite H:", coarse_tests((1, 1, 1), H, 5))
print("Reduced coarse words through length 5, unequal scales and asymmetric H:",
      coarse_tests((1, 2, 1), G, 5))

# Verify the common quadratic identity on oblique directions of each branch.
hp = ((2, 1, 0), (1, 2, 1), (0, 1, 2))
num = 0
for a in (-1, 0, 1):
    for word in product(tuple(product(range(3), (F(1, 4), F(-1, 4)))), repeat=3):
        energy, q = run(hp, (a,)*3, word)
        quadratic = sum(hp[i][j]*q[i]*q[j] for i, j in product(range(3), repeat=2))
        assert energy >= 0 and 2*energy+a*energy*energy == quadratic
        num += 1
print("Oblique three-direction words preserving the common shell:", num)
print("All assertions passed. Data are synthetic.")

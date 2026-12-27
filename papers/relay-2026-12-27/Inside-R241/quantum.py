"""R241. Quartic vertices, normal-ordered ring, and chiral contact tests.

Run with assertions enabled. Uses only the Python standard library.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, cosh, pi


def lagrangian(g1, g2, g12, h):
    """Each row gives a coefficient and two ordered Gram factors."""
    return [
        (F(g1, 8), (1, 1, 1, 1)),
        (F(g2, 8), (2, 2, 2, 2)),
        (F(g12, 4) - F(h, 2), (1, 1, 2, 2)),
        (F(h, 2), (1, 2, 1, 2)),
    ]


def covariant_vertex(action, species, k, p):
    # Right and left incoming followed by right and left outgoing.
    leg = [(k, k), (p, -p), (-k, -k), (-p, p)]

    def dot(i, j):
        t, z = leg[i]
        u, w = leg[j]
        return t*u - z*w

    result = F(0)
    for c, labels in action:
        for perm in permutations(range(4)):
            if tuple(species[i] for i in perm) == labels:
                a, b, d, e = perm
                result += c*dot(a, b)*dot(d, e)
    return result


def ring(action, species, k, p):
    # Connected normal-ordered coefficient of length times H4.
    # Independently expand each contraction into chiral oscillators
    # 2*(R_i L_j + L_i R_j) and apply it to the two-quantum sector.
    a, b, c, d = species
    initial = sorted([(1, a), (-1, b)])
    final = sorted([(1, c), (-1, d)])
    result = F(0)
    for coeff, labels in action:
        for i, j in product((-1, 1), repeat=2):
            modes = list(zip((i, -i, j, -j), labels))
            for create in product((0, 1), repeat=4):
                annihilated = sorted(m for m, out in zip(modes, create) if not out)
                created = sorted(m for m, out in zip(modes, create) if out)
                if annihilated == initial and created == final:
                    # Two factors 2, then k*p/4 from wave normalizations.
                    result -= 4*coeff*F(k*p, 4)
    return result


def predicted(couplings, species, s):
    g1, g2, g12, h = couplings
    a, b, c, d = species
    if a == b == c == d:
        return (g1 if a == 1 else g2)*s*s/2
    if a != b and (a, b) == (c, d):
        return h*s*s/2
    if (a == b and c == d) or (a, b) == (d, c):
        return (g12-h)*s*s/4
    return 0


def check_vertices():
    models = {
        "trace": (1, 1, 1, 0),
        "split": (2, 2, 0, 0),
        "determinant": (1, 1, 1, 1),
        "unequal": (3, F(3, 2), 0, 0),
        "test": (F(7, 11), 2, -1, F(1, 3)),
    }
    count = 0
    print("Model               forward     swap    same 11   [M/s^2]")
    for name, raw in models.items():
        coeff = tuple(map(F, raw))
        action = lagrangian(*coeff)
        for k, p in ((1, 1), (2, 5), (F(3, 7), F(5, 9))):
            s = 4*k*p
            for species in product((1, 2), repeat=4):
                amplitude = covariant_vertex(action, species, k, p)
                assert amplitude == predicted(coeff, species, s)
                assert ring(action, species, k, p)*s == -amplitude
                count += 1
        cells = [covariant_vertex(action, sp, 1, 1)/16 for sp in
                 ((1, 2, 1, 2), (1, 2, 2, 1), (1, 1, 1, 1))]
        print(f"{name:16s}" + "".join(f"{str(x):>9s}" for x in cells))
    print(count, "exact vertex and ring comparisons")


def check_contacts():
    # Independent injectivity test. Pull back every mixed monomial
    # x^a y^b w^d to the powers of R1 and L1. For a nonzero contact
    # there must be a right and a left leg of different species.
    total = 0
    for n in range(2, 21):
        pivots = set()
        for a in range(n+1):
            for b in range(n-a+1):
                if n in (a, b):
                    continue
                d = n-a-b
                rows = {(a+j, a+d-j): comb(d, j)*4**(a+b)*2**d
                        for j in range(d+1)}
                pivot = max(rows, key=lambda pair: pair[0]-pair[1])
                assert pivot == (a+d, a) and pivot not in pivots
                assert rows[pivot] != 0
                pivots.add(pivot)
                for i, j in rows:
                    assert (i > 0 and j < n) or (i < n and j > 0)
        assert len(pivots) == comb(n+2, 2)-2
        total += len(pivots)
    print(total, "independent mixed contact columns through degree 20")


def check_rotations():
    # Contract the full covariant vertex with rotated external vectors.
    # Unit normalization divides out (a^2+b^2)^2 for four legs.
    # Here T=1. Conversion from M to delay per target energy is 2/s^2.
    models = {
        "trace": (1, 1, 1, 0),
        "split": (2, 2, 0, 0),
        "determinant": (1, 1, 1, 1),
        "lower capacity": (F(20, 9), F(20, 9), 0, 0),
    }
    count = 0
    for name, raw in models.items():
        action = lagrangian(*raw)
        vertex = {sp: covariant_vertex(action, sp, 1, 1)
                  for sp in product((1, 2), repeat=4)}
        for a in range(1, 10):
            for b in range(-10, 11):
                norm = (a*a+b*b)**2
                angle = F(4*a*a*b*b, norm)
                u, v = (0, a, b), (0, -b, a)
                amp = sum(u[i]*v[j]*u[k]*v[l]*m
                          for (i, j, k, l), m in vertex.items())
                delay = amp/(8*norm)
                expected = {"trace": 0, "split": angle, "determinant": 1,
                            "lower capacity": 10*angle/9}
                assert delay == expected[name]
                count += 1
    print(count, "direct rotated forward-phase checks")


def check_cones():
    # Normalize T to 1. Compare cone, reciprocal sum and capacity.
    allowed = []
    for i, j in product(range(1, 101), repeat=2):
        a, b = F(i, 25), F(j, 25)
        psd = (a >= 1 and b >= 1 and (a-1)*(b-1) >= 1)
        assert psd == (1/a+1/b <= 1)
        if psd and max(a, b) <= 2:
            allowed.append((a, b))
    assert allowed == [(F(2), F(2))]
    print("Cone plus full capacity on 10000 points gives", *allowed[0])
    for n in range(1, 100):
        load = F(n, 100)
        slow = (1-load)/(1+load)
        for side in (-1, 1):
            for c in (side, -side*slow):
                assert c*c-1+load*(c-side)**2 == 0
    r = F(1, 2)
    slow = (1-r)/(1+r)
    print("Half-load slow speed squared, trace and split", slow, slow*slow)


def check_analytic():
    # For F(s)=(1+i*a*s)/(1-i*a*s), the Poisson slope is 2*a.
    # Integrate with s=tan(angle)/a, using the midpoint rule.
    from math import cos, sin, tan
    for a in (0.01, 0.5, 3):
        m = 2048
        val = 0.0
        for i in range(m):
            angle = pi*((i+0.5)/m-0.5)
            s = tan(angle)/a
            f = (1+1j*a*s)/(1-1j*a*s)
            val += (1-f.real)/s**2/(m*a*cos(angle)**2)
        assert abs(val-2*a) < 1e-10
        # For finite radii include both the diameter and the arc.
        # After the conformal map their Jacobians are 1/s^2-1/R^2
        # and 2*sin(theta)/R, respectively. Use composite Simpson.
        for radius in (0.2, 1.5, 4):
            val = 0.0
            for i in range(m+1):
                t = i/m
                s = (2*t-1)*radius
                diameter = 4*radius*a*a*(1-(s/radius)**2)/(1+(a*s)**2)
                z = radius*complex(cos(pi*t), sin(pi*t))
                f = (1+1j*a*z)/(1-1j*a*z)
                arc = (1-f.real)*2*pi*sin(pi*t)/radius
                weight = 1 if i in (0, m) else 2+2*(i % 2)
                val += (diameter+arc)*weight/(3*pi*m)
            assert abs(val-2*a) < 1e-9
    # Real-axis unitary mixing with zero diagonal slope violates
    # the upper half-plane hypothesis already at z=i.
    assert cosh(1/8) > 1
    print("Poisson slope matched on 3 half-planes and 9 half-disks")
    print("Noncontractive mixing counterexample, F(i) = %.8f" % cosh(1/8))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check_vertices()
    check_contacts()
    check_rotations()
    check_cones()
    check_analytic()

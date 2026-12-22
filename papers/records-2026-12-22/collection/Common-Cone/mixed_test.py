"""Exact scalar and gauge shear tests. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def J(x):
    return x[2:]+neg(x[:2])


def basis(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


# Four scalars and two gauge pairs. Each spatial row has four entries.
# L is given on A < B. In particular L_01^T J L_23 = 2.
L = {(0, 1): (1, 0, 0, 0), (0, 2): (0, 1, 0, 1),
     (0, 3): (-1, 1, 1, 0), (1, 2): (0, 1, -1, 2),
     (1, 3): (0, -1, 0, 1), (2, 3): (1, 0, 2, -1)}
R = {ab: neg(J(v)) for ab, v in L.items()}
sample = ((1, -2, 3, 1), (2, 1, 0, 1), (0, 1, 2, -1), (1, 0, 1, 1),
          (1, 2, 1, -1), (0, -1, 2, 3), (2, 1, 0, -1))
axes = basis(3)
tilted = tuple(tuple(Q(x, 3) for x in row)
               for row in ((1, 2, 2), (2, 1, -2), (-2, 2, -1)))


def minor(k, omit):
    # Signed volume of the remaining three scalar gradients.
    a, b, c = [i for i in range(4) if i != omit]
    return (-1)**omit*sum(k[i][a]*(k[i-2][b]*k[i-1][c]-k[i-2][c]*k[i-1][b])
                         for i in range(3))


def shear(z, form, half):
    q, k, v = z[0], z[1:4], z[4:]
    p = [q[a]+form*minor(k, a) for a in range(4)]
    shifted = []
    for i in range(3):
        x, y = k[i-2], k[i-1]
        # 1/2 eps_ijk L_AB k_j^A k_k^B with the two orientations combined.
        omega = tuple(sum(row[s]*(x[a]*y[b]-x[b]*y[a])
                          for (a, b), row in L.items()) for s in range(4))
        shifted.append(add(v[i], omega))
        mid = add(v[i], tuple(half*t for t in omega))
        for (a, b), r in R.items():
            w = dot(r, mid)
            p[a] += k[i][b]*w
            p[b] -= k[i][a]*w
    return (tuple(p),)+k+tuple(shifted)


def current(z):
    q, k, v = z[0], z[1:4], z[4:]
    return tuple(dot(q, k[i])+dot(v[i-2], J(v[i-1])) for i in range(3))


def gradient(z, transform):
    # H = ||shear(z)||^2 / 2 has degree <= 2 in each single variable.
    # The centred derivative at unit step is therefore exact.
    def twice_energy(i, e):
        y = transform(z[:i]+(add(z[i], e),)+z[i+1:])
        return sum(dot(r, r) for r in y)
    return tuple(tuple(Q(twice_energy(i, e)-twice_energy(i, neg(e)), 4)
                       for e in basis(4)) for i in range(7))


def rotate(z, frame):
    def rows(block):
        return tuple(tuple(dot(n, col) for col in zip(*block)) for n in frame)
    return (z[0],)+rows(z[1:4])+rows(z[4:])


def K(y):
    # j_n = y^T K y / 2 on y = (q, k_n, V_u, V_v), n x u = v.
    return y[4:8]+y[:4]+J(y[12:])+neg(J(y[8:12]))


def plane(z, transform, valid):
    # In the oriented frame, freeze k_u, k_v, V_n and vary all other slots.
    def image(y):
        data = (y[:4], y[4:8], *z[2:5], y[8:12], y[12:])
        out = transform(data)
        return sum(out, ())

    zero = (0,)*16
    offset = image(zero)
    unit = basis(16)
    columns = [add(image(e), neg(offset)) for e in unit]
    # At most quadratic in these slots: each cubic term is a determinant
    # with a single moving spatial row. Check every pure and mixed second
    # difference of the full map, including the three frozen output rows.
    for i, j in combinations_with_replacement(range(16), 2):
        check(image(add(unit[i], unit[j])) == add(offset, add(columns[i], columns[j])),
              "affine restriction")
    check(all(not any(c[8:20]) for c in columns), "fixed output rows")
    T = [c[:8]+c[20:] for c in columns]  # stored by columns
    preserves = all(dot(t, K(u)) == dot(e, K(f))
                    for t, e in zip(T, unit) for u, f in zip(T, unit))
    check(preserves == valid, "T^T K T = K")
    # By the affine check the exact restricted Hessian is P = T^T T.
    P = [tuple(dot(t, u) for u in T) for t in T]
    def symbol(y):
        return K(tuple(dot(row, y) for row in P))
    check(all(symbol(symbol(e)) == e for e in unit) == valid, "(KP)^2 = I")


def run(form, half):
    def transform(z):
        return shear(z, form, half)
    valid = half == Q(1, 2)
    out = transform(sample)
    residual = add(current(out), neg(current(sample)))
    flux_error = add(current(gradient(sample, transform)), neg(current(sample)))
    check((not any(residual)) == valid, "momentum")
    check((not any(flux_error)) == valid, "Hamiltonian flux")
    for frame in (axes, tilted):
        z = rotate(sample, frame)
        check(transform(z) == rotate(out, frame), "rotation covariance")
        plane(z, transform, valid)
    return residual, flux_error


if __name__ == "__main__":
    check(dot(L[0, 1], J(L[2, 3])) == 2, "non-isotropic coupling")
    check(tuple(tuple(dot(a,b) for a in tilted) for b in tilted) == axes, "frame")
    n, u, v = tilted
    check(tuple(n[i-2]*u[i-1]-n[i-1]*u[i-2] for i in range(3)) == v, "orientation")
    check(any(minor(sample[1:4], a) for a in range(4)), "active four-form")
    for form in (0, Q(2, 3)):
        run(form, Q(1, 2))
    print("PASS  Four scalars, two gauge pairs, non-isotropic coupling. Momentum and flux.")
    print("PASS  With and without four-form, normals (1,0,0), (1,2,2)/3.")
    print("PASS  All 136 affine differences per screen, T^T K T = K, (KP)^2 = I.")
    dj, df = run(Q(2, 3), 0)
    check(dj == (-16, 16, -16) and df == (Q(5564, 9), Q(3316, 3), -1340), "control")
    print("PASS  Omitting Omega/2 breaks both screen identities.")
    print("      Momentum defect", *dj, "  flux defect", *df)

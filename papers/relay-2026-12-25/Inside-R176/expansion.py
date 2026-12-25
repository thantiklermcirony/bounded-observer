"""Exact finite probes accompanying Expansion.md. Python 3 standard library."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from random import Random


def rank(rows):
    """Sparse rational row reduction."""
    basis = {}
    for source in rows:
        row = {i: F(x) for i, x in enumerate(source) if x}
        while row:
            pivot = min(row)
            coeff = row[pivot]
            if pivot not in basis:
                basis[pivot] = {j: v / coeff for j, v in row.items()}
                break
            for j, v in basis[pivot].items():
                d = row.get(j, 0) - coeff * v
                if d:
                    row[j] = d
                else:
                    row.pop(j, None)
    return len(basis)


d = range(3)
pairs = list(combinations_with_replacement(d, 2))
axes = [tuple(int(i == j) for j in d) for i in d]
I = tuple(axes)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def vec_cross(a, b):
    return tuple(a[i - 2]*b[i - 1] - b[i - 2]*a[i - 1] for i in d)


def matrix(fun):
    return tuple(tuple(fun(i, j) for j in d) for i in d)


def outer(x):
    return matrix(lambda i, j: x[i] * x[j])


def tr(a):
    return sum(a[i][i] for i in d)


def lin(*terms):
    return matrix(lambda i, j: sum(c * a[i][j] for c, a in terms))


def mv(a, v):
    return tuple(dot(row, v) for row in a)


def mm(a, b):
    return matrix(lambda i, j: sum(a[i][k]*b[k][j] for k in d))


def P(a):
    return lin((tr(a), I), (-2, a))


def Q(a):
    return tr(mm(a, a)) - F(1, 2) * tr(a)**2


def cross(a, b):
    ab = mm(a, b)
    num = lin((1, ab), (1, mm(b, a)), (-tr(a), b), (-tr(b), a),
              (tr(a)*tr(b) - tr(ab), I))
    return lin((F(1, 2), num))


def multi(degree):
    return [m for m in product(range(degree+1), repeat=3) if sum(m) == degree]


def metric_profiles():
    # Rows are images of individual basis polynomials, ignoring the common 1/2.
    h5 = [(ij, m) for ij in pairs for m in multi(5)]
    s3 = [(ij, m) for ij in pairs for m in multi(3)]
    v2 = [(j, m) for j in d for m in multi(2)]
    ds = []
    for (i, j), m in s3:
        row = [0]*len(v2)
        for r, t in {(i, j), (j, i)}:
            if m[r]:
                p = tuple(m[w] - int(w == r) for w in d)
                row[v2.index((t, p))] += m[r]
        ds.append(row)
    cs = []
    for (c, e), m in h5:
        row = [0]*len(s3)
        for r, t in {(c, e), (e, c)}:
            for k, l in product(d, repeat=2):
                mult = m[k] * (m[l] - int(k == l))
                if not mult:
                    continue
                p = tuple(m[w] - int(w == k) - int(w == l) for w in d)
                x = vec_cross(axes[k], axes[r])
                y = vec_cross(axes[l], axes[t])
                for i, j in pairs:
                    if x[i]*y[j]:
                        row[s3.index(((i, j), p))] += mult*x[i]*y[j]
        cs.append(row)
    assert all(dot(row, col) == 0 for row in cs for col in zip(*ds))
    assert rank(ds) == 18 and rank(cs) == len(s3) - rank(ds) == 42
    print("Quintic metric to cubic Einstein perturbation: rank 42 of 60")
    print("Cubic divergence: rank 18 of 18, composition zero, image = kernel")


# Five independent traceless symmetric directions.
tf = [lin((1, outer(axes[k])), (-1, outer(axes[2]))) for k in (0, 1)]
tf += [matrix(lambda i, j: int({i, j} == {r, t}))
       for r, t in pairs if r != t]


def tests(m):
    # Test n.(E cross P(xx^t)).m = 0, x perpendicular to m and n.
    rows = []
    for x in product((-1, 0, 1), repeat=3):
        if dot(x, x) and not dot(x, m):
            for n in (m, vec_cross(m, x)):
                rows.append([dot(n, mv(cross(e, P(outer(x))), m)) for e in tf])
            axial = lin((3, outer(m)), (-dot(m, m), I))
            assert mv(cross(axial, P(outer(x))), m) == tuple(
                -dot(m, m)*v for v in mv(outer(x), m))
    return rows


def mixed_probes():
    rows = tests(axes[2])
    assert rank(rows) == 4
    assert rank(rows + tests(axes[1])) == 5
    ms = axes + [(1, 1, 0), (0, 1, 1)]
    gradient = [[v*t for v in m for t in row] for m in ms for row in tests(m)]
    assert rank(gradient) == 15
    print("Traceless mixed slot, one normal: rank 4/5, axial null checked")
    print("Two independent normals: rank 5/5")
    print("Gradient slot linear in normal, five normals: rank 15/15")


def algebra():
    rng = Random(176)
    def number():
        return F(rng.randint(-7, 7), rng.randint(1, 5))

    def sym():
        x = {(i, j): number() for i, j in pairs}
        return matrix(lambda i, j: x[min(i, j), max(i, j)])

    count = 0
    for zero_b in (False, True):
        while count < (40 if zero_b else 20):
            a, sig, c, da, ds, dc = [number() for _ in range(6)]
            if not a or not c:
                continue
            if zero_b:
                sig = -1 / a
                ds = sig**2 * da
                dc = -3 * sig * c * da
            b = 1 + a*sig
            db = sig*da + a*ds
            if not b and not zero_b:
                continue
            U, V, dU, dV = [sym() for _ in range(4)]
            Z = lin((1, V), (a, U))
            X = lin((1, U), (sig, Z))
            dX = lin((b, dU), (sig, dV), (sig*da, U), (ds, Z))
            assert cross(I, P(X)) == X
            A = lin((c, P(X)))
            dA = lin((dc, P(X)), (c, P(dX)))
            Fu = lin((b, A), (a, I))
            Fy = lin((sig, A), (1, I))
            dFu = lin((b, dA), (db, A), (da, I))
            dFy = lin((sig, dA), (ds, A))
            flux = lin((1, cross(Fy, dFu)), (-1, cross(Fu, dFy)))
            delta = ds - sig**2 * da
            target = lin((c*b, dU), (c*sig, dV), (da, I),
                         (dc + 3*c*sig*da, X), (c*delta, Z),
                         (-delta, cross(A, A)))
            assert flux == target
            # Directly recompute the flux after a varying surface multiplier.
            w, dw = number(), number()
            lhs = lin((1, cross(lin((w, Fy)), lin((w, dFu), (dw, Fu)))),
                      (-1, cross(lin((w, Fu)), lin((w, dFy), (dw, Fy)))))
            assert lhs == lin((w*w, target))
            if b:
                T = lin((1, U), (sig / b, V))
                assert b*(tr(Z) - c*Q(X)) == tr(V) + a*b*tr(T) - c*b**3*Q(T)
                assert b*ds - sig*db == delta
                assert da*b + a*db == da*b*b + a*a*delta
            else:
                assert (tr(Z)-c*Q(X))/a == tr(U) + tr(V)/a - (c/a**3)*Q(V)
                assert dc*a - 3*c*da == 0
            count += 1
    print("40 exact shear, current, rescaling and normal-form probes")
    print("20 regular and 20 exceptional b = 0, including noncommuting tensors")


def matched_states():
    # q = 2, zero gradients. Each family holds phi and q fixed.
    q = F(2)
    tau = F(2)
    ys = []
    sets = []
    for C in (F(-1, 2), F(1, 2)):
        # M = -q^2/4 + C |k|^2/2, so M_q M_k = -(C/2) q k.
        M, Mq = -q*q/4, -q/2
        data = []
        for j in (1, 2, 3):
            w = 2*C*j
            y = -M/3 - C*w*w/2
            alpha = w - tau*y
            W = lin((alpha, I), (tau*y, I))
            assert 3*y - C*Q(W) + M == 0
            Fu = lin((C, P(W)))
            Fy = lin((1, I), (tau, Fu))
            assert tr(Fy) != 0
            factor = 1 + y*y  # regular multiplier at this state
            L = tr(lin((factor, Fu))) / (2*factor*Mq)
            data.append((y, L*L))
            z = tr(Fu)/tr(Fy)
            assert C/(1 + tau*C*w)**2 == C*(1 - tau*z)**2
        sets.append(data)
        if C < 0:
            ys = [y for y, _ in data]
    # Case II, F = tr u + tr Y - Q(Y) + q.
    second = []
    # Case III, F = tr(Y - u) + |tf(Y - u)|^2 + q.
    third = []
    for y in ys:
        alpha = -y - y*y/2 - q/3
        assert 3*alpha + 3*y - Q(lin((y, I))) + q == 0
        assert 1 + y
        second.append((y, (F(tr(I), 2))**2))
        alpha = y + q/3
        assert 3*(y-alpha) + q == 0
        third.append((y, (F(-tr(I), 2))**2))
    sets.extend((second, third))
    labels = ["I, Einstein sign", "I, opposite sign", "II", "III"]
    for label, data, target in zip(labels, sets, (F(9, 4), F(-9, 4), 0, 0)):
        for i, j in ((0, 1), (1, 2), (0, 2)):
            dy = data[i][0] - data[j][0]
            dl2 = data[i][1] - data[j][1]
            assert dy and dl2/dy == target
        print("Synthetic", label, "slope", target, "at three matched states")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use ordinary Python with assertions enabled")
    metric_profiles()
    mixed_probes()
    algebra()
    matched_states()
    print("PASS for finite algebra only. The analytic induction is a written proof.")

"""R514. Three-site alignment and five-site cone controls, synthetic only.

Run with Python 3.11 and NumPy, assertions enabled, one OpenBLAS thread.
The variable c changes the hypothetical cross table, never a quantum gate.
"""
from itertools import product
from math import atan2, cos, pi, sin, sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")

TOL = 2e-10


def check(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=0.)


def tau(a):
    z = np.trace(a) / len(a)
    assert abs(z.imag) < TOL
    return float(z.real)


def adj(u, a):
    return u @ a @ u.conj().T


def tensor(*factors):
    t = factors[0]
    for f in factors[1:]:
        t = np.kron(t, f)
    return t


def positive(a):
    check(a, a.conj().T)
    check(tau(a), 1.)
    eig = np.linalg.eigvalsh(a)
    assert eig[0] > -TOL
    return eig


# Matrix coordinates i,j,k with neutral I, normalized trace and G/b = tau(AB).
I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
P = dict(zip("IXYZ", (I, X, Y, Z)))
words = ["".join(k) for k in product(P, repeat=3)]
basis = np.array([tensor(*(P[a] for a in s)) for s in words])
W, Zi, Zj, Zk = [basis[words.index(s)] for s in ("III", "ZII", "IZI", "IIZ")]
triples = np.array(["I" not in s for s in words])
ix, iz = [words.index(s) for s in ("ZXZ", "ZZZ")]


def coords(a):
    x = np.einsum("aij,ji->a", basis, a) / 8
    check(x.imag, 0.)
    check(np.einsum("a,aij->ij", x.real, basis), a)
    return x.real


def ry(t):
    return cos(t/2)*I - 1j*sin(t/2)*Y


def proj(z, sign=1):
    return (np.eye(len(z)) + sign*z) / 2


def split(z, v):
    return adj(proj(z), v) - adj(proj(z, -1), v)


def preparations(t=.5, skew=0., wrong=False, signs=(1, 1, 1, 1)):
    """Prepare q,p by two distinct pair gates acting on positive pair sources.

    t is the X component of the second C axis. The wrong control flips
    the Z component of the second D axis. Skew rotates D's first axis.
    """
    ei, ek, ex, ez = signs
    i, k = ei*Zi, ek*Zk
    r = sqrt(max(0., 1-t*t))
    zsign = -ez if wrong else ez
    rc = [ry(atan2(ex, 0)), ry(atan2(ex*t, ez*r))]
    rd = [ry(atan2(-ex*cos(skew), ez*sin(skew))), ry(atan2(-ex*t, zsign*r))]
    uc = sum(tensor(u, proj(ek*Z, s)) for u, s in zip(rc, (1, -1)))
    ud = sum(tensor(proj(ei*Z, s), u) for u, s in zip(rd, (1, -1)))
    for u in (uc, ud):
        check(u @ u.conj().T, np.eye(4))
        check(np.linalg.det(u), 1.)
    gc, gd = tensor(I, uc), tensor(ud, I)
    q0 = (W+i) @ (W+Zj)
    p0 = (W+k) @ (W+Zj)
    q, p = adj(gc, q0), adj(gd, p0)
    for a in (q0, p0, q, p):
        check(positive(a), [0.]*6+[4.]*2)
    # Compute both controlled observables again directly in their pair charts.
    c = tensor(I, ex*X, proj(ek*Z)) + tensor(I, ex*t*X+ez*r*Z, proj(ek*Z, -1))
    d = (tensor(proj(ei*Z), -ex*cos(skew)*X+ez*sin(skew)*Z, I)
         + tensor(proj(ei*Z, -1), -ex*t*X+zsign*r*Z, I))
    check(c, adj(gc, Zj))
    check(d, adj(gd, Zj))
    check(q, W+i+c+split(i, c))
    check(p, W+k+d+split(k, d))
    # Remove any accidental need for overlapping gates to commute.
    alt = gc @ tensor(I, np.diag([1j, -1j]), I)
    check(adj(alt, q0), q)
    if t == .5 and not skew and not wrong:
        assert np.linalg.norm(alt @ gd - gd @ alt) > .5
    a, b = coords(q), coords(p)
    check(a @ b, tau(q @ p))
    return a, b


def pieces(a, b):
    ab = a*b
    other = ab[~triples].sum()
    check(ab[triples].sum(), ab[ix]+ab[iz])
    return other, ab[ix], ab[iz]


def alignment():
    a, b = preparations()
    lo, cx, cz = pieces(a, b)
    check([lo, cx, cz], [-1/8, -1/16, 3/16])
    check(a @ b, 0.)
    check(basis.reshape(64, 64) @ basis.reshape(64, 64).conj().T / 8, np.eye(64))
    print("Three sites. Positive rank-two inputs rotated by explicit pair gates.")
    print("Pairing / b: lower words -1/8, ZXZ -1/16, ZZZ +3/16.")
    print("Assumed triple cosine c     pairing / b     distance / sqrt(b)")
    for c in (-1., 0., .9, .999, 1.):
        # Realize the two formal triple directions in an auxiliary plane.
        u, v = np.array([1., 0.]), np.array([c, sqrt(1-c*c)])
        z = lo + (cx+cz)*(u @ v)
        check(z, (c-1)/8)
        check(np.linalg.norm(u-v)**2, -16*z)
        if c < 1:
            assert z < 0 < (1+z/8)/2  # A legitimate offset alone is too weak.
        print(f"{c:20.3f}        {(c-1)/8:10.6f}        {np.linalg.norm(u-v):9.6f}")

    # Check the overlapping phase-gate orders on the middle site's X.
    u = (W-1j*(Zi @ Zj))/sqrt(2)
    v = (W-1j*(Zj @ Zk))/sqrt(2)
    x = tensor(I, X, I)
    check(adj(u, x), tensor(Z, Y, I))
    for first, last in ((u, v), (v, u)):
        check(adj(last, adj(first, x)), -tensor(Z, X, Z))

    # Independent label flips cancel cross terms between distinct words
    # in the two states, even if their hypothetical overlaps are unknown.
    tables = [np.outer(*preparations(signs=s)) for s in product((-1, 1), repeat=4)]
    check(np.mean(tables, axis=0), np.diag(a*b))
    # A single pair does not force equality if c_X and c_Z can differ.
    # Exchanging X and Z by a common proper rotation restores the constraint.
    had = tensor(I, (X+Z)/sqrt(2), I)
    rotate = lambda v: coords(adj(had, np.einsum("a,aij->ij", v, basis)))
    check(pieces(rotate(a), rotate(b)), [lo, cz, cx])
    check([lo-cx+cz, lo-cz+cx], [1/8, -3/8])
    for c1, c2 in product(np.linspace(-1., 1., 41), repeat=2):
        scores = (lo+cx*c1+cz*c2, lo+cz*c1+cx*c2)
        eps = max(0., -min(scores))
        assert max(1-c1, 1-c2) <= 8*eps+TOL
    print("Both phase-gate orders give -ZXZ. All 16 label flips cancel cross terms.")
    print("Unequal cosines (-1,+1) give +1/8 in one test and -3/8 after exchange.")

    # Wrong Z sign reverses the witness. Vary both second axes along
    # the symmetric one-parameter family to find its strongest coefficient.
    other, ax, az = pieces(*preparations(wrong=True))
    check([other, ax+az], [.25, -.25])
    slopes = []
    for t in np.linspace(-1, 1, 81):
        other, ax, az = pieces(*preparations(t))
        check([other, ax+az], [-t*(1-t)/2, t*(1-t)/2])
        slopes.append(ax+az)
    check(max(slopes), .125)
    print("Wrong Z sign gives (1-c)/4. Peak slope on 81 symmetric settings is 1/8.")

    eps = 1e-4
    print("Allowed negativity / b = 0.0001. Error angle in radians, then bound on 1-c.")
    for skew in (0., .01, .05, .1):
        other, ax, az = pieces(*preparations(skew=skew))
        gap, slope = 1-cos(skew), (1-cos(skew-pi/3))/4
        check([other+ax+az, ax+az], [gap, slope])
        bound = (gap+eps) / slope
        check(other + (ax+az)*(1-bound), -eps)
        print(f"{skew:.3f}    {bound:.8f}")


def cap():
    n, b = 32, 1/16
    unit = np.eye(n)
    rng = np.random.default_rng(514)

    def random_unitary(size):
        a = rng.normal(size=(size, size)) + 1j*rng.normal(size=(size, size))
        return np.linalg.qr(a)[0]

    def record():
        # Convex combinations of two rank-eight states with random eigenbases.
        u = random_unitary(n)[:, :8]
        v = random_unitary(n)[:, :8]
        h = rng.uniform()
        return 4*(h*(u @ u.conj().T)+(1-h)*(v @ v.conj().T))

    def admissible(a):
        eig = positive(a)
        assert eig[-1] <= 4 + TOL
        assert np.count_nonzero(eig > TOL) >= 8
        assert b*tau(a @ a) <= .25+TOL

    def circ(a, d):
        return (a @ d+d @ a)/2

    def j(a, d, theta):
        ta, td = tau(a), tau(d)
        aa, dd = a-ta*unit, d-td*unit
        return b*(tau(a @ d)*unit+ta*dd+td*aa+
                  theta*(circ(aa, dd)-tau(aa @ dd)*unit))

    def pair(a):
        return 4*tensor(a, np.eye(8))

    first = pair(tensor(proj(Z), proj(Z)))
    admissible(first)
    check(np.linalg.matrix_rank(first), 8)
    impossible = 8*tensor(proj(Z), proj(Z), proj(Z), np.eye(4))
    check(tau(impossible), 1.)
    check(np.linalg.matrix_rank(impossible), 4)
    assert np.linalg.eigvalsh(impossible)[-1] == 8
    check(n*b, 2.)
    for h in (0., .5, 1.):
        x = np.diag([1., -1., 0., 0.]*8)
        z = x @ x - .5*unit
        op = lambda u,v: j(u, v, h)/b
        xx = op(x, x)
        defect = op(xx, xx)-op(x, op(x, xx))
        check(defect, h*(1-h*h)*z/2)
        if h == .5:
            check(np.linalg.norm(defect, 2), 3/32)

    witness = np.diag([4.]+[(n-4)/(n-1)]*(n-1))
    admissible(witness)
    for r in (-2., 0., .1, 1., 100.):
        bad = r*witness+j(witness, witness, 1.)
        check(bad[0, 0]-4*tau(bad), 21/31)

    count = 0
    for trial in range(100):
        # Full random pair probes test the chart identity, including
        # noncommuting states. The branch trials use the full 32-level cone.
        r, s = [adj(random_unitary(4), np.diag([1., 0., 0., 0.])) for _ in range(2)]
        check(j(pair(r), pair(s), 1.), 4*b*pair(circ(r, s)))
        check(b*tau(pair(r) @ pair(s)), 4*b*np.trace(r @ s))
        a, d = (first, first) if trial == 0 else (record(), record())
        e, u = record(), random_unitary(n)
        for f in (a, d, e, adj(u, a)):
            admissible(f)
        for theta in (0., .5, 1.):
            signed = j(a, d, theta)
            if theta == 1.:
                check(signed, b*circ(a, d))
            check(tau(signed), b*tau(a @ d))
            check(tau(signed @ e), tau(a @ j(d, e, theta)))
            check(adj(u, signed), j(adj(u, a), adj(u, d), theta))
            assert np.linalg.norm(signed, 2) <= 1+TOL
            plus, minus = (unit+signed)/2, (unit-signed)/2
            check(plus+minus, unit)
            check(plus-minus, signed)
            check(tau(plus)+tau(minus), 1.)
            for branch in (plus, minus):
                prob = tau(branch)
                assert 3/8-TOL <= prob <= 5/8+TOL
                admissible(branch/prob)
                count += 1
    assert count == 600
    print("\nFive sites. N=32, b=1/16, N*b=2.")
    print("Minimum permitted rank 8. Three sharp site outcomes have rank at most 4.")
    print("Face bound violated by 21/31. At theta=1/2 the unscaled defect norm is 3/32.")
    print("100 pair chart checks, 100 input pairs, 3 products, 600 normalized branches passed.")


if __name__ == "__main__":
    alignment()
    cap()
    print("All checks passed. Synthetic calculations only.")


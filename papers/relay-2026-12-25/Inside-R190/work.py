"""Work.md. Rational bounds and independent finite scattering checks."""
from fractions import Fraction as F
from math import sqrt

if not __debug__:
    raise RuntimeError("Keep assertions on.")

eps = F(1, 4096)
eta = F(1, 10**6)
gain = F(99, 101)
dmin = F(98, 100)
memerr = F(21, 10000)
relerr = F(6, 1000)


def flux_error(c):
    # 32 <= kappa <= 34, sqrt(kappa * ell_0) >= 10
    return (2*c + 2*eps)/320 + (2*c + eps)/1024


assert F(32*16, 5) > 100 and eps/1024 < eta
assert flux_error(F(1, 4)) < memerr
assert F(71, 100)**2 > F(1, 2)
assert flux_error(F(71, 100)) < relerr
for k in (F(32), F(34)):
    d2 = 1/(1+((k+1024/k)/F(1584, 5))**2)
    assert dmin**2 < d2 <= gain**2
assert F(3, 4)+F(1, 32) < F(13, 16) < F(7, 8)
assert 8+F(1, 32) < 8+F(1, 16)
assert F(13, 16)-F(1, 2) > F(1, 32)+eps

# If S <= .989, the memory cannot reach .955.
assert F(9945, 10000)**2 > F(989, 1000)
assert ((gain*F(9945, 10000)+memerr)/(1-eta))**2 < F(955, 1000)


def release(S, gamma, root, threshold):
    """A lower rational bound, using a rational underestimate of sqrt(weight)."""
    assert F(1, 4) <= gamma < F(1, 2)
    slope = 2/gamma-2*gamma-3
    assert slope > 0
    weight = (10*S-9-25*eps-2*gamma)/slope - (1+eps)**2/64
    assert weight > root**2 and dmin*root > relerr
    prob = ((dmin*root-relerr)/(1+eta))**2
    assert prob > threshold
    print("S >= %.5f: accepted weight > %.6f, charge > %.6f"
          % (float(S), float(root**2), float(threshold)))


release(F(989, 1000), F(1, 3), F(278, 1000), F(7, 100))
release(F(99998, 100000), F(9, 20), F(39, 100), F(14, 100))


def solve(a, rhs):
    """Small dense solve with partial pivoting. No numerical package."""
    rows = [list(row)+[r] for row, r in zip(a, rhs)]
    for j in range(3):
        k = max(range(j, 3), key=lambda r: abs(rows[r][j]))
        rows[j], rows[k] = rows[k], rows[j]
        assert abs(rows[j][j]) > 1e-10
        rows[j] = [v/rows[j][j] for v in rows[j]]
        for i in range(3):
            if i != j:
                rows[i] = [v-rows[i][j]*w for v, w in zip(rows[i], rows[j])]
    return [r[-1] for r in rows]


def test(a, t, k2):
    # h w = 0.  E = 3+a.  Choose h(Uw) to put the input at zero detuning.
    # All a at t=0, plus a=2 at both settings.  For a=2 the three-channel
    # operator agrees with the target after subtracting the incident energy.
    b = 1-2*t/5
    assert abs(a-4*t/5-b*a) < 1e-14
    hfirst = 3+a-.75-t/5-b/a
    assert hfirst > 0
    g = ((hfirst+.75+t/5-3-a, b, 0),
         (b, -a+4*t/5, 0), (0, 0, -a))
    mu = g[0][0]+g[1][1]
    launch = (a/sqrt(1+a*a), 1/sqrt(1+a*a), 0)
    k = sqrt(k2)
    # Matrix square root on the two-mode pair by spectral interpolation.
    ks = [[(k if i == j else 0)+(sqrt(k2-mu)-k)*g[i][j]/mu
           for j in range(3)] for i in range(3)]
    ks[2][2] = sqrt(k2+a)
    for i in range(3):
        assert abs(sum(g[i][j]*launch[j] for j in range(3))) < 1e-12
        for j in range(3):
            assert abs(sum(ks[i][l]*ks[l][j] for l in range(3))+g[i][j]
                       - k2*(i == j)) < 1e-9
    w = (0, 1, -1)
    L = [[3.2*(i == j)+(320-3.2)*w[i]*w[j]/2
          for j in range(3)] for i in range(3)]
    A = [[x-1j*y for x, y in zip(row, rowk)] for row, rowk in zip(L, ks)]
    rhs = [-sum(z.conjugate()*u for z, u in zip(row, launch)) for row in A]
    v = solve(A, rhs)
    assert max(abs(sum(z*y for z, y in zip(row, v))-r)
               for row, r in zip(A, rhs)) < 1e-10
    flux = sum(v[i].conjugate()*ks[i][j]*v[j] for i in range(3) for j in range(3))
    assert abs(flux-k) < 1e-10
    release_flux = ks[2][2]*abs(v[2])**2/k
    hit = 1024+13/16 <= k2+a <= 1024+8+1/16
    return release_flux if hit else 0.0


copies = []
cases = 0
for i in range(101):
    a = .75+i/80
    assert abs((2*a+1)**2/(5*(1+a*a))-(1-(2-a)**2/(5*(1+a*a)))) < 1e-14
    for k2 in (1024., 1024.+1/64, 1024.+1/32):
        for t in ((0., .5) if i == 100 else (0.,)):
            p = test(a, t, k2)
            cases += 1
            if i == 0:
                assert p == 0
            if i == 100:
                assert p > .14
                copies.append(p)
print("Finite contacts checked: %d. Ring and budget-5 charge: %.6f to %.6f."
      % (cases, min(copies), max(copies)))

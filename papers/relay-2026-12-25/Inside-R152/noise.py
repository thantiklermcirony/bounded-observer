"""Exact finite checks for Noise.md. Python standard library only."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod
from random import Random


def determinant(m, unsigned=False):
    n = len(m)
    acc = Q(0)
    for p in permutations(range(n)):
        parity = 0 if unsigned else sum(p[i] > p[j] for i, j in combinations(range(n), 2))
        acc += (-1)**parity * prod(m[i][p[i]] for i in range(n))
    return acc


def transform(m, fun):
    return [[fun(i, j, z) for j, z in enumerate(r)] for i, r in enumerate(m)]


def inverse_entries(m):
    return transform(m, lambda i, j, z: 1/z)


def normalize(m):
    return transform(m, lambda i, j, z: z*m[0][0]/(m[i][0]*m[0][j]))


def maximum(m):
    return max(map(max, m))


def loewner(x, y, rows, cols):
    return [[(y[k]-y[i])/(x[k]-x[i]) for k in cols] for i in rows]


def scaled(t):
    return [(z-t[0])/(t[-1]-t[0]) for z in t]


def min_gap(t):
    return min(v-u for u, v in zip(t, t[1:]))


def closest_pair(m):
    return min(max(abs(r-s) for r, s in zip(a, b))
               for t in (m, list(zip(*m))) for a, b in combinations(t, 2))


def fitted_check(m, fw_fit, rv_fit):
    rev = inverse_entries(m)
    cap = max(maximum(m), maximum(rev))
    q = max(abs(z-1) for row in m for z in row)
    tables = ((m, fw_fit), (rev, rv_fit))
    delta = max(abs(a-b) for raw, fit in tables for r, s in zip(raw, fit) for a, b in zip(r, s))
    for raw, fit in tables:
        assert fit == normalize(fit) and not determinant(fit)
        scale = q if raw is m else cap*q
        assert abs(determinant(raw)) <= 4*scale*delta + 2*delta**2
    assert max(0, closest_pair(m)-6*delta)**2 <= 24*(2*cap**2+cap**5)*delta
    return delta


def local_identity(m):
    ef, eg = abs(determinant(m)), abs(determinant(inverse_entries(m)))
    cap = maximum(m)
    z = 2*cap**2*ef + cap**4*eg
    rho6 = max(16*z*z, ef**3)
    i, j = max(((i, j) for i in (1, 2) for j in (1, 2)),
               key=lambda ij: abs(m[ij[0]][ij[1]]-1))
    t = [[m[r][s] for s in (0, j, 3-j)] for r in (0, i, 3-i)]
    (_, a, b), (_, c, d) = t[1:]
    p = a-1
    if p:
        u, v = (c-1)/p, (b-1)/p
        f, g = determinant(t), determinant(inverse_entries(t))
        assert max(abs(u), abs(v)) <= 1 and d == 1 + p*u*v + f/p
        assert p**3*u*v*(1-u)*(1-v) == (b*c-a*p*u*v)*f - a*b*c*d*g
    assert closest_pair(m)**6 <= 64*rho6
    rev = inverse_entries(m)
    fitted_check(m, [m[0], m[1], m[1]], [rev[0], rev[1], rev[1]])
    return cap, rho6, ef, eg


def noisy_test(s, rng):
    w = Q(1001, 1000)
    gains = [[Q(rng.randint(1, 7)) for _ in range(3)] for _ in range(2)]
    raw = transform(s, lambda i, j, z: z * gains[0][i] * gains[1][j])
    assert normalize(raw) == normalize(s)
    measured = transform(raw, lambda i, j, z: z*w**rng.randint(-1, 1))
    obs, true = normalize(measured), normalize(s)
    assert maximum(true) <= w**4*maximum(obs)
    assert abs(determinant(true)) <= abs(determinant(obs)) + (w**8-1)*determinant(obs, True)
    return obs


def survey(x, y, rng):
    x, y = scaled(x), scaled(y)
    hx, hy = min_gap(x), min_gap(y)
    assert hx > 0 and hy > 0 and len(x) == len(y) >= 6
    sites = range(len(x))
    lift = [[1, a, b, a*b] for a, b in zip(x, y)]
    ds = {q: abs(determinant([lift[i] for i in q])) for q in combinations(sites, 4)}
    trim = [max(d for q, d in ds.items() if i not in q) for i in sites]
    tau6 = local_max = fmax = gmax = Q(0)
    count = 0
    for six in combinations(sites, 6):
        count += 1
        rows, cols = six[:3], six[3:]
        s = loewner(x, y, rows, cols)
        m = normalize(s)
        assert inverse_entries(m) == normalize(inverse_entries(s))
        cap, rho6, ef, eg = local_identity(m)
        fmax, gmax = max(fmax, ef), max(gmax, eg)
        fw, rv = noisy_test(s, rng), noisy_test(inverse_entries(s), rng)
        w = Q(1001, 1000)
        assert all(w**-8 <= fw[i][k]*rv[i][k] <= w**8 for i in range(3) for k in range(3))
        h = transform(s, lambda i, k, z: z/m[i][k])
        assert maximum(h) <= 1/(hx**2*hy)
        jcap = Q(0)
        for i, j in combinations(range(3), 2):
            for k, l in combinations(range(3), 2):
                gaps = prod(abs(x[rows[r]]-x[cols[c]]) for r in (i, j) for c in (k, l))
                minor = s[i][k]*s[j][l] - s[i][l]*s[j][k]
                assert ds[rows[i], rows[j], cols[k], cols[l]] == abs(minor)*gaps
                jcap = max(jcap, h[i][k]*h[j][l]*gaps)
        local = min(max(ds[q] for q in combinations(five, 4)) for five in combinations(six, 5))
        bound6 = (12*cap*jcap/hx)**6 * rho6
        assert local**6 <= bound6
        local_max, tau6 = max(local_max, local), max(tau6, bound6)
    assert min(trim) <= 2*local_max/(hx*hy)
    assert min(trim)**6 <= (2/(hx*hy))**6 * tau6
    return count, trim, fmax, gmax, ds


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    rng = Random(152)
    x = [Q(i, 7) for i in range(8)]
    y = [v/(1+v) for v in x]
    total = 0
    for bad in ((), (2,), (2, 5)):
        y1 = [v + Q(1, 10000)*(i in bad) for i, v in enumerate(y)]
        slopes = [(y1[i+1]-y1[i])/(x[i+1]-x[i]) for i in range(7)]
        assert all(a > b > 0 for a, b in zip(slopes, slopes[1:]))
        n, trim, f, g, ds = survey(x, y1, rng)
        total += n
        clean = [i for i, e in enumerate(trim) if not e]
        if len(bad) < 2:
            assert f == g == 0
            assert clean == (list(bad) if bad else list(range(len(x))))
            assert all(bool(d) == any(i in q for i in bad) for q, d in ds.items())
        else:
            assert f and g and not clean
        print(f"Changed sites {bad}, both determinants vanish: {f == g == 0}, exact deletions: {clean}")
    for nsite in (6, 7, 8):
        for _ in range(4):
            a, b = (list(map(Q, sorted(rng.sample(range(35), nsite)))) for _ in range(2))
            total += survey(a, b, rng)[0]
    print("t       best surviving max D / t    max |G| / t^3   max fit error / t^2")
    z = [1/(1+v) for v in x]
    for den in (100, 1000, 10000):
        t = Q(1, den)
        y2 = [v-t*u for v, u in zip(x, z)]
        n, trim, f, g, _ = survey(x, y2, rng)
        total += n
        assert not f and g and min(trim)
        fit_error = Q(0)
        for six in combinations(range(len(x)), 6):
            rows, cols = six[:3], six[3:]
            s = loewner(x, y2, rows, cols)
            assert s == [[1+t*z[i]*z[j] for j in cols] for i in rows]
            vand = prod(z[i]-z[j] for triple in (rows, cols) for i, j in combinations(triple, 2))
            assert determinant(inverse_entries(s))*prod(map(prod, s)) == -t**3*vand
            m = normalize(s)
            rv_fit = normalize([[1-t*z[i]*z[j] for j in cols] for i in rows])
            fit_error = max(fit_error, fitted_check(m, m, rv_fit))
        print(f"{float(t):.4f}  {float(min(trim)/t):.10f}                {float(g/t**3):.10f}   "
              f"{float(fit_error/t**2):.10f}")
    print(f"PASS. {total} synthetic six-site blocks, exact rational arithmetic before display.")


if __name__ == "__main__":
    main()

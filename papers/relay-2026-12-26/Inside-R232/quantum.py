"""R232. Check the recorder rank and curvature derivatives at a single event.

Standard Python 3.10+. No fitting, finite differences or external data.
"""

from fractions import Fraction as F
from math import isclose, sqrt


def determinant(rows):
    a = [list(map(F, r)) for r in rows]
    d = F(1)
    for i in range(len(a)):
        m = next(j for j in range(i, len(a)) if a[j][i])
        if m != i:
            a[i], a[m] = a[m], a[i]
            d = -d
        d *= a[i][i]
        for j in range(i + 1, len(a)):
            scale = a[j][i] / a[i][i]
            a[j] = [v - scale * w for v, w in zip(a[j], a[i])]
    return d


def sample_rank():
    # One rational choice of the free jet parameters for a rank check.
    axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    tetra = [(i, j, i * j) for i in (1, -1) for j in (1, -1)]
    rows = []
    for q in axes + tetra:
        b, w = (2, 0) if q in axes else (0, 1)
        h = [-q[i] * q[j] for i in range(3) for j in range(i, 3)]
        rows.append([1, b, 0, 0, 0] + [-w * x for x in q] + h)
        rows.append([0, w] + list(q) + [b * x for x in q] + [0] * 6)
    return determinant(rows)


def inner(u, v):
    return (u.conjugate() * v).real


def event(c, t, ratio, lam, k, b_t=0.0):
    # a = 1, n = t**(3/2). Each z stands for the whole block after
    # multiplication by the square root of the number of wave pairs.
    n, B = t**1.5, 1.25 * t**2
    W, S, K = t, 2 * t, ratio * t
    rho = n * (1 + W / 2) + B + (K + S + W) / 2
    p = B / 3 + (K - S / 3 - W) / 2
    H = sqrt(2 * rho / (3 + sqrt(9 - 4 * c * rho)))
    D = 3 - 2 * c * H**2
    Hp = -1.5 * (rho + p) / D
    R = -6 * (2 * H**2 + Hp)
    np, Bp = -3 * H * n, -4 * H * B
    npp, Bpp = -3 * (Hp * n + H * np), -4 * (Hp * B + H * Bp)
    Wt, Wa = t / k**2, t * (1 - k**-2)
    assert b_t**2 < lam * k**2
    modes = [(t / Wa, sqrt(Wa), sqrt(K - lam * t)),
             (k**2, sqrt(Wt), b_t * sqrt(Wt) + 1j * sqrt(lam * t - b_t**2 * Wt))]
    Wp = Wpp = Sp = Spp = Kp = Kpp = 0.0
    for q2, z, v in modes:
        b = -3 * H * v - (1 + n + q2) * z
        j = -3 * (Hp * v + H * b) - (np - 2 * H * q2) * z - (1 + n + q2) * v
        w, wp = inner(z, z), 2 * inner(z, v)
        wpp = 2 * (inner(v, v) + inner(z, b))
        Wp += wp
        Wpp += wpp
        Sp += q2 * (wp - 2 * H * w)
        Spp += q2 * (wpp - 4 * H * wp + (4 * H**2 - 2 * Hp) * w)
        Kp += 2 * inner(v, b)
        Kpp += 2 * (inner(b, b) + inner(v, j))
    rhop = np * (1 + W / 2) + n * Wp / 2 + Bp + (Kp + Sp + Wp) / 2
    pp = Bp / 3 + (Kp - Sp / 3 - Wp) / 2
    rhopp = (npp * (1 + W / 2) + np * Wp + n * Wpp / 2 + Bpp
             + (Kpp + Spp + Wpp) / 2)
    ppp = Bpp / 3 + (Kpp - Spp / 3 - Wpp) / 2
    assert isclose(rhop, -3 * H * (rho + p), abs_tol=1e-14)
    assert isclose(rhopp, -3 * (Hp * (rho + p) + H * (rhop + pp)), abs_tol=1e-11)
    Dp = -4 * c * H * Hp
    Hpp = (-1.5 * (rhop + pp) - Dp * Hp) / D
    Dpp = -4 * c * (Hp**2 + H * Hpp)
    Hppp = (-1.5 * (rhopp + ppp) - Dpp * Hp - 2 * Dp * Hpp) / D
    Rp = -6 * (4 * H * Hp + Hpp)
    box = -6 * (4 * (Hp**2 + H * Hpp) + Hppp) + 3 * H * Rp
    return R, Rp, box, -12 * (lam - 1) * t / D


def main():
    d = sample_rank()
    assert d
    print("Rational sample, 14 by 14 minor determinant =", d)
    print("Dimensionless stress tests. c is illustrative, not a measurement.")
    t = 1e-4
    print(" c  K/t  lam    k      b_t         R/t      R'/t        BoxR/t   BoxR/(t*k^2)     k-limit")
    for c in (-1, 0, 1):
        for ratio in (3, 4, 5):
            rs = set()
            for lam in (0.5, 1.5):
                for k in (16, 256, 4096):
                    # R' is affine in b_t at fixed kinetic energy.
                    p0 = event(c, t, ratio, lam, k)[1]
                    p1 = event(c, t, ratio, lam, k, 1)[1]
                    b_t = -p0 / (p1 - p0)
                    assert -6 < b_t < 0
                    R, Rp, box, limit = event(c, t, ratio, lam, k, b_t)
                    rs.add(R)
                    assert abs(Rp / t) < 1e-10
                    assert box * limit > 0 and abs(box / t) > 400
                    if k == 4096:
                        assert isclose(box / k**2, limit, rel_tol=1e-5)
                    if c == 1 or (ratio == 4 and k == 4096):
                        print(f"{c:2} {ratio:4} {lam:4} {k:5} {b_t:8.4f} {R/t:11.7f} {Rp/t:10.2e} "
                              f"{box/t:13.5e} {box/(t*k*k):13.7f} {limit/t:11.7f}")
            assert len(rs) == 1
            if ratio == 3:
                assert R < -t / 2
            if ratio == 5:
                assert R > t / 2
    print("54 events passed. Common R, stationary R, both signs, conservation and k-limit checked.")


if __name__ == "__main__":
    main()

"""R213. Directional threshold sensitivity, Python 3 standard library.

Manually transcribed HAWC summaries, not events or a joint likelihood.
References, model, proofs and interpretation in Sky.md.
"""
from itertools import combinations, product
from math import acos, asin, atan2, cos, degrees, fsum, hypot, log, radians, sin, sqrt

# arXiv:1911.08070 Tables I, V, VII. Name, polar theta and longitude phi
# in degrees, 95% and 3-sigma energies in TeV, angular bin radius (deg).
# arXiv:2106.03946 Fig. 1 and Table 1. Last two energies are 2-sigma.
DATA = (
    ("J1825-134", 103.45, 276.41, 244, 158, 0.4),
    ("J1907+063", 83.75, 286.95, 218, 162, 0.9),
    ("Crab", 67.96, 83.60, 152, 104, 0.6),
    ("J2019+368", 53.26, 304.94, 120, 88, 0.8),
    ("Mrk421", 90-38.20, 166.11, 9, None, None),
    ("Mrk501", 90-39.70, 253.47, 12, None, None),
)
ME, MMU, HBARC = 0.51099895069, 105.6583755, 1.973269804e-7  # MeV, MeV, eV m
G, ALL = tuple(range(4)), tuple(range(6))


def row(theta, phi):
    t, p = radians(theta), radians(phi)
    # The photon moves toward the observer, opposite the source direction.
    return (1., -sin(t)*cos(p), -sin(t)*sin(p), -cos(t))


Z = [row(d[1], d[2]) for d in DATA]
H = [2*ME*1e-6/d[3] for d in DATA]


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b))


def size(v):
    return abs(v[0])+hypot(*v[1:])


def solve(J, b):
    """Solve a 4 by 4 system with pivoting and return the determinant."""
    mat = [list(Z[i])+[rhs] for i, rhs in zip(J, b)]
    det = 1.
    for j in range(4):
        k = max(range(j, 4), key=lambda i: abs(mat[i][j]))
        if k != j:
            mat[j], mat[k] = mat[k], mat[j]
            det *= -1
        pivot = mat[j][j]
        assert abs(pivot) > 1e-9
        det *= pivot
        mat[j] = [a/pivot for a in mat[j]]
        for i in range(4):
            if i != j:
                mat[i] = [a-mat[i][j]*t for a, t in zip(mat[i], mat[j])]
    v = tuple(line[4] for line in mat)
    assert all(abs(dot(Z[i], v)-t) < 1e-11*max(map(abs, b)) for i, t in zip(J, b))
    return v, det


def vertices(I, h):
    """All signed intersections of four slabs that pass every other slab."""
    for J in combinations(I, 4):
        # Opposite vertices give the same square.
        for signs in product((-1, 1), repeat=3):
            v, det = solve(J, [s*h[i] for s, i in zip((-1,)+signs, J)])
            if all(abs(dot(Z[i], v)) <= (1+1e-10)*h[i] for i in I):
                yield v, J, det


def extreme(I, h=H):
    v, J, det = max(vertices(I, h), key=lambda t: size(t[0]))
    return size(v)**2, v, J, det


def check(I, h=H):
    q, v, J, det = extreme(I, h)
    # A second upper certificate: using just the four active constraints.
    assert abs(extreme(J, h)[0]/q - 1) < 1e-10
    # Lower witness: q(n) = (v0 + v_space.n)^2. Avoid 1 - (1 - tiny).
    b = hypot(*v[1:])
    assert 0 < b and v[0]**2 + b**2 < 1
    n = tuple((1 if v[0] >= 0 else -1)*x/b for x in v[1:])
    assert abs(dot((1.,)+n, v)**2/q - 1) < 1e-12
    return q, v, J, det, n


def robust(I, angle):
    """Use the best four-row perturbation certificate, in degrees."""
    eta = 2*sin(radians(angle)/2)
    bounds = []
    for J in combinations(I, 4):
        k = sqrt(extreme(J, [1.]*6)[0])
        if k*eta < 1:
            bounds.append(extreme(J)[0]/(1-k*eta)**2)
    return min(bounds) if bounds else None


def report():
    print("HAWC summary replay; conditional, no combined confidence level")
    print("source     theta    phi   TeV   h^2          h*sqrt(Q6)")
    q6 = extreme(ALL)[0]
    for d, h in zip(DATA, H):
        print(f"{d[0]:<10} {d[1]:6.2f} {d[2]:6.2f} {d[3]:4d}   {h*h:.6e} {h*sqrt(q6):.6e}")
    print("selection      Q             speed cap     active (1-based) abs(det)")
    for label, group, h in [
        ("Galactic", G, H),
        ("Galactic3sig", G, [2*ME*1e-6/r[4] for r in DATA[:4]]),
        ("G+421", G+(4,), H),
        ("G+501", G+(5,), H),
        ("all6", ALL, H),
    ]:
        q, v, J, det, n = check(group, h)
        cap = q/(1-q/4+sqrt(1-q))
        print(f"{label:<14} {q:.7e} {cap:.7e}   {''.join(str(i+1) for i in J)} {abs(det):.8f}")
    print("all6 vertex (v0,v1,v2,v3)", " ".join(f"{a:+.7e}" for a in v))
    print("all6 maximizing incoming n", " ".join(f"{a:+.6f}" for a in n))
    print("all6 normalized slab readings", " ".join(f"{dot(z,v)/h:+.6f}" for z,h in zip(Z,H)))
    print("Q4/Q6", f"{extreme(G)[0]/q6:.5f}")
    print("all6 Q if common energies down 7% (scenario)", f"{q6/.93**2:.6e}")
    print("all6 Q replacing e with mu (kinematic scenario)", f"{q6*(MMU/ME)**2:.6e}")
    print("all6 Q if q >= -1e-15", f"{extreme(ALL,[sqrt(h*h+1e-15) for h in H])[0]-1e-15:.6e}")
    print("all6 Q dropping one source in table order")
    print(" ".join(f"{extreme(tuple(i for i in ALL if i!=j))[0]:.5e}" for j in ALL))
    print("direction radius (deg)   4-row cap        6-row cap")
    for angle in (0.10, 0.25, 0.50, 1.00, 2.00):
        numbers = [robust(I, angle) for I in (G, ALL)]
        print(f"{angle:.2f}                     "+"     ".join("no cert." if x is None else f"{x:.6e}" for x in numbers))
    # Exact rank loss after perturbing the four directions onto a small circle.
    rho = [radians(r[5]) for r in DATA[:4]]
    v, _, _ = max(vertices(G, rho), key=lambda t: hypot(*t[0][1:]))
    b = hypot(*v[1:])
    angles = [abs(acos(dot(z[1:],v[1:])/b)-acos(-v[0]/b)) for z in Z[:4]]
    assert all(ang < aperture for ang, aperture in zip(angles,rho))
    print("circle (offset,unit normal)", " ".join(f"{x/b:+.8f}" for x in v))
    print("Galactic centre shifts to this circle (deg)", " ".join(f"{degrees(t):.6f}" for t in angles))
    # Local path example in Sky section 6. No luminosity inferred from these data.
    E, distance = 244e12, 1e16
    kcrit = log(10)*HBARC*E/(distance*(2*ME*1e6)**2)
    print("kappa doubling first h^2 for 10% survival over 1e16 m", f"{kcrit:.7e}")
    # Select the limiting HAWC direction first. M87 is a retrospective
    # off-plane check, using LHAASO arXiv:2410.15353 section 2 and Table 1.
    _, v, _, _, n = check(ALL)
    print("source behind maximizing ray (RA, dec), threshold (TeV)",
          f"{degrees(atan2(-n[1],-n[0]))%360:.5f} {degrees(asin(-n[2])):.5f} {2*ME*1e-6/sqrt(q6):.6f}")
    m87 = row(90-12.44, 187.73)
    print("M87 separation (deg) and limiting energy at the extremizer (TeV)",
          f"{degrees(acos(dot(n,m87[1:]))):.6f} {2*ME*1e-6/abs(dot(m87,v)):.6f}")
    Z.append(m87)
    try:
        for E7 in (10, 19.4):
            q7, _, J, _, _ = check(ALL+(6,), H+[2*ME*1e-6/E7])
            print(f"M87 scenario {E7:g} TeV: Q7 {q7:.7e}   Q4/Q7 {extreme(G)[0]/q7:.4f}   active {''.join(str(i+1) for i in J)}")
    finally:
        Z.pop()
    # Independent check of kinematic conversion against Table II, at its precision.
    assert all(abs(h*h*1e17-b) < .005 for h,b in zip(H,[1.75,2.20,4.52,7.25]))


if __name__ == "__main__":
    report()

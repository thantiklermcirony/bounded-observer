"""Two-sector single-cell readout. Standard Python 3.10+, no data files.
Floating-point cross-checks of Budget.md. These are not interval bounds.
"""

import cmath
import math

T, W2, ELL = 0.5, 2.0, 0.04  # n = mu = a = 1


def branch(shift):
    w = math.sqrt(W2 + shift)
    c, s = math.cos(w * T), math.sin(w * T)
    return c, s / w, -w * s, c


def cayley(delta):
    e, f, g, h = branch(-delta)
    i, j, k, r = branch(delta)
    a, b, c, d = h*i - f*k, h*j - f*r, e*k - g*i, e*r - g*j
    den = 2 + a + d
    assert 2 <= den < 4 + 1e-13
    return 2 / math.sqrt(den), (-4*c / den, 2*(a - d) / den, 4*b / den)


def det(v):
    x, y, z = v
    return x*z - y*y


def wave_overlap(V, delta, Sigma, amplitude):
    # Independent implementation in the position representation.
    xx, xp, _ = Sigma
    width = complex(xp, 1 / (2*V)) / xx

    def evolve(shift):
        i, j, k, r = branch(shift)
        F = i + j*width
        return F, (k + r*width)/F, i*amplitude, k*amplitude

    F, g, b, p = evolve(delta)
    H, f, c, q = evolve(-delta)
    db, dp = (b - c)/2, (p - q)/2
    z, w = g - f.conjugate(), g + f.conjugate()
    phase = (c*p - q*b + z*db**2 - (2*dp - w*db)**2/z) / 2
    norm = cmath.sqrt(xx*V*F*H.conjugate()*z / 1j)
    return cmath.exp(1j * V * phase) / norm


def gaussian(V, K, B, Sigma, amplitude):
    x, y, z = B
    t, u, v = Sigma
    # Complex 2x2 determinant and (1,1) element of (I+iVB Sigma)^(-1)B.
    D = 1 - V*V*det(B)*det(Sigma) + 1j*V*(x*t + 2*y*u + z*v)
    Z = (x + 1j*V*v*det(B)) / D
    return K / cmath.sqrt(D) * cmath.exp(-0.5j * V * Z * amplitude**2)


def run():
    w = math.sqrt(W2)
    j = math.sin(2*w*T)/(2*w)
    B0 = T + j, math.sin(w*T)**2 / W2, (T - j)/W2
    b, c = B0[0], det(B0)/(4*ELL)
    p_inf = (1 + (1+c*c)**(-0.25)*math.exp(-b*ELL/2))/2
    print("T=1/2, n=mu=a=1, k=1, ell=0.04. One write, binary alternatives.")
    print(f"B0(1,1)={b:.9f}   det B0={det(B0):.9f}   limiting success={p_inf:.9f}")
    print("   V=N        m      d         m/N     max rho_s   P_floor   unsqueezed cap")
    errors = []
    for L in (8, 16, 32, 64, 128, 256, 512, 1024):
        V, m, delta = L**3, L**2, 1/L
        d = math.pi / (b*m)
        assert (V-m) % 2 == 0 and m <= V
        K, B = cayley(delta)
        x, y, z = B
        assert x > 0 and det(B) > 0
        ds = ELL / m
        dl = det(B)/(4*ds)
        # Positive sum for Sigma_xx avoids cancellation.
        Sigma = ((ds/x + y*y/(4*ds*x))/V, -y/(4*ds*V), x/(4*ds*V))
        assert abs(4*V*V*det(Sigma) - 1) < 1e-8
        xx, _, pp = Sigma
        rho = 2.25 + 0.5*(pp + (W2+delta)*((1+d)**2 + xx))
        assert rho < 4
        vis = []
        for a in (1, 1+d):
            raw = K * cmath.exp(-0.5j * V * x * a*a/(1 + 1j*ds))
            C = raw / cmath.sqrt(1 + 1j*ds) / cmath.sqrt(1 + 1j*dl)
            actual = wave_overlap(V, delta, Sigma, a)
            errors.append(abs(C - actual))
            errors.append(abs(C - gaussian(V, K, B, Sigma, a)))
            vis.append(abs(C))
        phase = V*x*d*(2+d)/(2*(1 + ds*ds))
        floor = (1 + min(vis) * abs(math.sin(phase/2))) / 2
        cap = (1 + math.sqrt(-math.expm1(-V*d*d/2)))/2
        assert 0.98 < floor <= 1 and cap < floor
        print(f"{V:10d} {m:8d} {d:10.3g} {delta:9.6f} {rho:11.7f} {floor:10.7f} {cap:14.7f}")
    print("13 independent channels sharing the same carriers. k=1/4, ell=0.005.")
    L, ell, J = 32, 0.005, 13
    V, m = L**3, L**2//4
    delta, d, ds = m/V, math.pi/(b*m), ell/L**2
    K, B = cayley(delta)
    x, y, z = B
    Sigma = ((ds/x + y*y/(4*ds*x))/V, -y/(4*ds*V), x/(4*ds*V))
    xx, _, pp = Sigma
    rho = 2.25 + 0.5*J*(pp + (W2+delta)*((1+d)**2 + xx))
    C, D = (gaussian(V, K, B, Sigma, a) for a in (1, 1+d))
    floor = (1 + min(abs(C), abs(D))*abs(math.sin(cmath.phase(C/D)/2)))/2
    p_all = (0.5 + abs(C-D)/4)**J
    cap = ((1 + math.sqrt(-math.expm1(-V*d*d/2)))/2)**J
    assert rho < 16 and 0.99 < floor**J <= p_all < 1
    print(f"N={V}, m={m}, d={d:.9f}, max rho_s={rho:.7f}")
    print(f"all correct: worst case >= {floor**J:.9f}; optimum average {p_all:.9f}")
    print(f"unsqueezed all-correct average cap {cap:.9f}")
    # Generic mixed covariances, including both signs of the correlation.
    # A pure packet propagated in position space also tests off-axis cases.
    for V in (16, 128, 1024):
        for m in (2, V//2, V):
            delta = m/V
            K, B = cayley(delta)
            x, y, z = B
            for r in (-0.8, 0, 0.3):
                pure = (1/V, r/V, (0.25+r*r)/V)
                for a in (0.0, 0.1, 1.0):
                    actual = wave_overlap(V, delta, pure, a)
                    errors.append(abs(actual - gaussian(V, K, B, pure, a)))
                    for q in (1, 3):
                        cov = tuple(q*v for v in pure)
                        C = gaussian(V, K, B, cov, a)
                        upper = (x+z + math.hypot(x-z, 2*y))/2
                        lower = det(B)/upper
                        lip = K*min(V*upper, 2*math.sqrt(V/(math.e*lower)))
                        assert abs(C) <= 1 + 1e-12
                        assert abs(C-gaussian(V, K, B, cov, 0)) <= a*lip + 1e-12
    assert max(errors) < 1e-5, max(errors)
    print("Position propagation vs Gaussian integral and covariance checks passed.")
    print("Agreement tolerance for complex overlaps: 1e-5. Floating-point only.")


if __name__ == "__main__":
    run()

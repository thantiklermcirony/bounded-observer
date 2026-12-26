"""Independent sinh-Gordon form-factor check for Interaction.md (stdlib).

Integrate the minimal form factor of Fring, Mussardo and Simonetti,
hep-th/9211053 (4.31)-(4.32), after an analytic tail subtraction.
No scattering, period or residue equation enters the quadrature.
"""
import cmath
from functools import lru_cache
from math import asinh, exp, fsum, pi, sin, sinh


@lru_cache(None)
def minimal(g, w, panels):
    """M(w) for Im w = 0 or +/- pi, 0 < g <= 1/2."""
    lam = -1j * w / pi
    step = (36 / g) / panels
    terms = []
    for j in range(panels + 1):
        if j == 0:
            terms.append(1 + g * (1 - g) / 2)
            continue
        x = j * step
        q, a, c = exp(-x), exp(-g * x), exp(-(1 - g) * x)
        den = (1 - q*q)**2
        Q = (1 - a) * (1 - c) * (1 - q) / den
        # R = Q - (1 - a - c + q^2). Avoid large-x cancellation.
        if x < 1:
            R = Q - (1 - a - c + q*q)
        else:
            R = ((a+c)*q*(1 - 2*q + q**3) + q**4*(1 - q*q)) / den
        y = (R * cmath.exp(-lam*x) + Q * cmath.exp((lam - 2)*x)) / x
        weight = 1 if j == panels else (4 if j % 2 else 2)
        terms.append(weight * y)
    integral = step/3 * complex(fsum(z.real for z in terms), fsum(z.imag for z in terms))
    return lam*(2 + lam) / ((g + lam)*(1 - g + lam)) * cmath.exp(-integral)


def check(g, r, panels):
    b = sin(pi*g)
    line = 0.71 - 0.43j  # arbitrary complex normalization for F1
    M = lambda w: minimal(g, w, panels)

    def triple(z):
        value = line * b / (4*pi*M(1j*pi))
        for w in (z, -r, -r-z):
            value *= M(w) / cmath.cosh(w/2)
        return value

    def estimate(h):
        # Recover both Laurent coefficients and the double pole of the
        # continued intensity, averaging real offsets on either side.
        upper = lower = intensity = 0j
        for dx in (h, -h):
            f = triple(dx + 1j*pi)
            k = triple(dx - 1j*pi)
            upper += dx*f/2
            lower += dx*k/2
            intensity += dx**2 * f * k.conjugate()/2
        return upper, lower, (2*pi)**2 * intensity

    coarse = estimate(0.0005)
    fine = estimate(0.00025)
    rp, rm, W = ((4*y - x)/3 for x, y in zip(coarse, fine))
    # Compare to the predicted scattering law only after integration.
    S = (sinh(r) - 1j*b)/(sinh(r) + 1j*b)
    inferred = -W/abs(W)
    weight = abs(W)/abs(1 - inferred)**2
    norm = W/abs(line)**2
    assert abs(M(r)/M(-r) - S) < 1e-8
    assert abs(rp/line + (1 - S)/(2j*pi)) < 1e-8
    assert abs(rm/line - (1 - S)/(2j*pi*S)) < 1e-8
    assert abs(norm - (1 - S)**2) < 1e-8
    assert abs(inferred - S) < 1e-8
    assert abs(weight - abs(line)**2) < 1e-8
    if abs(sinh(r) - b) < 1e-12:
        assert abs(norm - 2j) < 1e-8
    return norm, inferred, weight


def show(z):
    def clean(x):
        return 0.0 if abs(x) < 5e-8 else x
    return f"{clean(z.real): .7f}{clean(z.imag):+.7f}i"


if __name__ == "__main__":
    print("Independent three-particle form-factor quadrature")
    print("b          t-u          W/|F1|^2                recovered S             |F1|^2")
    for g, ratio in [(1/6, 1), (1/4, -1), (1/3, 2), (1/5, -0.7), (1/4, 0.4)]:
        b = sin(pi*g)
        r = asinh(ratio*b)
        low = check(g, r, 16384)
        high = check(g, r, 32768)
        assert max(abs(x - y) for x, y in zip(low, high)) < 1e-8
        norm, inferred, weight = high
        print(f"{b:.7f} {r: .7f}   {show(norm)}   {show(inferred)}   {weight:.7f}")
    print("PASS: exchange, both simple residues, upper double pole, phase and weight")
    print("PASS: 16384 vs 32768 Simpson panels and exact targets within 1e-8")

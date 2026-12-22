"""Reproduce Memory.md. Python 3.9+, standard library. No input files."""
from math import asin, cos, erfc, exp, factorial, fsum, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def integral(f, left, right, n=8192):
    """Composite Simpson rule, n even."""
    assert n % 2 == 0
    step = (right - left) / n
    inside = fsum((2 + 2 * (j % 2)) * f(left + j * step) for j in range(1, n))
    return step * (f(left) + inside + f(right)) / 3


def angle(q, a):
    return pi / 4 * erfc(-q / a)


def one(q, a):
    return sin(angle(q, a)) ** 2


def density(q, mu=1.0, sigma=1.0):
    return exp(-0.5 * ((q - mu) / sigma) ** 2) / (sigma * sqrt(2 * pi))


def prior(q):
    return (density(q) + density(-q)) / 2


def write_cost(a, mu=1.0, sigma=1.0):
    den = a * a + 4 * sigma * sigma
    return pi * exp(-2 * mu * mu / den) / (8 * a * sqrt(den))


def kinetic_check(a):
    # Differentiate the actual pair of outgoing amplitudes. The real test
    # wavefunction has the same Q law as the positive-input mixture.
    def amplitudes(q):
        psi = sqrt(density(q))
        theta = angle(q, a)
        return (psi * cos(theta), psi * sin(theta), psi)

    def excess(q):
        h = 0.00002
        left, right = amplitudes(q - h), amplitudes(q + h)
        d0, d1, di = ((r - l) / (2 * h) for l, r in zip(left, right))
        return (d0 * d0 + d1 * d1 - di * di) / 2

    return integral(excess, -12, 12, 16384)


def gaussian_test():
    eps = one(-1, 1)
    turn = pi / 2 - 2 * asin(sqrt(eps))
    floor = erfc(1 / sqrt(2)) / 2
    print("Gaussian inputs with means +/-1 and variance 1")
    print(f"Q-only error floor {floor:.10f}, margin error at d=a {eps:.10f}")
    print(" a=d     bit error      excess          work       infimum   (energy in hbar*omega)")
    for a in (1.0, 0.5, 0.25, 0.125):
        wrong = lambda q: density(q) * one(-q, a)
        error = integral(wrong, -12, 12)
        extra = integral(lambda q: (density(q) - density(-q)) * one(-q, a), 0, 12)
        assert 0 < extra and abs(error - floor - extra) < 2e-11
        assert abs(error - integral(wrong, -12, 12, 16384)) < 2e-11
        cost = write_cost(a)
        assert abs(kinetic_check(a) - cost) < 3e-8
        j = integral(lambda q: 1 / prior(q), -a, a)
        infimum = turn ** 2 / (2 * j)
        slope = lambda q: turn / (j * prior(q))
        assert abs(integral(slope, -a, a) - turn) < 1e-12
        optimum = integral(lambda q: prior(q) * slope(q) ** 2 / 2, -a, a)
        assert abs(optimum - infimum) < 1e-12 and 0 < infimum < cost
        print(f"{a:5.3f}   {error:.9f}   {extra:.9f}   {cost:.9f}   {infimum:.9f}")
    print("Checks passed for doubled mesh, error decomposition, kinetic energy and optimal slope.")
    # Lower bound for all allowed devices and a feasible smooth write at each budget.
    lo = exp(-1) / sqrt(2 * pi)
    print("Budget      lower excess      achieved excess     budget^2 * achieved excess")
    for budget in (1, 2, 4, 8, 16):
        width = pi / (16 * budget)
        lower = 2 * lo * min(1, lo / (16 * budget))**2 / 8
        achieved = integral(lambda u: width * (density(width*u) - density(-width*u))
                            * one(-u, 1), 0, 10)
        assert write_cost(width) <= budget and 0 < lower < achieved
        print(f"{budget:6d}      {lower:.6e}      {achieved:.6e}          {achieved*budget**2:.9f}")
    # Two physical pointers with gains g and 1/g, unit variance in calibrated units.
    pair = fsum(write_cost(0.5 * g, g, g) for g in (2**(-0.25), 2**0.25))
    assert abs(pair - 3 / sqrt(2) * write_cost(0.5)) < 1e-14
    print(f"Two writes at calibrated a=0.5 with equal oscillator frequencies {pair:.9f}")


# Masks for three cells and destination. One pulse is (control, target, power)
# and applies V^power, V = P_plus + i P_minus. A zero control means unconditional.
A, B, C, D = 8, 4, 2, 1
ENCODE = [(A, B, 2), (A, C, 2)]
TOFFOLI = [(C, A, 1), (B, C, 2), (C, A, -1), (B, C, 2), (B, A, 1)]
READ = ENCODE + TOFFOLI + [(A, D, 2)]


def run(state, pulses):
    v = list(state)
    for control, target, k in pulses:
        phase = 1j ** k
        for j in range(16):
            if j & target or (control and not (j & control)):
                continue
            plus, minus = v[j] + v[j ^ target], phase * (v[j] - v[j ^ target])
            v[j], v[j ^ target] = (plus + minus) / 2, (plus - minus) / 2
    return v


def circuit_test():
    bump = lambda t: exp(4 - 1 / (t * (1 - t))) if 0 < t < 1 else 0
    peak = 1 / integral(bump, 0, 1)
    print(f"Peak of unit-area pulse in units of 1/T {peak:.9f}")
    for mask in (0, A, B, C, A | B, A | C, B | C):
        fault = [(0, j, 2) for j in (A, B, C) if j & mask]
        circuit = ENCODE + fault + READ
        # Include the initial pointer rotation in both resource counts.
        assert len(circuit) + 1 == 11 + len(fault)
        assert (1 + sum(abs(k) for _, _, k in circuit)) / 2 == 9 + len(fault)
        # Verify the full unitary on every column, including relative phases.
        seen = set()
        for n in range(16):
            col = run([float(i == n) for i in range(16)], circuit)
            raw = n ^ (B | C if n & A else 0) ^ mask
            mid = raw ^ (B | C if raw & A else 0)
            out = mid ^ (A if mid & B and mid & C else 0)
            out ^= D if out & A else 0
            assert col == [float(i == out) for i in range(16)]
            seen.add(out)
        assert len(seen) == 16
        for q in (-1, -0.2, 0, 0.2, 1):
            theta = angle(q, 0.5)
            state = [0.0] * 16
            state[0], state[A] = cos(theta), sin(theta)
            result = run(state, circuit)
            p = fsum(abs(z) ** 2 for z in result[1::2])
            expected = one(q if len(fault) <= 1 else -q, 0.5)
            assert abs(p - expected) < 1e-14
            assert all(abs(z) < 1e-14 for j, z in enumerate(result)
                       if bool(j & A) != bool(j & D))
    print("All 16 columns per circuit checked for 0, 1 and 2 flips.")
    print("Every single flip corrected. Each pair inverted the bit.")
    print("Pulses and integrated interaction norm / (pi*hbar) including the write")
    print("No flip 11 and 9. One injected flip 12 and 10.")


def cutoff_test():
    # Direct quadrature of the compressed effect using normalized Hermite functions.
    mu, sigma, a = 1.0, 1 / sqrt(2), 0.5
    alpha = mu / sqrt(2)
    direct = integral(lambda q: density(q, mu, sigma) * one(-q, a), -12, 12)
    print(f"Coherent mean +1, variance 1/2, a=0.5. Full error {direct:.12f}")
    print("Levels    compressed error    absolute gap     trace bound")
    for n in (4, 8, 12):
        coeff = [alpha ** k / sqrt(factorial(k)) for k in range(n)]
        norm2 = fsum(c * c for c in coeff)
        # Geometric majorant for the Poisson tail starting at k=60.
        remainder = alpha**120 / factorial(60) / (1 - alpha**2 / 61)
        missing = exp(-alpha ** 2) * (remainder + fsum(
            alpha ** (2*k) / factorial(k) for k in range(n, 60)))
        assert abs(norm2 * exp(-alpha ** 2) + missing - 1) < 1e-14

        def law(q):
            old, curr = 0.0, exp(-q * q / 2) / pi ** 0.25
            amp = 0.0
            for k, ck in enumerate(coeff):
                amp += curr * ck
                old, curr = curr, sqrt(2 / (k+1)) * q * curr - sqrt(k / (k+1)) * old
            return amp * amp / norm2

        assert abs(integral(law, -12, 12) - 1) < 2e-12
        error = integral(lambda q: law(q) * one(-q, a), -12, 12)
        assert abs(error - direct) <= sqrt(missing)
        print(f"{n:6d}      {error:.12f}      {abs(error-direct):.5e}     {sqrt(missing):.5e}")


def field_test():
    # Readout weight from receiver.py, in units R = c = hbar = 1.
    # Cref is a supplied calibration using the rounded finest-grid result.
    cref = 0.075579680

    def raw(r):
        return exp(-16*r*r / (1-16*r*r)) if 0 <= r < 0.25 else 0

    def norm_sq(n):
        z = integral(lambda r: 4*pi*r*r*raw(r), 0, 0.25, n)
        return integral(lambda r: 4*pi*r*r*(raw(r)/z)**2, 0, 0.25, n)

    norm = norm_sq(8192)
    assert abs(norm - norm_sq(4096)) < 1e-10
    factor = (216*pi)**2 * norm / cref
    print(f"Collective field option. Squared spatial norm {norm:.9f}, Cref {cref:.9f}")
    print(f"Energy factor {factor:.7e}, one write for means +/-1, variance 1, a=0.5 "
          f"{factor*write_cost(0.5):.7e} hbar*c/R")


if __name__ == "__main__":
    gaussian_test()
    circuit_test()
    cutoff_test()
    field_test()

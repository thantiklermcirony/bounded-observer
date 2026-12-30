"""R416. Exact finite checks, floating trigonometric comparisons and a count test."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, cos, pi
from cmath import exp


def avg(d, values):
    return sum(comb(d, j) * v for j, v in enumerate(values)) / (1 << d)


def amplitude(d, delta, a):
    return ((1 + a * exp(1j * delta)) / 2)**d


def check_moments(d, common, step):
    # Integer elapsed time. Nominal tick is 4d units. Each sign is equiprobable.
    dist = []
    for j in range(d+1):
        counts = Counter()
        for rate in (-common, common):
            for k in range(j+1):
                time = j*(4*d+rate) + (2*k-j)*step
                counts[time] += comb(j, k)
        assert sum(counts.values()) == 2**(j+1)
        dist.append({t: Q(c, 2**(j+1)) for t, c in counts.items()})
    for power in range(d+1):
        gap = sum((-1)**j * comb(d, j) * sum(p*t**power for t, p in law.items())
                  for j, law in enumerate(dist))
        assert (gap == 0) == (power < d)
    # Compare the two original readout probabilities using every elapsed time.
    direct = sum((-1)**(j+1) * comb(d, j)
                 * sum(float(p)*(1-cos(t*pi/(4*d))) for t, p in law.items())
                 for j, law in enumerate(dist)) / 2**d
    expected = amplitude(d, common*pi/(4*d), cos(step*pi/(4*d))).real
    assert abs(direct-expected) < 1e-12


def check_bounds():
    count = 0
    for d in [2, 3, 4, 8, 17, 32, 64]:
        for h in [0, .4, .93, .99, 1]:
            r = h*pi/d
            for s in [0, .25*pi/d, pi/d, pi/2]:
                q = cos(s)
                floor = min(amplitude(d, r, a).real for a in [q, 1])
                assert floor > -1e-13
                for i in range(11):
                    a = q+(1-q)*i/10
                    for k in range(11):
                        delta = r*(2*k/10-1)
                        z = amplitude(d, delta, a)
                        assert z.real >= floor-1e-13
                        assert abs(z-avg(d, (a**j*exp(1j*j*delta)
                                             for j in range(d+1)))) < 1e-12
                        assert abs(z.real-1j*(1j*z).real - z) < 1e-12
                        count += 1
    return count


def tail(n, k, p):
    return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k, n+1))


def main():
    for d in (2, 3, 4, 8, 16, 32):
        for c, s in [(4, 0), (0, 4), (2, 1)]:
            check_moments(d, c, s)
    print("18 elapsed-time laws | exact lower moments and direct readout passed")
    print("Bound and complex expansion comparisons", check_bounds())
    print("d     common     independent    fixed-offset magnitude")
    for d in (2, 4, 8, 16, 32, 64):
        r = pi/d
        z = amplitude(d, r, 1)
        independent = amplitude(d, 0, cos(r)).real
        assert abs(z.real) < 1e-12
        assert abs(independent - cos(r/2)**(2*d)) < 1e-12
        assert abs(z.imag - cos(r/2)**d) < 1e-12
        print(f"{d:2d}    {abs(z.real):.6f}      {independent:.6f}       {abs(z):.6f}")
    assert 1-32*(Q(22,7)/64)**2 > Q(92,100)
    n, k = 48, 36
    left = tail(n, k, Q(55,100))
    right = 1-tail(n, k, Q(91,100))
    assert max(left, right) < Q(1,100)
    print(f"At least {k} of {n} matches | worst false independent {float(left):.8f}")
    print(f"At most {k-1} of {n} matches | worst false common {float(right):.8f}")


if __name__ == "__main__":
    main()

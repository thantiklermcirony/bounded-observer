"""Deterministic 16-bit mask menus and exhaustive disagreement checks.
Run with Python 3.11 or later. Standard library only. No observed trials.
"""
from fractions import Fraction as F
from math import ceil, comb, log

N = 1 << 16


def power(x, exponent, modulus):
    """Small binary-polynomial powers. Integer bit j is the coefficient of t**j."""
    size = 1 << (modulus.bit_length() - 1)

    def product(a, b):
        w = 0
        while a:
            if a & 1:
                w ^= b
            a >>= 1
            b <<= 1
            if b >= size:
                b ^= modulus
        return w

    result = 1
    while exponent:
        if exponent & 1:
            result = product(result, x)
        x = product(x, x)
        exponent >>= 1
    return result


def point(m, x):
    if m == 32:
        # A length-32 binary linear code with a circulant second block.
        if x < 16:
            return (1 << x) if x < 15 else 0
        j = x - 16
        return (1 << 15) | sum(((311 >> ((j-i) % 16)) & 1) << i for i in range(15))
    if m == 64:
        q = 0b1000011
        z = power(x, 9, q)
        three = (z & 3) | ((z >> 1) & 4)
        return x | (power(x, 5, q) << 6) | (three << 12) | ((power(x, 21, q) & 1) << 15)
    if m == 128:
        q = 0b10000011
        return x | (power(x, 3, q) << 7) | ((power(x, 5, q) & 3) << 14)
    if m == 256:
        return x | (power(x, 3, 0b100011101) << 8)
    raise ValueError(m)


def menu(m):
    if m == 17:
        return [0] + [1 << j for j in range(16)]
    return [point(m, x) for x in range(m)]


def spectrum(A):
    """Unnormalized Walsh sums over every 16-bit difference."""
    count = [0] * N
    for x in A:
        count[x] += 1
    stride = 1
    while stride < N:
        for base in range(0, N, 2 * stride):
            for i in range(base, base + stride):
                a, b = count[i], count[i + stride]
                count[i], count[i + stride] = a + b, a - b
        stride *= 2
    return count


def moments(m):
    A = menu(m)
    assert len(set(A)) == m and all(0 <= a < N for a in A)
    H = spectrum(A)
    assert H[0] == m and sum(x * x for x in H) == N * m
    peak = max(map(abs, H[1:]))
    d = next(d for d in range(1, N) if abs(H[d]) == peak)
    assert abs(sum((-1)**((x & d).bit_count()) for x in A)) == peak
    return peak, d, sum(abs(x) == peak for x in H[1:])



CERTS = {
    64: (14, 619, (170842, 4659424, 23429490)),
    128: (18, 29, (27686, 1000125)),
    256: (22, 47, (44370, 2731135)),
}


def certificate(m):
    """Nonnegative coefficients on normalized even Krawtchouk polynomials."""
    h, b, c = CERTS[m]

    def poly(x):
        result = F(0)
        for r, w in enumerate(c, 1):
            j = 2 * r
            k = sum((-1)**i * comb(x, i) * comb(m - x, j - i) for i in range(j + 1))
            result += F(w * k, comb(m, j))
        return result

    assert poly(0) < (N - 1) * b
    assert all(poly(x) <= -b for x in range((m-h)//2, 1+(m+h)//2))
    return h + 2


def attempts(alpha):
    """At most five reader losses, exactly calibrated phase verifier."""
    q = F(1266, 100000)
    assert (1 - 2 * q)**2 > F(95, 100)
    rate = 1 - F(2, 3) * q * (1 - alpha**2)
    t = ceil(log(.01 / 3**5) / log(float(rate)))
    assert 100 * 3**5 * rate**t <= 1 < 100 * 3**5 * rate**(t-1)
    return t


def main():
    expected = {
        17: (15, 1, 17),
        32: (18, 1, 128),
        64: (20, 32768, 1408),
        128: (32, 17416, 1008),
        256: (32, 256, 5440),
    }
    assert sum(comb(23, i) for i in range(3)) * N > 2**23
    print("m  floor  peak  witness  ties  distance  alpha  G-general%  G-exact%  trials")
    for m, row in expected.items():
        peak, d, ties = moments(m)
        assert (peak, d, ties) == row
        floor = certificate(m) if m in CERTS else {17: 15, 32: 16}[m]
        assert floor <= peak
        alpha = F(peak, m)
        rates = [max(F(0), 1 - F(1, 100) / (1 - b))**2 for b in (alpha, alpha**2)]
        print(m, floor, peak, d, ties, (m-peak)//2, alpha,
              *(f"{float(100 * g):.3f}" for g in rates), attempts(alpha))


if __name__ == "__main__":
    main()

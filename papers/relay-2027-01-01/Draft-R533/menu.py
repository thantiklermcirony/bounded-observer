"""Deterministic 16-bit mask menus and exhaustive disagreement checks.
Run with Python 3.11 or later. Standard library only. No observed trials.
"""
from fractions import Fraction as F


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


def main():

    m = 64
    V = menu(m)
    H = spectrum(V)
    peak = max(map(abs, H[1:]))
    delta = F(m-peak, 2*m)
    assert len(set(V)) == m and H[0] == m and peak == 20 and delta == F(11,32)
    assert all(sum(1-2*((x&v).bit_count()&1) for v in V) == H[x] for x in range(N))
    print('64 labels, 65535 differences, signed distance',delta)
    print(' '.join(f'{v:04x}' for v in V))

if __name__=='__main__':
    main()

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


def main():
    from math import sqrt
    m = 64
    V = menu(m)
    H = spectrum(V)
    peak = max(map(abs, H[1:]))
    delta = F(m-peak, 2*m)
    assert len(set(V)) == m and H[0] == m and peak == 20 and delta == F(11,32)
    print(f"{N} words, {m} masks, peak={peak}, signed distance={delta}")
    print('masks in hexadecimal:', ' '.join(f'{v:04x}' for v in V))
    # Recheck all distances by direct evaluation, with a sign for orientation.
    assert all(sum(1-2*((x&v).bit_count() & 1) for v in V) == H[x] for x in range(N))
    print("common at loss 0.005 >=", 1-2*max(4,1/delta)*F(5,1000))
    print("fresh at joint loss 0.004 >=", 1-2*F(4,1000)/delta)
    emin = (1-sqrt(1-2*delta*(1-F(18,N))))/2
    assert emin > .22
    print(f"minimum verifier error bound for D=18: {emin:.8f}")
    p0 = delta * F(1,20)/2
    for k in [0, 5]:
        base = 1-p0 if k==0 else 1-2*p0/3
        t = ceil(log(.01/3**k)/log(base))
        assert 3**k*base**t <= F(1,100) < 3**k*base**(t-1)
        print(f"risk <= 1% at {t} rounds with <= {k} losses, p0={p0}")
    flips = [0]+list(range(1,256))+[x<<8 for x in range(1,256)]
    assert len(set(flips))==511
    assert all(sum((x>>j)&1 for x in flips)==128 for j in range(16))
    for half in [0,1]:
        # Each branch has 511 tickets, with one unchanged possibility.
        tickets = [0]+[x<<(8*half) for x in range(1,256) for _ in range(2)]
        assert all((x>>(8*(1-half)))&255 == 0 for x in tickets)
    p=F(383,511)
    print(f"single independent bit, probability of detection={1-float(p):.9f}")
    print(f"16 iid probes miss all={float(p**16):.9f}")
    assert p**16 < F(1,100) < p**15
    # Against a fixed candidate with the entire original word retained, zero
    # mismatch conditional on the word is automatic only in the faithful model.
    print(f"one swap, detection=1/4; 16 misses={.75**16:.9f}")
    # For every word the n=16 attack can select a reported index at no loss.
    # After hiding U, sent labels have identical uniform frequencies at every index.
    for n in range(2,9,2):
        b=n//2
        size=1<<n
        L=2*(1<<b)-1
        counts=[[0]*size for _ in range(n)]
        for u in range(size):
            for j in range(n):
                for k in range(1<<b):
                    x=u^(k<<(0 if j>=b else b))
                    assert (u^x)&(1<<j)==0
                    counts[j][x] += 1 if k==0 else 2
        assert all(c==L for row in counts for c in row)
    print('exact hidden-source marginal equivalence checked at n = 2,4,6,8')

if __name__ == '__main__':
    main()

"""R364. One fixed source link, 105 retained labels, and a finite reader.

Pure Python 3.11+. All checks except the Fourier shift use integer arithmetic.
The test acts on basis strings. It never allocates the full history space.
"""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import comb, pi


WORDS = ((0, 0, 1, 1, 2, 2, 3, 3), (0, 1, 1, 2, 3, 2, 2, 1))
PATTERNS = tuple((k, w[j:]+w[:j]) for k, w in enumerate(WORDS, 1)
                 for j in range(8))
LOOKUP = {word+(word[0],): tag for tag, word in PATTERNS}
STEPS, N = 105 + 104 + 16*(9+1+9) + 96 + 1, 768


def train(y):
    # One forward addition and one inverse addition per comparison.
    temp = tag = 0
    for label, w in PATTERNS:
        mismatches = tuple(a != b for a, b in zip(y, w+(w[0],)))
        for bit in mismatches:
            temp = (temp+bit) % 10
        if not temp:
            tag = (tag+label) % 3
        for bit in reversed(mismatches):
            temp = (temp-bit) % 10
        assert temp == 0
    return tag


def read(y):
    assert len(y) == 105
    tag = train(y[:9])
    miss = 0
    for i in range(8, 104):
        wrong = (y[i], y[i+1]) != (y[i % 8], y[(i+1) % 8])
        miss = (miss+wrong) % 97
    flag = 0 if tag == 0 or miss > 2 else tag + 2*int(miss > 0)
    return tag, miss, flag


def checks():
    assert len(LOOKUP) == 16
    for y in product(range(4), repeat=9):
        assert train(y) == LOOKUP.get(y, 0)
    print("All 262144 training records checked. Exactly 16 orientations accepted.")
    counts = [0]*5
    for tag, w in PATTERNS:
        y = (w*14)[:105]
        assert read(y) == (tag, 0, tag)
        assert len(set(zip(y, y[1:]))) == 8
        # A separate calibration run omits the first post-training source step.
        held = y[:9]+y[8:104]
        assert read(held) == (tag, 95 + int(w[0] != w[1]), 0)
        for j, x in enumerate(y):
            for value in range(4):
                if x == value:
                    continue
                new = y[:j]+(value,)+y[j+1:]
                a, m, f = read(new)
                counts[f] += 1
                if j < 9:
                    assert a == f == 0
                else:
                    assert (a, m, f) == (tag, 1 if j == 104 else 2, tag+2)
    assert counts == [432, 0, 0, 2304, 2304]
    print("Single substitutions on all 16 histories. Flag counts 0..4:", counts)
    print("Holding the first post-training step spoils at least 95 of 96 edges.")
    # One step per history position, identical four-symbol observation.
    for tag, word in enumerate(WORDS, 1):
        for launch in range(8):
            x = launch
            y = [0]*105
            for j in range(105):
                y[j] = (y[j]+word[x]) % 4
                if j < 104:
                    x = (x+1) % 8
            assert x == launch and read(tuple(y)) == (tag, 0, tag)
            for j in reversed(range(105)):
                y[j] = (y[j]-word[x]) % 4
                if j:
                    x = (x-1) % 8
            assert x == launch and not any(y)
    # A fixed one-label source never passes either condition.
    assert all(read((a,)*105)[-1] == 0 for a in range(4))
    # Check the Fourier exponential at one source step.
    for i, j in product(range(8), repeat=2):
        z = sum(exp(2j*pi*m*(i-j-1)/8) for m in range(-4, 4))/8
        assert abs(z-int(i == (j+1) % 8)) < 1e-13
    print("Both cyclic sources, inverse writes, four constant controls and 64 Fourier entries passed.")


def clock():
    assert STEPS == 610
    for j in range(N+1):
        # The neighboring terms in the clock equation have opposite phases.
        # Squaring their nonnegative factors leaves integer equalities.
        if j:
            assert j*(N-j+1)*comb(N, j-1) == j*j*comb(N, j)
        if j < N:
            assert (j+1)*(N-j)*comb(N, j+1) == (N-j)**2*comb(N, j)
    fail = F(sum(comb(N, j)*15**j for j in range(STEPS)), 16**N)
    upper = 2**(STEPS-1) * F(17, 32)**N
    assert fail < upper < F(3, 10**28)
    print("All 769 clock rows agree with the binomial amplitudes.")
    print(f"Failure at 15/16: {float(fail):.7g}. Markov bound: {float(upper):.7g}.")
    dims = (N+1)*8*4**105*10*3*97*5
    print("Joint dimension, rounded up in binary digits:", (dims-1).bit_length())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    checks()
    clock()

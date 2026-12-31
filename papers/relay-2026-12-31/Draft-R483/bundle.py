"""Exact permutation joins and direct averages of finite moving bundles. Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import product


def join(d, n):
    # Close the two internal legs against a swap in the computational basis.
    # Cycles send the last coordinate into the first. No normalizing factor.
    for inputs in product(range(d), repeat=n):
        outcomes = Counter()
        for x, y in product(range(d), repeat=2):
            first = (x,) + inputs[:2]  # (a,b,x) -> (x,a,b)
            second = inputs[-1:] + (y,) + inputs[2:-1]  # (y,c,...,z) -> (z,y,...)
            if first[-1] == y and second[0] == x:
                outcomes[first[:-1] + second[1:]] += 1
        assert outcomes == {inputs[-1:] + inputs[:-1]: 1}


def labels(m):
    x, z = (1, 0), (0, 1)
    base = (x, z, (-1, -1)) if m % 2 else (x, z, (-1, 0), (0, -1))
    return base + (x, (-1, 0)) * ((m - len(base)) // 2)


def motions(d, m):
    points = tuple(product(range(d), repeat=2))
    p = labels(m)
    for wires in product(points, repeat=m):
        test = sum(t * a - s * b for (s, t), (a, b) in zip(wires, p))
        if test % d == 0:
            yield wires


def observable(d, m, paired):
    # Integer entries of Q_m, or Q_3 tensor (2S-I).
    q = Counter()
    for col in product(range(d), repeat=m):
        v = col[:3] if paired else col
        for row, sign in ((v[-1:] + v[:-1], 1), (v[1:] + v[:1], -1)):
            if paired:
                q[row + col[-2:][::-1], col] += 2 * sign
                q[row + col[-2:], col] -= sign
            else:
                q[row, col] += sign
    return {k: n for k, n in q.items() if n}


def direct(d, m, ensemble, paired=False):
    # Direct Frobenius pairing from the computational basis, all wire motions.
    # For d=2,3 one relation among roots suffices. All arithmetic is exact.
    assert d in (2, 3)
    q = observable(d, m, paired)
    hist = [0] * d
    for wires in ensemble:
        s, t = zip(*wires)
        shift = {v: tuple((a + b) % d for a, b in zip(v, s))
                 for v in product(range(d), repeat=m)}
        for (a, b), coeff in q.items():
            n = coeff * q.get((shift[a], shift[b]), 0)
            if n:
                k = sum(u * (i - j) for u, i, j in zip(t, a, b))
                hist[k % d] += n
    assert len(set(hist[1:])) == 1
    return Fraction(hist[0] - hist[1], len(ensemble) * sum(v*v for v in q.values()))


def example(d, m, prediction):
    ensemble = list(motions(d, m))
    assert len(ensemble) == d ** (2*m-1)
    for j in range(m):
        freqs = Counter(v[:j]+v[j+1:] for v in ensemble)
        assert len(freqs) == d ** (2*m-2) and set(freqs.values()) == {d}
    value = direct(d, m, ensemble)
    assert value == prediction
    print(f"D={d}, m={m}, draws={len(ensemble)}, all {m} deletion laws uniform,"
          f" full cycle ratio={value}")
    if (d, m) == (2, 5):
        value = direct(d, m, ensemble, True)
        assert value == Fraction(1, 18)
        print(f"D=2, m=5, triple and centered pair ratio={value}")


if __name__ == "__main__":
    for d, n in product((2, 3), range(4, 8)):
        join(d, n)
    print("Direct cycle joins passed for D=2,3 and lengths 4 to 7.")
    example(2, 4, Fraction(0))
    example(3, 4, Fraction(1, 216))
    example(2, 5, Fraction(1, 120))

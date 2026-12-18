"""Three fictional worlds with identical assisted outcomes. Exact rational arithmetic.
See branches/ida/transfer.md. No participant data, devices or clinical estimates.
"""
from fractions import Fraction as F


def sequence(b, mask=F(1), retention=F(1, 2), assisted=4, unaided=2):
    x = F(0)
    path = []
    for i in range(assisted + unaided):
        u = int(i < assisted)
        probability = F(1, 2) + x + u * (F(1, 5) - mask * x)
        assert 0 <= probability <= 1
        path.append(probability)
        x = retention * x + b * u
    return tuple(path)


def check():
    for sign in (1, 0, -1):
        b = F(sign, 25)
        path = sequence(b)
        assert path[:4] == (F(7, 10),) * 4
        for i in range(2):
            assert path[4 + i] == F(1, 2) + sign * F(3, 40 * 2**i)
        print("carryover term", str(b).rjust(5), " | ",
              "  ".join(f"{100 * float(x):.2f}%" for x in path))
    # A weaker mask can reveal the same product with a smaller underlying change.
    a = sequence(F(1, 25), F(1, 2))
    b = sequence(F(1, 50), F(0))
    assert a[:4] == b[:4] and a[4] != b[4]
    print("Partial masking: same assisted path, distinct transitions", a[4], b[4])


if __name__ == "__main__":
    check()

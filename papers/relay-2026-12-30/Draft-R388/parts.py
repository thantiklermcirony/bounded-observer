"""Exact finite examples for Parts.md. Use Python 3.11 with assertions."""
from fractions import Fraction
from itertools import permutations, product


def swap(x, y):
    return y, x, 1


def identity(x, y):
    return x, y, 1


def overlap(d, word_a, word_b, copies=3):
    """Normalized signed trace of A†B for real monomial matrices."""
    def run(word, inputs):
        v = list(inputs)
        phase = 1
        for gate, i, j in word:
            v[i], v[j], s = gate(v[i], v[j])
            phase *= s
        return v, phase

    score = 0
    for inputs in product(range(d), repeat=copies):
        u, a = run(word_a, inputs)
        v, b = run(word_b, inputs)
        if u == v:
            score += a*b
    return Fraction(score, d**copies)


def cross(d, gate_a, gate_b, reverse_first=False):
    a = (gate_a, 1, 0) if reverse_first else (gate_a, 0, 1)
    b = (gate_b, 0, 2)
    return overlap(d, [a, b], [b, a])**2


def bit_swap(i):
    def gate(x, y):
        z = (x ^ y) & (1 << i)
        return x ^ z, y ^ z, 1
    return gate


def phase(x, y):
    return -1 if ((x & 1 and (y & 6) == 6) ^
                  (y & 1 and (x & 6) == 6)) else 1


def dress(gate):
    def dressed(x, y):
        u, v, s = gate(x, y)
        return u, v, s*phase(x, y)*phase(u, v)
    return dressed


def two_copy_tests(d, gates):
    # Compare signed traces of all subset products with genuine qubit exchanges.
    for i, gate in enumerate(gates):
        assert overlap(d, [(gate, 0, 1)]*2, [], 2) == 1
        assert overlap(d, [(gate, 0, 1)], [(gate, 1, 0)], 2) == 1
        for g in gates[:i]:
            a, b = (g, 0, 1), (gate, 0, 1)
            assert overlap(d, [a, b], [b, a], 2) == 1
    for mask in range(1 << len(gates)):
        word = [(u, 0, 1) for j, u in enumerate(gates) if mask >> j & 1]
        assert overlap(d, word, [], 2) == Fraction(1, 1 << mask.bit_count())
    assert overlap(d, word, [(swap, 0, 1)], 2) == 1


def exact_examples():
    gates = [bit_swap(i) for i in range(3)]
    rivals = [dress(g) for g in gates]
    for gs in (gates, rivals):
        two_copy_tests(8, gs)
    for a, b in permutations(gates, 2):
        for reverse in (False, True):
            assert cross(8, a, b, reverse) == 1
    score = cross(8, rivals[0], rivals[1])
    assert score == Fraction(9,16)
    print("Three qubits: all pair tests and subset traces agree.")
    print("Three-copy overlap score, true and dressed for labels 1,2:", 1, score)

    # Recover the single-factor projection on every matrix unit |x><z|.
    for i, g in enumerate(gates):
        for x, z in product(range(8), repeat=2):
            coeff = {}
            for y in range(8):
                a, b, s = g(x, y)
                c, e, t = g(z, y)
                if a == c:
                    coeff[b,e] = coeff.get((b,e),0) + Fraction(s*t,8)
            target = {}
            if (x ^ z) & ~(1 << i) == 0:
                target = {(v | (x & (1 << i)), v | (z & (1 << i))): Fraction(1,4)
                          for v in range(8) if not v >> i & 1}
            assert coeff == target
    print("Recovered transfer projection on 192 matrix units.")

    # Sharing only the first leg is insufficient. Use one-sided phases.
    def a(x, y):
        return x, y, (-1)**y
    def b(x, y):
        return y, x, (-1)**y
    assert overlap(2, [(a,0,1),(b,0,1)], [(swap,0,1)], 2) == 1
    assert cross(2, a, b) == cross(2, b, a) == 1
    assert cross(2, a, b, True) == 0
    print("One-sided test passes, opposite orientation has score zero.")


def prime_obstruction():
    print("prime dimension | overlap score | best exact first-gate score")
    for d in [5,7,11,17,29,47]:
        n = (d-1)//2
        def a(x, y):
            return identity(x, y) if max(x, y) == d-1 else bit_swap(0)(x, y)
        def b(x, y):
            u, v, s = a(x, y)
            return v, u, s
        assert overlap(d, [(a,0,1),(b,0,1)], [(swap,0,1)], 2) == 1
        score = (1 - Fraction(4*n*n,d**3))**2
        assert cross(d, a, b) == cross(d, b, a) == score
        assert cross(d, a, b, True) == cross(d, b, a, True) == score
        same = overlap(d, [(a,0,1)], [], 2)
        whole = overlap(d, [(a,0,1)], [(swap,0,1)], 2)
        assert same == Fraction(2*n*n+4*n+1, d*d)
        assert whole == Fraction(4*n+1, d*d)
        print(d, score, max(same**2,whole**2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    exact_examples()
    prime_obstruction()

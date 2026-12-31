"""R484. Small exact checks of balanced trace readout and phase recovery.

Run with python -B orientation.py. Standard library only. The complex examples
use Gaussian integers with all intermediate components below 2**53. The
finite phase searches use integer exponents, without evaluating cosines.
"""
from itertools import permutations, product
from math import factorial, prod


# A monomial unitary stores (destination, coefficient) for each basis ket.
def dagger(u):
    v = [None] * len(u)
    for j, (t, c) in enumerate(u):
        v[t] = j, c.conjugate()
    return tuple(v)


def trace(gates, word):
    total = 0
    for j in range(len(gates[1])):
        t, c = j, 1
        for letter in reversed(word):
            t, a = gates[letter][t]
            c *= a
        if t == j:
            total += c
    return total


def signed_readout(gates, words):
    """Sum diagonal entries of (SP + P^-1 S) A S A* on actual basis kets.

    A applies only forward devices on the positive slots. A* occurs on the
    other side of the density matrix. The output includes the D**(2N) factor.
    """
    letters = sum(words, ())
    slots = range(len(letters))
    positive = [i for i in slots if letters[i] > 0]
    swaps = [-1] * len(letters)
    for i in positive:
        j = next(t for t in slots if letters[t] == -letters[i] and swaps[t] < 0)
        swaps[i], swaps[j] = j, i
    assert min(swaps) >= 0
    # P acts on an index tuple by reading the next slot of each cycle.
    p = []
    for word in words:
        start = len(p)
        p.extend(start + (j + 1) % len(word) for j in range(len(word)))
    pinv = [p.index(i) for i in slots]
    value = 0
    for ket in product(range(len(gates[1])), repeat=len(letters)):
        t, scale = list(ket), 1
        for i in positive:
            t[i], a = gates[-letters[i]][t[i]]
            scale *= a
        t = [t[j] for j in swaps]
        for i in positive:
            t[i], a = gates[letters[i]][t[i]]
            scale *= a
        sp = tuple(t[p[swaps[j]]] for j in slots)
        ps = tuple(t[swaps[pinv[j]]] for j in slots)
        value += scale * ((sp == ket) + (ps == ket))
    expected = prod(trace(gates, w) for w in words)
    assert value == 2 * expected.real
    return int(value.real) // 2


def det_terms(letter, d):
    """Terms for d! times the determinant of the specified signed letter."""
    for p in permutations(range(d)):
        visited, words = set(), []
        for j in range(d):
            if j in visited:
                continue
            n = 0
            while j not in visited:
                visited.add(j)
                n += 1
                j = p[j]
            words.append((letter,) * n)
        yield (-1) ** (d - len(words)), tuple(words)


def readout_tests():
    a = ((0, 1), (1, 1j), (2, -1))
    b = ((1, 1), (2, 1), (0, 1))
    gates = {1: a, -1: dagger(a), 2: b, -2: dagger(b)}
    comm = (1, 2, -1, -2)
    assert trace(gates, comm) == -1 + 2j
    assert signed_readout(gates, (comm,)) == -1
    count = 0
    for w in permutations(comm):
        for cuts in range(8):
            words, start = [], 0
            for j in range(4):
                if j == 3 or cuts & (1 << j):
                    words.append(w[start:j + 1])
                    start = j + 1
            signed_readout(gates, tuple(words))
            count += 1
    print("Four-slot contractions:", count, "passed. Commutator -1+2i reads -1.")

    u = ((0, 1), (1, 1), (2, 1j))
    gates = {1: u, -1: dagger(u)}
    terms = tuple(det_terms(-1, 3))
    value = sum(sign * signed_readout(gates, ((1,),) * 3 + ws)
                for sign, ws in terms)
    assert value == 11 * factorial(3)
    print("Six-slot determinant correction: 6 terms give real part 11.")
    for second, target in [(u, 125), (dagger(u), 117)]:
        gates.update({2: second, -2: dagger(second)})
        # Trace expansion only here, avoiding a twelve-slot tensor.
        total = 0
        for sign, ws in terms:
            for sign2, ws2 in det_terms(2, 3):
                words = ((1,),) * 3 + ((-2,),) * 3 + ws + ws2
                letters = sum(words, ())
                assert all(letters.count(i) == letters.count(-i) for i in (1, 2))
                total += sign * sign2 * prod(trace(gates, w) for w in words)
        assert total.real == target * factorial(3) ** 2
    print("Two-generator determinant cross terms: 125 and 117.")


def relations(d, charges):
    """Greedy subgroup filtration. Each row is a signed monomial exponent."""
    s, n = len(charges[0]), len(charges)
    subgroup = {(0,) * s: (0,) * n}
    rows, orders = [], []
    for i, v in enumerate(charges):
        k = next(t for t in range(1, d + 1)
                 if tuple(t * a % d for a in v) in subgroup)
        b = subgroup[tuple(k * a % d for a in v)]
        row = tuple(k * (i == j) - b[j] for j in range(n))
        rows.append(row)
        if k > 1:
            assert d % k == 0
            orders.append(k)
            subgroup = {
                tuple((x + t * y) % d for x, y in zip(h, v)):
                tuple(c + t * (j == i) for j, c in enumerate(coeff))
                for h, coeff in subgroup.items() for t in range(k)
            }
            assert len(subgroup) == prod(orders)
    degree = max(sum(map(abs, row)) for row in rows)
    assert degree <= 1 + sum(k - 1 for k in orders) <= 1 + s * (d - 1)
    return rows, orders, degree


def orbit_test(d, q, charges):
    """Compare relation data to all independent d-th roots and conjugation."""
    assert q % d == 0
    s, n = len(charges[0]), len(charges)
    rows, orders, degree = relations(d, charges)

    def cosine_key(t):
        return min(t % q, -t % q)

    def key(x):
        r = [sum(a * b for a, b in zip(x, row)) % q for row in rows]
        pivot = next((a for a in r if 2 * a % q), 0)
        return tuple((cosine_key(a), cosine_key(a - pivot)) for a in r)

    shifts = {tuple((q // d) * (sum(a * b for a, b in zip(v, t)) % d)
                    for v in charges) for t in product(range(d), repeat=s)}
    seen, keys = set(), set()
    for x in product(range(q), repeat=n):
        if x in seen:
            continue
        signature = key(x)
        assert signature not in keys
        keys.add(signature)
        orbit = {tuple((sign * a + b) % q for a, b in zip(x, shift))
                 for shift in shifts for sign in (1, -1)}
        assert all(key(y) == signature for y in orbit)
        seen.update(orbit)
    assert len(seen) == q ** n
    print("D", d, "phase grid", q, "orders", orders, "degree", degree,
          "tuples", len(seen), "orbits", len(keys))


def gram_det(matrix):
    """Fraction-free elimination. Only the last word may be dependent."""
    previous = 1
    while len(matrix) > 1:
        pivot = matrix[0][0]
        assert pivot.imag == 0 and pivot.real > 0
        new = []
        for row in matrix[1:]:
            entries = []
            for x, y in zip(row[1:], matrix[0][1:]):
                a = pivot * x - row[0] * y
                assert abs(a.real) < 2**52 and abs(a.imag) < 2**52
                assert a.real % previous == a.imag % previous == 0
                entries.append(complex(a.real // previous, a.imag // previous))
            new.append(entries)
        matrix, previous = new, int(pivot.real)
    return matrix[0][0]


def basis_by_trace(lookup):
    """Read Gram entries and final multiplication entries for two qutrit gates."""
    basis, queue = [()], [(1,), (2,)]
    while queue and len(basis) < 9:
        w = queue.pop(0)
        trial = basis + [w]
        gram = [[lookup(tuple(-i for i in u[::-1]) + v)
                 for v in trial] for u in trial]
        if gram_det(gram):
            basis.append(w)
            queue.extend([(1,) + w, (2,) + w])
    for u, v in product(basis, repeat=2):
        for a in (1, 2):
            lookup(tuple(-i for i in u[::-1]) + (a,) + v)
    return basis


def adaptive_test():
    # Determinant-one, noncommuting monomial gates. Traces lie in Z[i].
    u = ((1, 1j), (0, 1), (2, 1j))
    v = ((0, -1), (2, 1), (1, 1))
    gates = {1: u, -1: dagger(u), 2: v, -2: dagger(v)}
    table = {}

    def record(word):
        if word not in table:
            table[word] = trace(gates, word)
        return table[word]

    basis = basis_by_trace(record)
    assert len(basis) == 9 and max(map(len, table)) <= 17
    words = [w for w in table if table[w]]
    z = [table[w] for w in words]
    charges = [tuple((w.count(a) - w.count(-a)) % 3 for a in (1, 2))
               for w in words]
    rows, orders, degree = relations(3, charges)
    assert orders == [3, 3] and degree <= 5

    def evaluate(row, values):
        return prod((x if n > 0 else x.conjugate()) ** abs(n)
                    for x, n in zip(values, row) if n)

    # Simulate exact real means at the invariant level.
    r = [evaluate(row, z) for row in rows]
    pivot = next(x for x in r if x.imag)
    assert abs(pivot.imag) == 1
    readings = [((x * x.conjugate()).real, y.real, (y * pivot.conjugate()).real)
                for x, y in zip(z, r)]
    # For this example the Gaussian integer grid supplies a convenient root.
    # In general one takes complex roots and keeps the residual root freedom.
    grid = [complex(a, b) for a, b in product(range(-3, 4), repeat=2)]
    for sign in (1, -1):
        recovered = []
        for i, (norm, re, pair) in enumerate(readings):
            target = complex(re, sign * (pair - re * pivot.real))
            factor = evaluate(rows[i], recovered)
            (root,) = [x for x in grid if (x * x.conjugate()).real == norm
                       and x ** rows[i][i] * factor == target]
            recovered.append(root)
        decoded = dict.fromkeys(table, 0)
        decoded.update(zip(words, recovered))
        assert basis_by_trace(decoded.__getitem__) == basis
        assert all(decoded[w] == (x if sign == pivot.imag else x.conjugate())
                   for w, x in table.items())
    print("Adaptive qutrit basis", len(basis), "traces", len(table),
          "nonzero", len(words), "max length", max(map(len, table)),
          "both orientations recovered")


if __name__ == "__main__":
    readout_tests()
    orbit_test(3, 6, [(0,), (0,), (0,)])
    orbit_test(3, 6, [(1, 0), (0, 1), (2, 2), (0, 0)])
    orbit_test(4, 8, [(2, 0), (0, 2), (1, 1), (1, 0), (3, 1)])
    orbit_test(6, 12, [(2, 0), (0, 3), (1, 1), (1, 4)])
    orbit_test(6, 12, [(2, 0), (4, 0), (0, 3)])
    adaptive_test()

"""Exact two-visit comparison for R445. Python 3.11 standard library."""
from fractions import Fraction as F
from itertools import product


P = (F(1), F(49, 64))
C = F(5, 6)
A = ((P[0], F(35, 48)), (F(35, 48), P[1]))
WORDS = tuple(product((0, 1), repeat=2))
V = (F(21, 29), F(-20, 29))
PROBE = tuple(V[i] * V[j] for i, j in WORDS)
EX = (F(1), F(0))
EY = (F(0), F(1))
ZERO = (F(0), F(0))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def event(gram):
    """Squared projection on the two label qubits, including survival."""
    return dot(PROBE, [dot(row, PROBE) for row in gram]) / 4


def hard_bounds():
    p = P[1]
    assert A[0][1] ** 2 == C ** 2 * p
    assert dot(V, V) == dot(PROBE, PROBE) == 1
    assert dot(A[1], V) == 0 and dot(A[0], V) == V[0] * (1 - C ** 2)
    gram = [[A[i][k] * A[j][l] for k, l in WORDS] for i, j in WORDS]
    ideal = event(gram)
    assert ideal == (V[0] ** 2 * (1 - C ** 2)) ** 2 / 4
    relaxed_floor = (1 - p) * PROBE[0] ** 2 / 4
    assert 1 - p > (1 - C ** 2) ** 2
    assert relaxed_floor - ideal == F(1755131, 181063936)

    # Columns are surviving environment vectors in order 00, 01, 10, 11.
    # In the middle interval, second input 0 preserves orthogonal prefixes.
    branches = ((1 - p, (EX, ZERO, ZERO, ZERO)),
                (p - p * p, (EX, V, EY, ZERO)),
                (p * p, (EX, EX, EX, EX)))
    assert sum(w for w, _ in branches) == 1
    attained = F(0)
    for weight, states in branches:
        block = [[dot(u, v) for v in states] for u in states]
        attained += weight * event(block)
    assert dot(branches[1][1][0], branches[1][1][2]) == 0
    for index, (i, j) in enumerate(WORDS):
        survival = sum(w * dot(s[index], s[index]) for w, s in branches)
        assert survival == P[i] * P[j]

    a = -V[1] / V[0]
    length = F(29, 21)
    assert length ** 2 == 1 + a ** 2
    sharp_floor = ((1 - p) + (p - p * p) * (length - a) ** 2
                   + p * p * (1 - a) ** 4) / (4 * (1 + a ** 2) ** 2)
    assert attained == sharp_floor
    assert attained - ideal == F(17323215, 1448511488)
    print("Ideal quiet and label event", ideal)
    print("Single surviving word lower bound", relaxed_floor)
    print("Gap from the inverse column alone", relaxed_floor - ideal)
    print("Causal minimum, attained", attained)
    print("Sharp gap for this event", attained - ideal)


def marker_check():
    f = F(1, 4)
    q = tuple(1 - (1 - p) / f for p in P)
    c = A[0][1] / (1 - f)
    assert q == (F(1), F(1, 16)) and c == F(35, 36)
    assert 0 <= c <= 1 and all(0 <= z <= 1 for z in q)
    for i, j in WORDS:
        quiet = (1 - f) * (1 if i == j else c) + f * (q[i] if i == j else 0)
        warning = f * (1 - q[i]) if i == j else F(0)
        assert quiet == A[i][j]
        assert warning == ((1 - P[i]) if i == j else 0)

    # Independent two-step expansion with one threshold shared across marks.
    # The three cells have constant decisions. Use inclusive upper endpoints.
    cells = ((q[1] ** 2, q[1] ** 2), (q[1], q[1] - q[1] ** 2), (F(1), 1 - q[1]))
    assert sum(mass for _, mass in cells) == 1
    for x, y in product(WORDS, repeat=2):
        actual = [F(0)] * 3  # Warning on visit 1, warning on visit 2, quiet.
        for marks in WORDS:
            marker_mass = f ** sum(marks) * (1 - f) ** (2 - sum(marks))
            for u, mass in cells:
                value, cutoff = marker_mass * mass, F(1)
                for t, marked in enumerate(marks):
                    if not marked:
                        if x[t] != y[t]:
                            value *= c
                    elif x[t] != y[t]:
                        break  # Orthogonal recorded bits lose this cross term.
                    else:
                        cutoff *= q[x[t]]
                        if u > cutoff:
                            actual[t] += value
                            break
                else:
                    actual[2] += value
        expected = []
        amplitude = F(1)
        for i, j in zip(x, y):
            expected.append(amplitude * (1 - P[i]) if i == j else F(0))
            amplitude *= A[i][j]
        assert actual == expected + [amplitude]
    print("Marker probability", f, "conditional survival", *q, "unmarked overlap", c)
    print("All 4 one-step matrix units and 16 two-word pairs match on every flag.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    hard_bounds()
    marker_check()

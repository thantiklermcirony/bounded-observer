"""R427. Exact four-qubit checks. Python 3.11 standard library only."""
from itertools import combinations

N = 16
STATES = range(N)


def bits(sites):
    return sum(1 << (int(i) - 1) for i in sites)


def pauli(x, z):
    """Real signed representative X^x Z^z. Overall phases do not affect support."""
    return tuple(tuple((-1)**((j & z).bit_count()) if i == (j ^ x) else 0
                       for j in STATES) for i in STATES)


def named(label):
    m = bits(label[1:])
    assert label[0] in "XZ"
    return pauli(m, 0) if label[0] == "X" else pauli(0, m)


def combine(labels, weights):
    assert len(labels) == len(weights)
    terms = [(w, named(a)) for a, w in zip(labels, weights)]
    return tuple(tuple(sum(w * t[i][j] for w, t in terms)
                       for j in STATES) for i in STATES)


def image(j):
    # Swap wires 1 and 2, then controlled flips from 1 and 3 onto 4.
    b = [(j >> i) & 1 for i in range(4)]
    b[0], b[1] = b[1], b[0]
    b[3] ^= b[0]
    b[3] ^= b[2]
    return sum(t << i for i, t in enumerate(b))


PERM = tuple(image(j) for j in STATES)
assert sorted(PERM) == list(STATES)
INV = tuple(PERM.index(i) for i in STATES)


def conjugate(a):
    return tuple(tuple(a[INV[i]][INV[j]] for j in STATES) for i in STATES)


def overlap(a, b):
    return sum(u*v for row, col in zip(a, b) for u, v in zip(row, col))


def check_commutant(h, k):
    # A commuting matrix is diagonal in the simple K basis. Its diagonal
    # entries must coincide across each nonzero off-diagonal entry of H.
    assert all(k[i][j] == 0 for i in STATES for j in STATES if i != j)
    assert sorted(k[i][i] for i in STATES) == list(range(-15, 16, 2))
    seen = {0}
    while True:
        enlarged = seen | {j for i in seen for j in STATES if h[i][j]}
        if enlarged == seen:
            break
        seen = enlarged
    assert len(seen) == N


def determinant(h, endpoint):
    """Bareiss elimination. These particular integer matrices need no pivots."""
    a = [[endpoint * (i == j) - 1000*h[i][j] for j in STATES]
         for i in STATES]
    previous = 1
    for k in range(N-1):
        pivot = a[k][k]
        assert pivot
        for i in range(k+1, N):
            for j in range(k+1, N):
                num = a[i][j]*pivot - a[i][k]*a[k][j]
                a[i][j], rem = divmod(num, previous)
                assert rem == 0
        previous = pivot
    return a[-1][-1]


def check_sums(h):
    # Proposed lower endpoints in thousandths. Each bracket is verified
    # with exact integer determinants, independently of its origin.
    left = [-41617, -29693, -15589, -10610, -7868, -4790, -3212, -1983,
            1411, 2948, 4747, 7832, 11187, 15921, 29489, 41819]
    assert len(left) == N
    assert all(a+1 < b for a, b in zip(left, left[1:]))
    for k in left:
        assert determinant(h, k) * determinant(h, k+1) < 0
    sums = sorted(a+b for a, b in combinations(left, 2))
    assert len(sums) == 120
    gap = min(b-a for a, b in zip(sums, sums[1:]))
    assert gap == 7 and gap > 2
    print("16 disjoint eigenvalue brackets and 120 disjoint pair-sum brackets.")
    print("Pair-sum bracket width 2/1000, least lower-endpoint separation 7/1000.")


def main():
    before = "Z1 Z12 Z23 Z34 Z2 X1 X2 X4 X23 X34".split()
    after = "Z2 Z12 Z13 Z14 Z1 X2 X14 X4 X13 X3".split()
    for a, b in zip(before, after):
        assert conjugate(named(a)) == named(b)
    weights = range(1, 11)
    h = combine(before, weights)
    k = combine(before[:4], [1, 2, 4, 8])
    assert conjugate(h) == combine(after, weights)
    assert conjugate(k) == combine(after[:4], [1, 2, 4, 8])
    print("Exact U conjugation of H, K and their ten common terms passed.")
    print("Path labels:", " ".join(before))
    print("Star images:", " ".join(after))
    check_commutant(h, k)
    check_commutant(conjugate(h), conjugate(k))
    print("K has 16 distinct levels. H connects all 16 basis states.")
    print("Common matrix commutant has dimension 1 in both presentations.")

    # Products of the ten labels, modulo overall Pauli phases.
    words = {(0, 0)}
    for a in before:
        m = bits(a[1:])
        x, z = (m, 0) if a[0] == "X" else (0, m)
        words |= {(u ^ x, v ^ z) for u, v in words}
    assert len(words) == 256
    labels = {pauli(x, z): (x, z) for x, z in words}
    assert len(labels) == 256
    path = {bits(s) for s in ("12", "23", "34")}
    star = {bits(s) for s in ("12", "13", "14")}
    assert {bits(a[1:]) for a in before if len(a) == 3} == path
    assert {bits(a[1:]) for a in after if len(a) == 3} == star

    def menu(edges):
        return {a for a, (x, z) in labels.items()
                if any((x | z) & ~edge == 0 for edge in edges)}

    vp, vs = menu(path), menu(star)
    assert len(vp) == len(vs) == 40
    # Conjugation permutes all signed representatives up to a sign.
    pulled = set()
    for a in labels:
        out = conjugate(a)
        if out not in labels:
            out = tuple(tuple(-v for v in row) for row in out)
        assert out in labels
        if out in vs:
            pulled.add(a)
    assert len(pulled) == 40
    assert {named(a) for a in before} <= vp & pulled
    print("Both complete spans have dimension 40. Shared words span 256 matrices.")
    x3 = named("X3")
    assert x3 in vp and x3 not in pulled
    assert conjugate(x3) == named("X34")
    # X3 = (X3 X4) X4, a two-letter program in either full menu.
    assert all(sum(named("X34")[i][k]*named("X4")[k][j] for k in STATES)
               == x3[i][j] for i in STATES for j in STATES)
    assert overlap(x3, x3) == 16
    assert all(overlap(x3, a) == 0 for a in pulled)
    print("X3 minimum Pauli slot counts 1 and 2. Direct overlaps 1 and 0.")
    check_sums(h)
    print("Exact finite calculations only. No physical measurements.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()

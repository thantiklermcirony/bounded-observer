"""R396 Controls, section 3. Exact integer enumeration with Python 3.10+.
A Pauli operator (x,z,p) denotes i^p X^x Z^z, with binary mask exponents.
No matrix tolerances, fitted ranks, external packages or random choices.
"""
from collections import Counter
from itertools import combinations

ONE = (0, 0, 0)


def dot(a, b):
    return (a & b).bit_count() & 1


def multiply(a, b):
    x, z, p = a
    y, w, q = b
    return x ^ y, z ^ w, (p + q + 2*dot(z, y)) % 4


def sign(x, z):
    return x, z, (x & z).bit_count() % 4


def negate(a):
    return a[0], a[1], a[2] ^ 2


def flips(q, a):
    return dot(q[0], a[1]) ^ dot(q[1], a[0])


def binary_rank(rows):
    pivots = {}
    for x in rows:
        while x:
            col = x.bit_length()-1
            if col not in pivots:
                pivots[col] = x
                break
            x ^= pivots[col]
    return len(pivots)


def symplectic(rows):
    """Split planes from an alternating form, keeping the transformed basis."""
    m = len(rows)
    # images[v] is the adjacency matrix times v over F_2.
    images = [0]
    for row in rows:
        images += [x ^ row for x in images]
    remaining = [1 << j for j in range(m)]
    basis = []
    while True:
        pair = next(((a, b) for a, b in combinations(remaining, 2)
                     if dot(a, images[b])), None)
        if pair is None:
            return basis + remaining, len(basis)//2, images
        a, b = pair
        basis += [a, b]
        remaining = [x ^ (dot(x, images[b])*a) ^ (dot(x, images[a])*b)
                     for x in remaining if x != a and x != b]


def check(rows):
    m = len(rows)
    basis, r, images = symplectic(rows)
    s, d = m-2*r, 1 << (m-r)
    assert binary_rank(rows) == 2*r and binary_rank(basis) == m
    # Realize basis vectors as X,Z on each plane, then diagonal null signs.
    atoms = []
    for j in range(r):
        atoms += [(1 << j, 0), (0, 1 << j)]
    atoms += [(0, 1 << (r+j)) for j in range(s)]
    # Reverse the change of basis by listing all binary sums.
    image = {0: ONE}
    for v, (x, z) in zip(basis, atoms):
        image.update({w ^ v: sign(a ^ x, b ^ z)
                      for w, (a, b, _) in image.items()})
    assert len(image) == 1 << m
    controls = [image[1 << j] for j in range(m)]
    questions = []
    for j in range(m):
        # Flip a transformed letter exactly when it uses original label j.
        x = z = 0
        for v, (a, b) in zip(basis, atoms):
            if v & (1 << j):
                x ^= b
                z ^= a
        questions.append(sign(x, z))
    for x, z, p in controls + questions:
        assert 0 <= x < d and 0 <= z < d and x | z
        assert multiply((x, z, p), (x, z, p)) == ONE
    for j, q in enumerate(questions):
        for k, a in enumerate(controls):
            assert multiply(multiply(q, a), q) == (negate(a) if j == k else a)
    for j, k in combinations(range(m), 2):
        a, b = controls[j], controls[k]
        edge = (rows[j] >> k) & 1
        assert flips(a, b) == edge
        # Exact pulse endpoints: -I for an edge and -AB otherwise.
        end = negate(ONE if edge else multiply(a, b))
        assert flips(questions[j], end) == flips(questions[k], end) == 1-edge

    words = [ONE]
    for a in controls:
        words += [multiply(w, a) for w in words]
    # A Pauli product has trace zero iff its two masks are not both zero.
    # W_u^* W_v has masks equal to the XOR of those for u and v.
    # Thus mask injectivity checks every off-diagonal Gram entry exactly.
    assert len({w[:2] for w in words}) == 1 << m
    assert all(w[:2] == image[u][:2] for u, w in enumerate(words))
    assert all(multiply(w, w) == ONE for w in image.values())
    center = [i for i, w in enumerate(words) if not any(flips(a, w) for a in controls)]
    assert center == [u for u, y in enumerate(images) if y == 0]
    assert len(center) == 1 << s
    # Use the actual ordered central words, rephased to Hermitian signs.
    central = [sign(*words[v][:2]) for v in basis[2*r:]]
    assert all(x == 0 and p == 0 for x, _, p in central)
    sectors = Counter(tuple(dot(z, ket) for _, z, _ in central) for ket in range(d))
    assert len(sectors) == 1 << s and set(sectors.values()) == {1 << r}
    return r, s, d


def main():
    total = labels = dual = pairs = words = gram = blocks = 0
    print("All labeled simple graphs, m = 1 through 5. Exact binary Pauli arithmetic.")
    print("m   rank   graphs   dimension   central sectors   sector rank")
    for m in range(1, 6):
        edges = list(combinations(range(m), 2))
        counts = Counter()
        for bits in range(1 << len(edges)):
            rows = [0]*m
            for t, (a, b) in enumerate(edges):
                if bits & (1 << t):
                    rows[a] |= 1 << b
                    rows[b] |= 1 << a
            r, s, d = check(rows)
            counts[r, s, d] += 1
            total += 1
            labels += m
            dual += m*m
            pairs += len(edges)
            words += 1 << m
            gram += (1 << m)*((1 << m)-1)//2
            blocks += 1 << s
        for (r, s, d), c in sorted(counts.items()):
            print("%d    %d     %4d        %2d             %2d             %d"
                  % (m, 2*r, c, d, 1 << s, 1 << r))
    assert total == 1099
    print(total, "graphs,", labels, "controls,", dual, "dual signs,", pairs, "pair endpoints")
    print(words, "words,", gram, "unordered off-diagonal Gram entries,", blocks, "central sectors")
    print("All rank, sign, orthogonality and multiplicity checks passed.")


if __name__ == "__main__":
    main()

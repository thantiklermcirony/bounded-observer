"""Finite checks for Seam.md. Standard Python, integer arithmetic only."""
from fractions import Fraction
from itertools import product


def layers(n):
    # Every possible matching of the cycle, including the empty one.
    edges = [(i, (i+1) % n) for i in range(n)]
    for mask in range(1 << n):
        layer = [edge for i, edge in enumerate(edges) if mask >> i & 1]
        if len({x for edge in layer for x in edge}) == 2*len(layer):
            yield layer


def advance(mask, layer):
    nxt = mask
    for i, j in layer:
        pair = (1 << i) | (1 << j)
        if mask & pair:
            nxt |= pair
    return nxt


def breadth(n):
    # Dynamic enumeration of reachable sets from one input site.
    matchings = list(layers(n))
    masks = {1}
    sizes = [1]
    while sizes[-1] < n:
        masks = {advance(a, layer) for a in masks for layer in matchings}
        sizes.append(max(bin(a).count("1") for a in masks))
        assert sizes[-1] > sizes[-2]
    assert sizes == [1]+[min(2*d, n) for d in range(1, (n+1)//2+1)]
    return sizes


def fan(n):
    # Copy an orthogonal label outwards from the middle of a path.
    root = (n-1)//2
    lo = hi = root
    steps = []
    if n > 1:
        steps.append([(hi, hi+1)])
        hi += 1
    while lo > 0 or hi < n-1:
        pairs = []
        if lo > 0:
            pairs.append((lo, lo-1))
            lo -= 1
        if hi < n-1:
            pairs.append((hi, hi+1))
            hi += 1
        steps.append(pairs)
    assert len(steps) == ((n+1)//2 if n > 1 else 0)
    for layer in steps:
        assert all(abs(i-j) == 1 for i, j in layer)
        assert len({x for edge in layer for x in edge}) == 2*len(layer)
    return root, steps


def apply(a, steps, q, sign):
    a = list(a)
    for layer in steps:
        for i, j in layer:
            a[j] = (a[j]+sign*a[i]) % q
    return tuple(a)


def check(n, q):
    root, steps = fan(n)
    # Every basis state, not only those in the code.
    for a in product(range(q), repeat=n):
        b = apply(a, steps, q, 1)
        assert apply(b, reversed(steps), q, -1) == a
    code = []
    for x in range(q):
        seed = tuple(x if i == root else 0 for i in range(n))
        row = apply(seed, steps, q, 1)
        assert row == (x,)*n
        code.append(row)
    # Keep phases as exponents mod q. Enumerate signed words.
    alphabet = list(product(range(n), [-1, 1]))
    records = {}
    count = 0
    for length in range(5):
        for word in product(alphabet, repeat=length):
            w = sum(sign for _, sign in word) % q
            phases = tuple(sum(sign*row[i] for i, sign in word) % q for row in code)
            assert records.setdefault(w, phases) == phases
            assert phases == tuple(x*w % q for x in range(q))
            count += 1
    assert len(records) == q
    # For distinct labels, relative exponents run equally over a nontrivial subgroup.
    # Their roots sum to zero exactly. This works for composite q too.
    for w, u in product(range(q), repeat=2):
        diff = [(x-y) % q for x, y in zip(records[w], records[u])]
        residues = set(diff)
        assert (len(residues) == 1) == (w == u)
        assert all((a-b) % q in residues for a in residues for b in residues)
        assert len({diff.count(x) for x in residues}) == 1
    # Removing even one site kills all off-diagonal terms of the code.
    for i in range(n):
        assert len({row[i] for row in code}) == q
    return count


def blocks(n, d):
    # Independent GHZ pairs of orthogonal record states in each contiguous block.
    b = max(1, 2*d)
    assert n % b == 0 and len(fan(b)[1]) == d
    # The inner product is 1 for two updates in one block and 0 otherwise.
    defect = Fraction(sum(i//b != j//b for i, j in product(range(n), repeat=2)), n*n)
    assert defect == 1-Fraction(b, n)
    return defect


if __name__ == "__main__":
    print("Cycle   maximum sites reached at depths 0,1,... until full coverage")
    for n in range(3, 12):
        print(f"{n:5}   {breadth(n)}")
    print("Signed crossing words of length 0 to 4, record and inverse tests")
    for n, q in [(3, 2), (4, 3), (5, 4), (4, 6)]:
        print(f"n={n} q={q}  basis={q**n:4}  words={check(n, q):5}  PASS")
    print("Exact mean defect at unit update strength, n=12, independent blocks")
    for d in [0, 1, 2, 3, 6]:
        print(f"depth={d}  defect={blocks(12, d)}")

"""R573. Integral winding recovery from an unmarked simple graph.

Python standard library. The examples need only unit pivots. For a general
presentation use Smith normal form with the change of basis matrices.
"""
from fractions import Fraction
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def edge(i, j):
    return (i, j) if i < j else (j, i)


def sign(i, j):
    return 1 if i < j else -1


def combine(terms, d):
    out = [0] * d
    for factor, v in terms:
        for i, x in enumerate(v):
            out[i] += factor*x
    return tuple(out)


def recover(n, edges):
    """Only the unordered adjacency, with arbitrary labels 0 to n-1."""
    adj = [set() for _ in range(n)]
    for i, j in edges:
        assert 0 <= i < j < n
        adj[i].add(j)
        adj[j].add(i)
    parent = {0: None}
    order = [0]
    for i in order:
        for j in sorted(adj[i]):
            if j not in parent:
                parent[j] = i
                order.append(j)
    assert len(order) == n
    tree = {edge(parent[j], j) for j in order[1:]}
    chords = set(edges) - tree
    triangles = [(i, j, k) for i, j in sorted(edges) for k in sorted(adj[i] & adj[j]) if j < k]

    # Exact triangular elimination. Each rule expresses its highest edge
    # in smaller ones. A nonunit pivot would require a different algorithm.
    rules = {}
    for i, j, k in triangles:
        row = {e: v for e, v in [((i,j), 1), ((j,k), 1), ((i,k), -1)] if e in chords}
        while row:
            e = max(row)
            c = row.pop(e)
            if e not in rules:
                if abs(c) != 1:
                    raise ArithmeticError("Use integral Smith reduction on this input")
                rules[e] = {f: -c*a for f, a in row.items()}
                break
            for f, a in rules[e].items():
                row[f] = row.get(f, 0) + c*a
                if row[f] == 0:
                    del row[f]
    free = sorted(chords - rules.keys())
    b = len(free)
    W = {e: (0,)*b for e in tree}
    for j, e in enumerate(free):
        W[e] = tuple(int(i == j) for i in range(b))
    for e in sorted(rules):
        W[e] = combine(((a, W[f]) for f, a in rules[e].items()), b)
    for i, j, k in triangles:
        assert combine(((1, W[i,j]), (1, W[j,k])), b) == W[i,k]
    print(f"  V={n} E={len(edges)} triangles={len(triangles)} "
          f"chords={len(chords)} unit pivots={len(rules)} free={b}")
    return W, free, parent


def determinant(rows):
    if not rows:
        return 1
    return sum((-1)**i*a*determinant([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]))


def periodic(sides):
    """Test fixture. Keep the actual shifts hidden until after recovery."""
    d = len(sides)
    print("Periods", sides)
    vertices = list(product(*(range(m) for m in sides)))
    number = {v: (3151*i + 17) % len(vertices) for i, v in enumerate(vertices)}
    assert len(set(number.values())) == len(vertices)
    truth = {}
    for v in vertices:
        for step in product((0, 1), repeat=d):
            if not any(step):
                continue
            q, r = zip(*(divmod(x+s, m) for x, s, m in zip(v, step, sides)))
            i, j = number[v], number[r]
            assert i != j and edge(i, j) not in truth
            truth[edge(i, j)] = tuple(sign(i, j)*a for a in q)
    W, free, parent = recover(len(vertices), set(truth))
    # In the period-three cases the axial triples wind around the torus.
    kept = [i for i, m in enumerate(sides) if m > 3]
    assert len(free) == len(kept)
    # Move the supplied shifts to tree gauge. On the free chords they
    # must be an integral basis of the surviving physical periods.
    offset = {0: (0,)*d}
    for j, i in list(parent.items())[1:]:
        offset[j] = combine(((1, offset[i]), (sign(i, j), truth[edge(i, j)])), d)
    marked = {}
    for (i, j), a in truth.items():
        v = combine(((1, offset[i]), (1, a), (-1, offset[j])), d)
        marked[i,j] = tuple(v[k] for k in kept)
    basis = [marked[e] for e in free]
    assert abs(determinant(basis)) == 1
    for e in truth:
        assert combine(zip(W[e], basis), len(kept)) == marked[e]
    print("  All surviving shifts agree. Basis determinant", determinant(basis))


def two_vertices():
    for parity, scale, shortest in [((1,0,0), Fraction(1), 4), ((1,1,1), Fraction(2,3), 6)]:
        weight = 0
        for s in product((0, 1), repeat=3):
            if sum(a*b for a, b in zip(s, parity)) % 2:
                weight += 2*scale*Fraction(1 if sum(s) == 2 else 3, 8)
        assert weight == 2
        # Four times the squared length in the unscaled bcc lattice.
        lengths = [4*sum(a*a for a in t) - sum(t)**2 for t in product((-1,0,1), repeat=3)
                   if any(t) and sum(a*b for a, b in zip(t, parity)) % 2 == 0]
        assert lengths.count(min(lengths)) == shortest
        print("Parity", parity, "observed weight", weight, "shortest periods", shortest)


if __name__ == "__main__":
    for shape in [(4,4,4), (4,4,4,4), (3,4,4), (3,3,3)]:
        periodic(shape)
    two_vertices()
    print("Three squares meeting at one vertex, outside the geometric class")
    squares = {pair for a in (1,4,7) for pair in ((0,a), (a,a+1), (a+1,a+2), (0,a+2))}
    assert len(recover(10, squares)[1]) == 3

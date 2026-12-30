"""R428. Integer Pauli arithmetic for signed singleton lag derivatives.

Python 3.11 standard library. Zero-based sites. Axes 1,2,3 mean X,Y,Z.
For each edge (i,j) with i<j the row of J labels i and the column labels j.
Tables have output rows and input columns. The scalar part of H is omitted.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb

AXES = (1, 2, 3)


def singleton(n, i, a):
    return (0,)*i + (a,) + (0,)*(n-i-1)


def levi(a, b):
    """Sign in sigma_a sigma_b = i sign sigma_(a xor b), a,b distinct."""
    return 1 if (b-a) % 3 == 1 else -1


@lru_cache(maxsize=None)
def action(term, word):
    """One term acting by i[term, word]. Return signed integer and Pauli word."""
    out = list(word)
    phase = 0
    for i, a in term:
        b = word[i]
        if b and a != b:
            phase += levi(a, b)
        out[i] = a ^ b
    if phase % 2 == 0:
        return 0, ()
    # For two-local terms the only odd phases are +1 and -1.
    assert abs(phase) == 1
    return -2*phase, tuple(out)


def step(terms, vector):
    result = defaultdict(int)
    for word, coeff in vector.items():
        for term, factor in terms:
            sign, new = action(term, word)
            if sign:
                result[new] += sign*factor*coeff
    return {w: v for w, v in result.items() if v}


def terms(fields, links):
    out = [(((i, a),), row[a-1]) for i, row in enumerate(fields) for a in AXES]
    for (i, j), mat in links.items():
        assert i < j
        out.extend((((i,a),(j,b)), mat[a-1][b-1]) for a in AXES for b in AXES)
    return [(term, coeff) for term, coeff in out if coeff]


def dot(u, v):
    # Pauli words are orthonormal in normalized trace.
    if len(v) < len(u):
        u, v = v, u
    return sum(coeff*v.get(word, 0) for word, coeff in u.items())


def moments(fields, links, direct=False):
    """Use skew adjointness to assemble through order six from powers 0..3."""
    H = terms(fields, links)
    labels = [singleton(len(fields), i, a) for i in range(len(fields)) for a in AXES]
    powers = [[{label: 1} for label in labels]]
    for _ in range(6 if direct else 3):
        powers.append([step(H, v) for v in powers[-1]])
    tables = []
    for k in range(7):
        j = k//2
        table = tuple(tuple((-1)**j * dot(row, col) for col in powers[k-j])
                      for row in powers[j])
        if direct:
            assert table == tuple(tuple(v.get(label, 0) for v in powers[k])
                                  for label in labels)
        assert all(table[i][j] == (-1)**k * table[j][i]
                   for i, j in combinations(range(len(labels)), 2))
        tables.append(table)
    return tuple(tables)


def cofactor(mat):
    def entry(i, j):
        x, y = [k for k in range(3) if k != i]
        u, v = [k for k in range(3) if k != j]
        return (-1)**(i+j)*(mat[x][u]*mat[y][v]-mat[x][v]*mat[y][u])
    return tuple(tuple(entry(i, j) for j in range(3)) for i in range(3))


def det(mat):
    c = cofactor(mat)
    return sum(x*y for x, y in zip(mat[0], c[0]))


def scale(mat, factor):
    return tuple(tuple(factor*x for x in row) for row in mat)


ZERO = ((0, 0, 0),)*3
ID = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ZZ = ((0, 0, 0), (0, 0, 0), (0, 0, 1))


def verify_low(tables, fields, links):
    first, second = tables[1:3]
    for i, field in enumerate(fields):
        off = 3*i
        for c in range(3):
            a, b = (c+1) % 3, (c+2) % 3
            assert first[off+b][off+a] == -2*field[c]
    for i, j in combinations(range(len(fields)), 2):
        assert all(first[3*j+b][3*i+a] == 0 for a in range(3) for b in range(3))
        mat = links.get((i,j), ZERO)
        measured = tuple(tuple(second[3*j+b][3*i+a] for b in range(3))
                         for a in range(3))
        assert measured == scale(cofactor(mat), 8)
        if det(mat):
            assert cofactor(cofactor(mat)) == scale(mat, det(mat))
            assert det(cofactor(mat)) == det(mat)**2


def components(edges):
    """Indices of edges in each connected component with at least one edge."""
    todo = set(range(len(edges)))
    groups = []
    while todo:
        reached = {todo.pop()}
        stack = list(reached)
        while stack:
            edge = edges[stack.pop()]
            for j in sorted(todo):
                if set(edge).intersection(edges[j]):
                    todo.remove(j)
                    reached.add(j)
                    stack.append(j)
        groups.append(sorted(reached))
    return groups


def relative(signs, groups):
    return tuple(signs[j]*signs[g[0]] for g in groups for j in g)


# Explicit nonsymmetric, full-rank integer exchange matrices.
MATRICES = (
    ((2, 1, -1), (1, -2, 2), (3, -1, 3)),
    ((1, 3, -2), (2, 1, 1), (-1, 2, 2)),
    ((-2, 1, 3), (3, 2, 1), (2, -1, 2)),
    ((1, 1, 2), (3, -1, 1), (1, 2, -2)),
    ((2, 3, 1), (-2, 1, 2), (1, -1, 3)),
    ((-1, 2, 3), (1, 3, -1), (2, 1, 2)),
)
FIELDS = ((1,-2,3), (2,1,-1), (-1,3,1), (2,-3,-1),
          (3,1,2), (-1,-1,2), (-2,1,1))


def compare_signs(name, n, edges):
    groups = components(edges)
    records = {}
    for sig in product((1, -1), repeat=len(edges)):
        links = {edge: scale(mat, sign)
                 for edge, mat, sign in zip(edges, MATRICES[:len(edges)], sig, strict=True)}
        assert len(links) == len(sig) and all(det(mat) for mat in links.values())
        tables = moments(FIELDS[:n], links)
        verify_low(tables, FIELDS[:n], links)
        records[sig] = tables
    # Every pair of assignments is tested, including independent component flips.
    for sig, alt in combinations(records, 2):
        equiv = relative(sig, groups) == relative(alt, groups)
        assert (records[sig] == records[alt]) == equiv
    counts = [len({t[:k+1] for t in records.values()}) for k in range(2, 7)]
    assert counts[0] == 1 and counts[-1] == 2**(len(edges)-len(groups))
    print("%-17s %4d   %2d    %3d      " % (name, len(records), len(groups),
          2**len(groups)) + " ".join("%3d" % c for c in counts))
    action.cache_clear()
    return len(records)


def isotropic():
    fields = [(0,0,0)]*3
    result = []
    for sig in product((1,-1), repeat=2):
        links = {(0,1): scale(ID, sig[0]), (1,2): scale(ID, sig[1])}
        t = moments(fields, links, direct=True)
        verify_low(t, fields, links)
        result.append(t)
        assert t[6][0][0] == (-5888 if sig[0] == sig[1] else -6912)
    assert len({t[:6] for t in result}) == 1
    assert result[0] == result[3] and result[1] == result[2]
    print("Isotropic path, all four sign assignments agree through order five")
    print("  X1 to X1, orders 0 through 6")
    for tag, tab in zip(("++", "+-"), result):
        print("  " + tag, *(row[0][0] for row in tab))
    action.cache_clear()


def low_rank():
    # Distinct 3-regular graphs on 6 sites. Only the prism contains triangles.
    bipartite = tuple(product(range(3), range(3, 6)))
    prism = ((0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3),(1,4),(2,5))
    fields = [(0,0,0)]*6
    for edges in (bipartite, prism):
        assert all(sum(i in edge for edge in edges) == 3 for i in range(6))
        links = {edge: scale(ZZ, (-1)**j) for j, edge in enumerate(edges)}
        t = moments(fields, links, direct=True)
        verify_low(t, fields, links)
        # XX and YY self returns are cos(2t)^3. Every Z is fixed.
        for k, table in enumerate(t):
            value = 0 if k % 2 else (-1)**(k//2)*sum(
                comb(3,j)*(2*(3-2*j))**k for j in range(4))//8
            expected = tuple(tuple(0 if a != b else
                                   (int(k == 0) if a % 3 == 2 else value)
                                   for a in range(18)) for b in range(18))
            assert table == expected
    print("Rank-one ZZ exchanges, K3,3 and triangular prism agree through order six")
    print("  X and Y self returns match cos(2t)^3, Z is fixed")


if __name__ == "__main__":
    assert all(det(mat) for mat in MATRICES)
    print("Exact integers, output row b and input column a")
    print("M1[ib,ia] = -2 h_ic for cyclic (c,a,b)")
    print("M2[jb,ia] = 8 cof(J_ij)[a,b] for i<j")
    print("Exchange determinants", *(det(mat) for mat in MATRICES))
    print("Full-rank tests, distinct cumulative tables by maximum derivative")
    print("graph             signs comp size   k2  k3  k4  k5  k6")
    cases = [
        ("path3", 3, ((0,1),(1,2))),
        ("triangle", 3, ((0,1),(1,2),(0,2))),
        ("path4", 4, ((0,1),(1,2),(2,3))),
        ("star4", 4, ((0,1),(0,2),(0,3))),
        ("cycle4", 4, ((0,1),(1,2),(2,3),(0,3))),
        ("complete4", 4, tuple(combinations(range(4), 2))),
        ("two paths + site", 7, ((0,1),(1,2),(3,4),(4,5))),
    ]
    count = sum(compare_signs(*case) for case in cases)
    print(count, "assignments, all pair comparisons match component signs at order six")
    isotropic()
    low_rank()

"""R419 Bit.md. Python 3.11 standard library. Synthetic checks only."""
from itertools import combinations, product
from math import sqrt
from random import Random


R = sqrt(2)
EDGES = tuple(combinations(range(3), 2))
POOL = (7+2*R)/12
ONE_BIT = (13+2*R)/18


def close(x, y):
    assert abs(x-y) < 2e-12, (x, y)


def dot(x, y):
    return sum(a.conjugate()*b for a, b in zip(x, y))


def length2(x):
    return sum(abs(a)**2 for a in x)


def basis(i):
    return [int(i == j) for j in range(3)]


def check_channel(ops):
    for i, j in product(range(3), repeat=2):
        close(sum(row[i].conjugate()*row[j] for op in ops for row in op), int(i == j))


def edge(ops, ij):
    i, j = ij

    def ret(x):
        return sum(abs(dot(x, [sum(a*b for a, b in zip(row, x)) for row in op]))**2
                   for op in ops)

    score = (2-ret(basis(i))-ret(basis(j)))/6
    for sign in (1, -1):
        x = [(a+sign*b)/R for a, b in zip(basis(i), basis(j))]
        score += ret(x)/3
    return score


def pool(ops):
    return (edge(ops, (0, 1))+edge(ops, (0, 2)))/2


def deficit(ops):
    # The output may include extra positions outside the qutrit.
    def block(i, j):
        return [op[i][j] for op in ops]

    a = block(0, 0)
    b = [block(j, j) for j in (1, 2)]
    h = block(0, 1)+block(0, 2)
    v = block(1, 0)+block(2, 0)
    A, B = length2(a), sum(length2(z) for z in b)
    missed_leaf = 2-B-length2(h)
    missed_hub = 1-A-length2(v)
    assert min(missed_leaf, missed_hub) >= -2.e-12
    return (sum(length2([x-y for x, y in zip(a, z)]) for z in b)
            +(R-1)*A+B/R+length2([x-R*y for x, y in zip(h, v)])/R
            +(1+1/R)*missed_leaf+(1+R)*missed_hub)


def pooled(hub):
    ops = []
    for leaf in range(3):
        if leaf == hub:
            continue
        op = [[0.]*3 for _ in range(3)]
        op[hub][leaf], op[leaf][hub] = 1., 1/R
        ops.append(op)
    return ops


def singleton(ij):
    swap = [basis(i) for i in range(3)]
    i, j = ij
    swap[i], swap[j] = swap[j], swap[i]
    return [swap]


def partitions():
    for bits in product((0, 1), repeat=3):
        total = 0.
        for b in (0, 1):
            edges = [e for e, label in zip(EDGES, bits) if b == label]
            if not edges:
                continue
            if len(edges) == 1:
                ops = singleton(edges[0])
            elif len(edges) == 2:
                hub, = set(edges[0]).intersection(edges[1])
                ops = pooled(hub)
            else:
                ops = [[basis(i) for i in range(3)]]
            check_channel(ops)
            total += sum(edge(ops, e) for e in edges)/3
        close(total, ONE_BIT if len(set(bits)) == 2 else 2/3)
    print(f"Eight bit assignments. Pooled {POOL:.10f}, one bit {ONE_BIT:.10f}.")
    # A qutrit unitary attaining the separate closed-system bound.
    a, b = .5, .5j*sqrt(3)
    U = [[[a, b, 0.], [b, a, 0.], [0., 0., 1.]]]
    check_channel(U)
    close(pool(U), 17/24)
    close((1+2*pool(U))/3, 29/36)
    print(f"Qutrit unitary. Pooled {17/24:.10f}, one bit {29/36:.10f}.")


def random_channel(rng, dim, Kraus):
    cols = []
    for _ in range(3):
        x = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(dim*Kraus)]
        for v in cols:
            c = dot(v, x)
            x = [a-c*b for a, b in zip(x, v)]
        cols.append([a/sqrt(length2(x)) for a in x])
    return [[list(row) for row in zip(*(c[j*dim:(j+1)*dim] for c in cols))]
            for j in range(Kraus)]


def controls():
    rng = Random(419)
    count = 0
    for dim, terms in product((3, 4), (1, 2, 4)):
        for _ in range(100):
            ops = random_channel(rng, dim, terms)
            check_channel(ops)
            d = deficit(ops)
            close(12*(POOL-pool(ops)), d)
            assert d >= -2.e-12
            if dim == 3 and terms == 1:
                assert pool(ops) <= 17/24+1.e-12
            count += 1
    close(deficit(pooled(0)), 0.)
    print(f"{count} complex channels, including extra output positions. Remainders passed.")


def dilation():
    # Blocks ordered by three environment states. The input blank is first.
    blank = [[int(i == j) for j in range(3)] for i in range(9)]
    encoded = [[0.]*3 for _ in range(3)]+sum(pooled(0), [])
    # Reflection I-(blank-encoded)(blank-encoded)^T exchanges the two frames.
    rows = [[a-b for a, b in zip(x, y)] for x, y in zip(blank, encoded)]
    U = [[int(i == j)-dot(x, y) for j, y in enumerate(rows)] for i, x in enumerate(rows)]
    for i, j in product(range(9), repeat=2):
        close(U[i][j], U[j][i])
        close(dot(U[i], U[j]), int(i == j))
        if j < 3:
            close(U[i][j], encoded[i][j])
    print("Nine-dimensional real symmetric unitary checked entry by entry.")


def assisted():
    # Contract the sender index of the Bell amplitude with each real
    # measurement vector. The second branch needs a clockwise quarter-turn.
    messages = [(1., 0.), (-.5, sqrt(3)/2), (-.5, -sqrt(3)/2)]
    for x, y in messages:
        for outcome, vector in enumerate(((x, y), (-y, x))):
            u, v = [a/R for a in vector]
            close(u*u+v*v, .5)
            if outcome:
                u, v = v, -u
            close(R*u, x)
            close(R*v, y)
    # Both classical blocks have mass 1/2 and the same pairwise distances.
    distances = [sqrt(1-dot(p, q)**2) for p, q in combinations(messages, 2)]
    close(length2(distances), 9/4)
    score = 2/3+sum(distances)/9
    close(score, (4+sqrt(3))/6)
    print(f"Six remote preparation branches, three trine distances. Assisted score {score:.10f}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    partitions()
    controls()
    dilation()
    assisted()
    print("Synthetic calculations only.")

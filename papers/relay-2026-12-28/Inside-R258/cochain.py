"""Exact checks for the finite bosonic transfer in Transfer.md. Standard library only."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


def sign(seq):
    return (-1) ** sum(x > y for x, y in combinations(seq, 2))


def boundary():
    simplex = tuple(range(5))
    return [(simplex[:i] + simplex[i + 1:], (-1) ** i) for i in simplex]


def torus(m=3):
    """Subdivide every periodic cube into the six oriented staircase simplices."""
    points = list(product(range(m), repeat=3))
    index = {p: i for i, p in enumerate(points)}
    cells = []
    for p in points:
        for perm in permutations(range(3)):
            x = list(p)
            verts = [index[p]]
            for j in perm:
                x[j] = (x[j] + 1) % m
                verts.append(index[tuple(x)])
            cells.append((tuple(sorted(verts)), sign(perm) * sign(verts)))
    return cells


def triangulation(cells):
    counts, orientation = Counter(), Counter()
    edges = set()
    for tet, eps in cells:
        edges.update(combinations(tet, 2))
        for i in range(4):
            face = tet[:i] + tet[i + 1:]
            counts[face] += 1
            orientation[face] += eps * (-1) ** i
    assert set(counts.values()) == {2} and not any(orientation.values())
    return cells, tuple(sorted(edges)), 1 + max(max(t) for t, _ in cells)


def shift(x, b, n):
    return tuple((j + b) % n for j in x)


def shear(u, theta, charges, n, direction=1):
    return tuple(tuple((x + direction * v * t) % n for x, t in zip(layer, theta))
                 for layer, (_, v) in zip(u, charges))


def direct_charge(space, s, charges, n):
    """Use only output labels and the residual on the first edge of each tetrahedron."""
    cells, edges, _ = space
    total = 0
    for layer, (a, _) in zip(s, charges):
        residual = {}
        for i, j in edges:
            r = (layer[j] - layer[i]) % n
            residual[i, j] = r - n if 2 * r >= n else r
        for (i, j, k, l), eps in cells:
            curl = residual[j, k] + residual[k, l] - residual[j, l]
            assert curl % n == 0
            total += a * eps * residual[i, j] * curl
    # Each residual is ds - n T. Exact terms vanish on the closed complex.
    assert total % (n * n) == 0
    return total // (n * n)


def gate(space, u, theta, charges, n):
    """Input-label gate. Return all signed local densities, the phase and a control."""
    cells, edges, _ = space

    def nearest(x):
        return (2 * x + n) // (2 * n)

    t0 = {(i, j): nearest(theta[j] - theta[i]) for i, j in edges}
    main, correction = [0] * len(cells), [0] * len(cells)
    for x, (a, v) in zip(u, charges):
        t = {(i, j): nearest(x[j] - x[i] + v * (theta[j] - theta[i]))
             for i, j in edges}
        for pos, ((i, j, k, l), eps) in enumerate(cells):
            main[pos] += eps * a * (t[i, j] - v * t0[i, j]) * (t[k, l] - t[j, l] + t[j, k])
            correction[pos] += eps * a * v * (t0[j, k] - t0[i, k] + t0[i, j]) * t[k, l]
    local = tuple(a + b for a, b in zip(main, correction))

    def phase(density):
        return sum(theta[tet[0]] * x for (tet, _), x in zip(cells, density)) % n

    return local, phase(local), phase(main)


def check(space, u, theta, charges, n, counts):
    assert sum(a * v * v for a, v in charges) % n == 0
    s = shear(u, theta, charges, n)
    assert shear(s, theta, charges, n, -1) == u
    q = direct_charge(space, s, charges, n)
    local, f, bad = gate(space, u, theta, charges, n)
    assert sum(local) == q
    counts["inputs"] += 1
    for b in range(1, n):
        tb = shift(theta, b, n)
        sb = tuple(shift(x, v * b, n) for x, (_, v) in zip(s, charges))
        assert shear(u, tb, charges, n) == sb
        assert direct_charge(space, sb, charges, n) == q
        db, fb, badb = gate(space, u, tb, charges, n)
        assert all((y - x) % n == 0 for x, y in zip(local, db))
        # W (1 x shift) W* on (s,theta) gives exponent fb - f.
        assert (fb - f - b * q) % n == 0
        counts["shifts"] += 1
        counts["nontrivial"] += bool(b * q % n)
        counts["omission"] += bool((badb - bad - b * q) % n)
        counts["wrong_sign"] += bool((fb - f + b * q) % n)


def run():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks")
    sphere = triangulation(boundary())
    periodic = triangulation(torus())
    rng = Random(258)

    def report(label, counts):
        assert counts["nontrivial"] and counts["omission"]
        print(label, *(f"{key}={counts[key]}" for key in
                       ("inputs", "shifts", "nontrivial", "omission", "wrong_sign")))

    counts = Counter()
    for x in product(range(2), repeat=15):
        check(sphere, (x[:5], x[5:10]), x[10:], ((1, 1), (-1, 1)), 2, counts)
    report("S3 exhaustive N=2", counts)
    for label, space, samples in [("S3", sphere, 48), ("T3", periodic, 16)]:
        counts = Counter()
        for n in (3, 4, 5, 7, 8):
            for charges in (((-1, 3),) * 3 + ((3, 3),),
                            ((4, 1), (-1, -2)), ((1, 1), (n - 1, 1))):
                for _ in range(samples):
                    fields = [tuple(rng.randrange(n) for _ in range(space[2]))
                              for _ in range(1 + len(charges))]
                    check(space, tuple(fields[:-1]), fields[-1], charges, n, counts)
        assert counts["wrong_sign"]
        report(label + " sampled N=3,4,5,7,8", counts)
    print("All integer identities passed. Omission and wrong_sign count rejected controls.")


if __name__ == "__main__":
    run()

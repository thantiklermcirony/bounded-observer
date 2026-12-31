"""R483. Finite checks of routing, scheduled parity turns and extra local resources."""
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import reduce
import numpy as np


def check_graphs():
    # All edge multiplicities 0..3 on four labelled vertices. Terminals 0 and 3.
    edges = list(combinations(range(4), 2))
    cuts = []
    for middle in product((0, 1), repeat=2):
        side = (0, *middle, 1)
        cuts.append([j for j, (u, v) in enumerate(edges) if side[u] != side[v]])
    routes = []
    for length in range(3):
        for inner in permutations((1, 2), length):
            path = (0, *inner, 3)
            routes.append([edges.index(tuple(sorted(x))) for x in zip(path, path[1:])])
    # Independently enumerate all multisets of three simple routes.
    loads = []
    for paths in combinations_with_replacement(routes, 3):
        used = [i for path in paths for i in path]
        loads.append([used.count(i) for i in range(len(edges))])
    counts = [0, 0]
    for capacities in product(range(4), repeat=len(edges)):
        connected = min(sum(capacities[i] for i in cut) for cut in cuts) >= 3
        feasible = any(all(a <= b for a, b in zip(load, capacities)) for load in loads)
        assert connected == feasible
        counts[connected] += 1
    print("Four vertices, multiplicities 0..3. Below threshold", counts[0],
          "and three paths", counts[1])


def adj(x):
    return x.conj().T


def swap(d):
    return np.eye(d*d).reshape((d,)*4).transpose(1, 0, 2, 3).reshape(d*d, d*d)


def check_schedules(d, limit, rng):
    # Walk left to right by contracting tensors, even when physical time runs differently.
    # An open port index is the ordered pair (ket, bra). Along a reversed edge the
    # contraction uses the transpose of the Liouville matrix, without conjugation.
    unit = np.eye(d*d)
    ss = swap(d)
    pp = [(unit + s*ss)/2 for s in (1, -1)]
    state = sum(s*p @ (unit/d**2) @ p for s, p in zip((1, -1), pp))
    effect = sum(s*p @ p for s, p in zip((1, -1), pp))
    source = state.reshape((d,)*4).transpose(2, 0, 3, 1).reshape(d*d, d*d)
    sink = effect.reshape((d,)*4).transpose(3, 1, 2, 0).reshape(d*d, d*d)
    assert np.allclose(sink @ source, unit/d**2)
    split = source @ sink
    n = 0
    largest = 0
    for length in range(1, limit+1):
        motions = [np.linalg.qr(rng.normal(size=(d, d)) +
                                1j*rng.normal(size=(d, d)))[0] for _ in range(length)]
        physics = [np.kron(u, u.conj()) for u in motions]
        for directions in product((1, -1), repeat=length):
            signs = (1, *directions, 1)
            expected = np.eye(d)
            for u, s in zip(motions, directions):
                expected = (u if s == 1 else adj(u)) @ expected
            liouville = np.kron(expected, expected.conj())
            runs = sum(a == 1 and b == -1 for a, b in zip(signs, signs[1:]))
            for clock in permutations(range(1, length+1)):
                # Science at time 0, final readout after all deliveries.
                times = (0, *clock, length+1)
                result = unit
                for j, (a, b) in enumerate(zip(signs, signs[1:])):
                    if a != b:
                        tensor = source if a == -1 else sink
                    elif a * (times[j+1]-times[j]) > 0:
                        tensor = unit
                    else:
                        tensor = split
                    result = tensor @ result
                    if j < length:
                        channel = physics[j]
                        result = (channel if b == 1 else channel.T) @ result
                extra = sum(directions[j] == directions[j+1] and
                            directions[j]*(clock[j+1]-clock[j]) < 0
                            for j in range(length-1))
                assert np.max(np.abs(result * d**(2*(runs + extra)) - liouville)) < 1e-11
                largest = max(largest, runs+extra)
                n += 1
    print("D", d, "orientations and schedules through length", limit,
          "checked", n, "largest source count", largest)


def check_parity(d):
    ranks = []
    for m in range(4):
        gs = []
        for g in permutations(range(m)):
            p = np.eye(d**m).reshape((d,)*(2*m))
            p = p.transpose(g + tuple(range(m, 2*m))).reshape(d**m, d**m)
            gs.append(p-p.T)
        ranks.append(np.linalg.matrix_rank(np.array(gs).reshape(len(gs), -1)))
    assert ranks == [0, 0, 0, 1]
    c = np.eye(d**3).reshape((d,)*6).transpose(2, 0, 1, 3, 4, 5).reshape(d**3, d**3)
    h, odd = (c+c.T)/2, (c-c.T)/(2j)
    assert np.trace(odd @ odd) == (d**3-d)/2
    eye = np.eye(d)
    g = np.diag([1]*(d-1) + [1j])
    f = np.diag([1]*(d-2) + [-1, 1j])
    v = reduce(np.kron, [eye, g, f])
    local = np.trace((adj(v) @ h @ v) @ odd)
    assert local == -(d-2)
    w = np.kron(adj(g), eye) @ swap(d) @ np.kron(g, eye)
    open_leg = np.einsum("ikil->kl", (np.kron(w, eye) @ odd).reshape(d*d, d, d*d, d))
    assert np.array_equal(open_leg, np.diag([-1]*(d-1) + [d-1]))
    crossing = np.trace(open_leg @ open_leg)
    assert crossing == d*(d-1)
    print("D", d, "skew ranks 0..3", *ranks, "twisted local overlap", int(local.real),
          "one crossing overlap", int(crossing.real))


if __name__ == "__main__":
    check_graphs()
    rng = np.random.default_rng(48353)
    for dimension in (2, 3):
        check_schedules(dimension, 5, rng)
    for dimension in range(2, 8):
        check_parity(dimension)

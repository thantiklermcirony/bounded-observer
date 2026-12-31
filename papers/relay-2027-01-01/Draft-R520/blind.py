"""R520 blind audit. Python 3.11 and NumPy. Run python -B blind.py.

Uses exact rational moment counts, numerical trace calculations and a seeded
simulation of score counters. No external data, file writes or hardware calls.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import ceil, log, sqrt

import numpy as np


I2 = np.eye(2, dtype=complex)
I4 = np.eye(4, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.]).astype(complex)
PAULI = (I2, X, Y, Z)
SIGNS = (1, -1)
PERMS = list(permutations(range(3)))
BASIS = np.array([np.kron(a, b)/2 for a, b in product(PAULI, repeat=2)])
CONTRAST = np.array([np.kron(a, I2)/2 for a in PAULI[1:]])
RAYS = np.array([[(I4+2*s*x)/4 for s in SIGNS] for x in CONTRAST])


def check(x, y):
    np.testing.assert_allclose(x, y, atol=3e-12, rtol=3e-12)


def tr(a):
    return np.trace(a, axis1=-2, axis2=-1)


def norm2(a):
    return np.vdot(a, a).real


def design():
    flat = np.array([(1,)+z for z in product((1, 1j, -1, -1j), repeat=3)])/2
    v = np.concatenate([I4, flat])
    p = v[:, :, None]*v[:, None, :].conj()
    w = np.array([1/20]*4+[1/80]*64)
    flip = np.eye(16).reshape(4, 4, 4, 4).swapaxes(0, 1).reshape(16, 16)
    check(sum(t*np.kron(x, x) for t, x in zip(w, p)), (np.eye(16)+flip)/20)
    return p, w


PROBES, WEIGHTS = design()
TRIPLES = np.array(list(combinations(range(len(PROBES)), 3)))


def twirl(a, opposite=False):
    p = [np.kron(u, I2) if opposite else np.kron(I2, u) for u in PAULI]
    return sum(u@a@u for u in p)/4


def shrink(gains):
    # Discard the second qubit, act diagonally on the first, restore I/2.
    def link(a):
        y = tr(a)[..., None, None]*I4/4
        for gain, x in zip(gains, CONTRAST):
            y += gain*tr(a@x)[..., None, None]*x
        return y
    return link


def parity(perm):
    return (-1)**sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))


def stats(link, opposite=False):
    def arrive(x):
        return twirl(link(x), opposite)

    paths = [link(twirl(PROBES)), arrive(PROBES)]
    for path in paths:
        check(tr(path), 1)
        assert np.linalg.eigvalsh(path).min() >= -1e-12
    # Integrate the randomized signs directly, independently of the targets.
    u = sum(SIGNS[i]*SIGNS[j]*np.dot(WEIGHTS, tr(a@b)).real/4
            for i, a in enumerate(paths) for j, b in enumerate(paths))
    diff = lambda a: link(twirl(a))-arrive(a)
    loss = (norm2(diff(I4))+norm2(diff(BASIS)))/20
    check(4*u, loss)

    rays = arrive(RAYS)
    check(tr(rays), 1)
    assert np.linalg.eigvalsh(rays).min() >= -1e-12
    overlaps = np.einsum("isab,jtba->ijst", rays, rays).real
    grams = np.einsum("iab,jba->ij", arrive(CONTRAST), arrive(CONTRAST)).real
    vals = np.linalg.eigvalsh(grams)
    assert vals.min() >= -1e-12 and vals.max() <= 1+1e-12
    v = sum(SIGNS[s]*SIGNS[t]*overlaps[i, i, s, t]
            for i, s, t in product(range(3), range(2), range(2)))/12
    z = 0.
    for perm in PERMS:
        for labels in product(range(2), repeat=6):
            term = parity(perm)
            for i in range(3):
                a, b = labels[2*i:2*i+2]
                term *= SIGNS[a]*SIGNS[b]*overlaps[i, perm[i], a, b]
            z += term/(6*64)
    check([12*v, 384*z], [np.trace(grams), np.linalg.det(grams)])
    # Frame-free option. Repeated labels have zero determinant, so enumerate
    # distinct unordered triples and restore the six orders with equal weight.
    shifts = arrive(twirl(PROBES))-arrive(I4/4)
    gram68 = np.einsum("iab,jba->ij", shifts, shifts).real
    check(WEIGHTS@np.diag(gram68), np.trace(grams)/20)
    blocks = gram68[TRIPLES[:, :, None], TRIPLES[:, None, :]]
    det_mean = 6*np.sum(WEIGHTS[TRIPLES].prod(axis=1)*np.linalg.det(blocks))
    check(det_mean, 6*np.linalg.det(grams)/20**3)
    return np.array([loss, 3-np.trace(grams), np.linalg.det(grams)]), np.array([u, v, z])


def exact_moment(squared, powers):
    # Independent signs cancel every monomial with an odd exponent.
    if any(e % 2 for e in powers):
        return F(0)
    total = 0
    for perm in PERMS:
        term = 1
        for j, exponent in enumerate(powers):
            term *= squared[perm[j]]**(exponent//2)
        total += term
    return F(total, 6*16**(sum(powers)//2))


def matched_rivals():
    bad, good = (3, 3, 0), (4, 1, 1)
    for sq in (bad, good):
        for perm in PERMS:
            for signs in product(SIGNS, repeat=3):
                gains = np.array([signs[i]*sqrt(sq[perm[i]])/4 for i in range(3)])
                assert np.linalg.norm(gains, 1) <= 1+1e-14
                check(np.dot(gains, gains), 3/8)
    count = 0
    for powers in product(range(6), repeat=3):
        if sum(powers) <= 5:
            assert exact_moment(bad, powers) == exact_moment(good, powers)
            count += 1
    assert count == 56
    key = (2, 2, 2)
    assert exact_moment(bad, key) == 0 and exact_moment(good, key) == F(1, 1024)
    print(f"two 48-choice signed-permutation ensembles   {count} exact monomials through degree 5 agree")
    print("degree (2,2,2)   singular=0   full=1/1024   full least stretch=1/4")
    m = ceil(8*log(20)*(384*1024)**2)
    print(f"determinant-only Hoeffding midpoint example   n={m:,} trials for 5 percent per side")


def simulation(data):
    # In each block one context remains fixed. The next choice uses past scores.
    # Exact multinomial sampling of arm and signed outcome avoids storing trials.
    rng = np.random.default_rng(520)
    block = 1000
    blocks = 2000
    n = block*blocks
    arm = np.full(3, 1/3)
    counters = np.zeros(3, dtype=np.int64)
    targets = np.zeros(3)
    counts = np.zeros(len(data), int)
    context = 0
    for j in range(blocks):
        target, means = data[context]
        probs = np.column_stack((1+means, 1-means))*arm[:, None]/2
        draws = rng.multinomial(block, probs.ravel()).reshape(3, 2)
        values = draws[:, 0]-draws[:, 1]
        counters += values
        targets += target*block
        counts[context] += block
        # Trigger two kinds of faults from the last block's score signs.
        if j % 50 == 48:
            context = 1 if values[0] > 0 else 2
        elif j % 50 == 49:
            context = 3 if values[2] > 0 else 4
        else:
            context = 0
    truth = targets/n
    c = sqrt(2*log(3/.05)/n)
    upper_j = 4*(counters[0]/n+c)/arm[0]
    upper_d = 3-12*(counters[1]/n-c)/arm[1]
    lower_q = 384*(counters[2]/n-c)/arm[2]
    assert truth[0] <= upper_j and truth[1] <= upper_d and truth[2] >= lower_q
    bad = min(1, upper_j/.15+min(upper_d, 1-max(0., lower_q))/(1-.5**2))
    print(f"seeded simulation only   {n:,} trials with history-dependent blocks of {block}")
    print("context counts   ", *counts)
    print("signed counters  ", *counters)
    print("realized mean J, D, Q   ", *(f"{x:.7f}" for x in truth))
    print(f"95 percent simultaneous bounds   J<={upper_j:.7f} D<={upper_d:.7f} Q>={max(0., lower_q):.7f}")
    print(f"fraction with J>=0.15 or stretch<=0.5   upper bound={bad:.7f}")


if __name__ == "__main__":
    ident = lambda x: x
    rotated = lambda x: np.kron(X, I2)@x@np.kron(X, I2)
    maps = [
        ("aligned", ident, False, [0, 0, 1]),
        ("exchanged", ident, True, [.3, 3, 0]),
        ("erased", shrink([0, 0, 0]), False, [0, 3, 0]),
        ("lost axis", shrink([1, 1, 0]), False, [0, 1, 0]),
        ("rotated", rotated, False, [0, 0, 1]),
        ("singular CP", shrink([sqrt(3)/4, sqrt(3)/4, 0]), False, [0, 21/8, 0]),
        ("full CP", shrink([.5, .25, .25]), False, [0, 21/8, 1/1024]),
    ]
    library = []
    print("conditional targets from exact sign laws (floating-point evaluation)")
    print("context         J          D          Q")
    for name, step, flip, expected in maps:
        target, means = stats(step, flip)
        check(target, expected)
        library.append((target, means))
        print(f"{name:14s}", *(f"{abs(x):.8f}" for x in target))
    print(f"frame-free moments checked with {len(TRIPLES):,} unordered design triples per map")
    matched_rivals()
    simulation(library[:5])

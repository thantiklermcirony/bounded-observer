"""Exact sector checks with nontrivial signs, distant representatives and a local tick."""
from collections import defaultdict
from itertools import product


def parity(v):
    return v.bit_count() % 2


def subsets(mask):
    x = mask
    while True:
        yield x
        if x == 0:
            return
        x = (x-1) & mask


def anti(xz, uv):
    x, z = xz
    u, v = uv
    return parity((x & v) ^ (z & u))


def trial(lengths, r):
    n = sum(lengths)
    R = 2*r+1
    offsets = [sum(lengths[:j]) for j in range(len(lengths))]
    blocks = [((1 << k)-1) << a for a, k in zip(offsets, lengths)]
    # Signed Z_i Z_(i+1) checks within blocks. Logical zero alternates.
    ref = sum(1 << j for j in range(1, n, 2))
    code = [ref ^ sum(b for j, b in enumerate(blocks) if (u >> j) & 1)
            for u in range(1 << len(blocks))]
    allowed = {v: j for j, v in enumerate(code)}

    def distance(x, y):
        return min((x-y) % n, (y-x) % n)

    reps = defaultdict(list)
    for j in range(n):
        sub = list(subsets(sum(1 << ((j+k) % n) for k in range(-r, r+1))))
        for x, z in product(sub, sub):
            if (x ^ ref) not in allowed:
                assert all((x ^ v) not in allowed for v in code)
                continue
            u = allowed[x ^ ref]
            v = sum(parity(z & b) << k for k, b in enumerate(blocks))
            # Hermitian Pauli phase i to the number of X and Z overlaps.
            sign = ((x & z).bit_count()+2*parity(z & ref)-(u & v).bit_count()) % 4
            assert sign in (0, 2)
            for i, a in enumerate(code):
                assert code[i ^ u] == a ^ x
                assert ((x & z).bit_count()+2*parity(z & a)-sign -
                        (u & v).bit_count()-2*parity(v & i)) % 4 == 0
            reps[u, v].append((j, sign))
    assert any(s == 2 for rs in reps.values() for j, s in rs)
    distant = [p for p, occ in reps.items() if p != (0, 0) and any(
        distance(j, k) > 2*R for j, _ in occ for k, _ in occ)]
    assert distant
    # The nearest-neighbour ring of controlled signs is its own inverse.
    def phase(a):
        return sum(((a >> j) & 1)*((a >> ((j+1) % n)) & 1) for j in range(n)) % 2

    def evolve(p):
        u, v = p
        phi = [phase(a) ^ phase(code[i ^ u]) for i, a in enumerate(code)]
        inc = sum((phi[0] ^ phi[1 << i]) << i for i in range(len(lengths)))
        assert all(phi[i] == phi[0] ^ parity(i & inc) for i in range(len(code)))
        return u, v ^ inc

    active = 0
    for p in reps:
        fp = evolve(p)
        for q in reps:
            if anti(fp, q):
                assert q not in distant
                assert all(distance(y, x) <= R for y, _ in reps[p] for x, _ in reps[q])
                active += 1
    assert active
    print('Blocks', lengths, 'radius', r, 'classes', len(reps),
          'distant nonscalar', len(distant), 'ordered commutators', len(reps)**2,
          'nonzero', active)


trial((6, 1, 2, 1, 1), 0)
trial((9, 1, 2, 1, 1, 1), 1)
trial((1, 10, 2, 2, 1), 1)
tested = 0
for R in range(14):
    for L in range(max(4, 4*R)+1, max(4, 4*R)+7):
        assert L > 2*(R+1) and L > 2*max(R, 2)
        for y0, xoff, y in product(range(-R, R+1), repeat=3):
            d = y-(y0+xoff)
            if min(d % L, (-d) % L) <= R:
                assert abs(d) <= R
                tested += 1
assert (3*4) % (4*4) == (-4) % (4*4)
assert 128//4 - 2*2 == 28
print('Compatible unwrapped displacement triples', tested)
print('At L=4R, 3R aliases to -R. At L=128 and r=2, required growth is at least 28.')

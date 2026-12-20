"""Two active copies of one charged gas. No tags, clock or face index in the rule.

An A step streams A and then uses unmodified B as a control. A B step
streams B and uses the advanced A as a control. For either step the control
is fixed throughout. Each collision is a transposition of equal-charge lane
vectors (or identity), so undo collision before undoing stream. Reverse B
before A. This argument works on every state, even when the copies disagree.

On a two-plateau front each forward star at its last old site sees a -> b.
All other forward stars are constant or at the other boundary. The streamed
mixture there must be sent to a (stationary) or b (one-step advance). Select
a compatible endpoint by charge, preferring a on ties. After A advances, B
can read that same ordered pair at the same site from A's forward star when
stationary and backward star when moving. Width >= 2 makes these exclusive.
Any rotation of this profile is a spatial translation. All stencil tests commute
with translations, hence one verified step proves the entire orbit.

The rule also commutes with adding the same lane offset everywhere to both
copies, when labels stay in range. Tuple comparisons are unchanged and every
candidate's charge gains the same vector. Equal charge alone never identifies
two distinct plateaus. For all moving faces here, a charge tie between X, Y
can be repaired with two tests through Z differing from X only in entry 22.
That entry belongs to none of their selected rows, and the 00 component of
physical flux changes by 16 times its increment. This works on any box with
at least two choices for entry 22 whose labels are in range. The finite
twelve-state check below uses intermediates from that set itself instead.

Run python -B twins.py in this directory. Standard library, exact integers.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from random import Random

from fronts import (DIR, FACES, PAIR, SP, TESTS, cell, charge, equations,
                    gate, labels, normal, rank, row)


# The rule. No state dictionary or front geometry is consulted.
@lru_cache(maxsize=8192)
def plan(a, b, mask):
    mix = tuple(b[i] if d and mask[d-1] else a[i] for i, d in enumerate(DIR))
    q = charge(mix)
    if q == charge(a):
        speed, target = 0, a
    elif q == charge(b):
        speed, target = 1, b
    else:
        return None, None
    return speed, (mix, target) if mix != target else None


def star(control, sites, backward=False):
    center = control[sites[0]]
    others = tuple(control[i] for i in sites[1:])
    other = next((v for v in others if v != center), None)
    if other is None or any(v != center and v != other for v in others):
        return None, None
    mask = tuple(v != center for v in others)
    a, b = (other, center) if backward else (center, other)
    return plan(a, b, mask)


def collisions(control, links, advanced):
    for p, (plus, minus) in links.items():
        speed, swap = star(control, plus)
        if not advanced:
            yield p, (swap,)
        else:
            old_speed, old_swap = star(control, minus, backward=True)
            # Use the fixed order even off the prepared orbit. Both swaps
            # can be requested there, so their inverse uses reverse order.
            yield p, (swap if speed == 0 else None,
                      old_swap if old_speed == 1 else None)


def stream(gas, links, inverse):
    return {p: tuple(gas[neighbors[inverse][d]][i] for i, d in enumerate(DIR))
            for p, neighbors in links.items()}


def update(gas, control, links, advanced, inverse):
    if not inverse:
        gas = stream(gas, links, False)
    gas = {p: gate(gas[p], swaps, reverse=inverse)
           for p, swaps in collisions(control, links, advanced)}
    return stream(gas, links, True) if inverse else gas


def tick(state, links, inverse=False):
    a, b = state
    if inverse:
        b = update(b, a, links, True, True)
        a = update(a, b, links, False, True)
    else:
        a = update(a, b, links, False, False)
        b = update(b, a, links, True, False)
    return a, b


# Checks. In three dimensions links are the ordinary periodic cubic lattice.
# On a planar profile the exact quotient has one coordinate and three hops
# n_i. In both cases the same tick sees just its nearest neighbors per layer.
def lattice(shape, hops):
    def shift(p, step, sign):
        return tuple((x+sign*d) % length for x, d, length in zip(p, step, shape))
    return {p: tuple((p,) + tuple(shift(p, h, s) for h in hops)
                     for s in (1, -1))
            for p in product(*(range(k) for k in shape))}


AXES = tuple(tuple(int(i == j) for i in SP) for j in SP)


def translate(gas, delta, shape):
    return {p: gas[tuple((x+d) % length for x, d, length in zip(p, delta, shape))]
            for p in gas}


def add_offset(gas, offset):
    return {p: tuple(x+d for x, d in zip(value, offset)) for p, value in gas.items()}


def total(gas):
    return tuple(map(sum, zip(*(charge(v) for v in gas.values()))))


def check_front(experiment, cells, width, full=False):
    face, i, j = experiment
    tau, *n = normal(face)
    speed = -tau
    length = 2*width
    shape = (length,)*3 if full else (length,)
    links = lattice(shape, AXES if full else tuple((d,) for d in n))
    a, b = cells[i], cells[j]
    assert plan(a, b, tuple(n))[0] == plan(b, a, tuple(n))[0] == speed
    def profile(t):
        return {p: (a, b)[((sum(x*d for x, d in zip(p, n)) if full else p[0])
                            + speed*t + 1) % length >= width] for p in links}
    gas = profile(0)
    result = tick((gas, gas), links)
    expected = profile(1)
    assert result == (expected, expected), experiment
    assert tick(result, links, inverse=True) == (gas, gas)
    if full:
        delta = (2, -1, 3)
        offset = labels(cell(2, 2), base=0)
        shifted = add_offset(translate(gas, delta, shape), offset)
        assert all(0 <= x < 1024 for v in shifted.values() for x in v)
        translated = tuple(add_offset(translate(z, delta, shape), offset) for z in result)
        assert tick((shifted, shifted), links) == translated
        assert tick(translated, links, inverse=True) == (shifted, shifted)


def check_unprepared(cells, direct):
    rng = Random(0xB01)
    shape = (5, 4, 3)
    links = lattice(shape, AXES)
    delta = (2, -1, 1)
    # Force two overlapping swaps at a single site. Reusing the forward
    # order in the inverse must fail on this unprepared control.
    origin = (0, 0, 0)
    plus, minus = links[origin]
    control = dict.fromkeys(links, cells[2])
    for d in (1, 2):
        control[plus[d]] = cells[3]
        control[minus[d]] = cells[11]
    swaps = dict(collisions(control, links, True))[origin]
    (u, c), (v, c2) = swaps
    assert c == c2 == cells[2] and len({u, v, c}) == 3
    assert gate(u, swaps) == v and gate(v, swaps) != u
    gas = dict.fromkeys(links, u)
    out = update(gas, control, links, True, False)
    assert out[origin] == v and update(out, control, links, True, True) == gas
    assert total(gas) == total(out)
    print('Unprepared overlapping swaps at one site: reverse order required and passed')
    active = 0
    # Independent copies, unrestricted lane values, then perturbed fronts
    # so even these off-orbit checks exercise nontrivial collisions.
    for trial in range(24):
        def random_cell():
            return tuple(rng.randrange(1024) for _ in DIR)
        if trial < 8:
            state = tuple({p: random_cell() for p in links} for _ in range(2))
        else:
            face, i, j = rng.choice(direct)
            n = normal(face)[1:]
            gas = {p: cells[i if sum(x*d for x, d in zip(p, n)) % 4 < 2 else j]
                   for p in links}
            state = (gas.copy(), gas.copy())
            for z in state:
                for p in rng.sample(list(z), 4):
                    z[p] = random_cell()
        out = tick(state, links)
        active += any(out[k] != stream(state[k], links, False) for k in range(2))
        assert tick(out, links, inverse=True) == state
        assert tick(tick(state, links, inverse=True), links) == state
        assert tuple(map(total, state)) == tuple(map(total, out))
        shifted = tuple(translate(z, delta, shape) for z in state)
        assert tick(shifted, links) == tuple(translate(z, delta, shape) for z in out)
    assert active > 0
    print('Unprepared 5x4x3 grids, two-sided inverse, charges and translations:',
          trial+1, 'passed,', active, 'with nontrivial collisions')


def run():
    cells = tuple(map(labels, TESTS))
    exps = [(f, a, b) for f in FACES for a, b in combinations(range(len(cells)), 2)
            if row(TESTS[a], f) == row(TESTS[b], f)]
    groups = defaultdict(list)
    for f, a, b in exps:
        groups[normal(f)[1:], a, b].append((f, a, b))
    core = [g[0] for g in groups.values() if len(g) == 1]
    omitted = sorted(set(exps)-set(core))
    assert (len(exps), len(core), len(omitted)) == (124, 108, 16)
    assert all(len(g) == 1 or {normal(f)[0] for f, _, _ in g} == {0, -1}
               for g in groups.values())
    direct = [max(g, key=lambda e: normal(e[0])[0]) for g in groups.values()]
    assert len(direct) == 116 and set(core) <= set(direct)
    assert rank(equations(core)) == rank(equations(direct)) == rank(equations(exps)) == 109
    print('Compatible comparisons 124, unambiguous 108, direct with stationary ties 116')
    print('All three ranks 109 of 120. Unambiguous by face:', dict(Counter(
          f for f, _, _ in core)))
    print('Omitted from 108. Face, endpoints, possible intermediate states in same face:')
    for f, a, b in omitted:
        mids = [k for k in range(len(cells))
                if (f, min(a, k), max(a, k)) in core and (f, min(b, k), max(b, k)) in core]
        assert mids
        print(f, (a, b), mids)
    for e in direct:
        for width in (2, 3, 13):
            check_front(e, cells, width)
        check_front(e, cells, 3, full=True)
    print('All 116 direct fronts, quotient widths 2, 3, 13 and 6x6x6 grids')
    print('with and without a simultaneous spatial translation and label offset:')
    print('one exact forward and reverse step per profile. Translation gives all ticks.')
    check_unprepared(cells, direct)
    coeff = [labels(cell(*pair), base=0) for pair in PAIR]
    bound = max(sum(abs(c[i]) for c in coeff) for i in range(len(DIR)))
    assert bound == 72 and 0 < 512-7*bound <= 512+7*bound < 1024
    print('Max absolute coefficient sum', bound, 'so the full integer box [-7,7]')
    print('has lane labels between', 512-7*bound, 'and', 512+7*bound, 'inclusive.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    run()

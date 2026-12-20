"""Check the mean-response counterexample with the released twin gates."""
from itertools import product

from fronts import VEL, DIR, ZERO, labels, flux
from twins import AXES, lattice, tick

OFFSETS = tuple(d for d in product((-1, 0, 1), repeat=3) if any(d))


def check(length, cap):
    grid = lattice((length,) * 3, AXES)
    ref = labels(ZERO)
    assert all(w == 512 for w in ref)
    axis = tuple(u.index(0) for u in VEL for _ in range(4))
    assert set(axis) == {0, 1, 2}
    assert all(d == 0 or d != a + 1 for d, a in zip(DIR, axis))
    gas = {p: tuple(1024 - cap if p[a] % 2 else cap for a in axis) for p in grid}
    assert all(0 < w <= cap for site in gas.values() for w in site)
    assert all(sum(lane) == len(grid) * 512 for lane in zip(*gas.values()))
    for g in (gas, dict.fromkeys(grid, ref)):
        assert tick((g, g), grid) == (g, g)
        assert tick((g, g), grid, inverse=True) == (g, g)
        current = {p: flux(v) for p, v in g.items()}
        for i, j in product(range(4), repeat=2):
            assert all(m[i][j] == m[j][i] for m in current.values())
            assert sum(m[i][j] for m in current.values()) == len(grid) * flux(ref)[i][j]
        full = {p for p, m in current.items() if m[0][0] == 4 * len(DIR) * cap}
        isolated = {p for p in full if not any(
            tuple((x + dx) % length for x, dx in zip(p, d)) in full for d in OFFSETS)}
        assert len(isolated) * 8 == (len(grid) if g is gas else 0)
    print('period', length, 'cap', cap, 'fixed both ways, equal mean lanes and tables, H00 means 1/8 and 0')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable assertions.')
    for k in product((0, 1), repeat=3):
        assert any(sum(x * y for x, y in zip(k, d)) == 0 for d in OFFSETS)
    print('All binary spatial masks have a phase-preserving neighbour.')
    for L in (2, 4, 6):
        for C in (1023, 1016):
            check(L, C)

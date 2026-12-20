"""Open-box geometry for reversible fronts. Run python -B joint.py.

The flux S is fronts.flux minus the reference flux, in the original integer
units. G_now(x) = S(x) and G_lag(x) = S(x-e0) are *prescribed* responses.
A fixed time shift commutes with every forward difference, so both conserve.
This checks existence of steps for each response, not a dynamical coupling.
"""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path


def sibling(name):
    here = Path(__file__).resolve().parent
    path = here / (name + ".py")
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


box, f = sibling("box"), sibling("fronts")
I, SP = box.I, box.S
sites = tuple(product(range(2), repeat=4))
halo = set(sites)
for _ in range(2):
    halo |= {box.add(x, i) for x in halo for i in I}
states = tuple(map(f.labels, f.TESTS))
baseline = f.flux(states[0])
stress = tuple(f.plus(f.flux(s), f.times(-1, baseline)) for s in states)


def reconstruct(field):
    """Only the open box and its forward halo have nonzero step controls."""
    def T(x, i, j):
        return field(x)[i][j]
    A = box.reconstruct(T)
    h = {(x, i, j): A(x, i, j) for x in halo for i in SP for j in SP}
    G = box.released(lambda x, i, j: h.get((x, i, j), 0))
    output = []
    for x in sites:
        for j in I:
            assert sum(box.sig[i] * box.d(T, x, i, i, j) for i in I) == 0
        # The released evaluator computes gap, turn, face and contractions
        # directly, independently of the spatial recurrence.
        observed = f.tab(lambda i, j: G(x, i, j))
        assert observed == field(x), (x, observed, field(x))
        output.append(observed)
    return output


def compare(n, a, b):
    # At phase r = 0 the profile is still in phase a. At r = 1 it is b.
    # A ring of width 13 per side, unwrapped at the tested interface,
    # has these same values at all positions read by the construction.
    def phase(x):
        return sum(box.sig[i] * n[i] * x[i] for i in I)

    def current(x):
        r = phase(x)
        assert -12 <= r <= 13
        return stress[a if r <= 0 else b]

    def lag(x):
        return current(box.add(x, 0, -1))

    now = reconstruct(current)
    later = reconstruct(lag)
    expected = {stress[a], stress[b]}
    assert set(now) == set(later) == expected
    assert all((u != v) == (n[0] == -1 and phase(x) == 1)
               for x, u, v in zip(sites, now, later))
    changed = sum(u != v for u, v in zip(now, later))
    entries = sum(u[i][j] != v[i][j] for u, v in zip(now, later)
                  for i, j in product(I, I))
    example = next(((x, i, j, int(u[i][j]), int(v[i][j]))
                    for x, u, v in zip(sites, now, later) if x[0] == 1
                    for i, j in product(I, I) if u[i][j] != v[i][j]), None)
    return changed, entries, example


def run():
    assert len(set(stress)) == len(states) == 12 and stress[0] == f.ZERO
    for target, s in zip(f.TESTS, stress):
        assert s == f.tab(lambda i, j: s[j][i])
        assert f.congruence(f.N, s) == f.times(16, target)
    for a in range(len(states)):
        assert compare((0, 0, 0, 0), a, a) == (0, 0, None)

    print("G_now = S(x), G_lag = S(x-e0), S = flux - flux(reference).")
    print("Integer scale N S N^T = 16 X. All 12 uniform profiles agree.")
    print("Open box [0,1]^4:", len(sites), "sites,", len(halo), "including forward halo.")
    print("Orientation   signed normal    pairs  differing pairs  sites  entries")
    total = moved = diff_sites = diff_entries = 0
    witness = None
    for J in f.FACES:
        n = f.normal(J)
        pairs = changed_pairs = changed_sites = changed_entries = 0
        for a, b in combinations(range(len(states)), 2):
            compatible = f.row(f.TESTS[a], J) == f.row(f.TESTS[b], J)
            assert compatible == all(sum(n[i]*(stress[a][i][j]-stress[b][i][j])
                                         for i in I) == 0 for j in I)
            if not compatible:
                continue
            f.run_ring(J, states[a], states[b], 13)
            count, entries, sample = compare(n, a, b)
            assert bool(count) == bool(-n[0])
            if sample and J == (0,) and a == 0 and f.TESTS[b] == f.cell(2,2):
                witness = (J, a, b, *sample)
            pairs += 1
            changed_pairs += int(count > 0)
            changed_sites += count
            changed_entries += entries
        print(f"{str(J):<13} {str(n):<17} {pairs:>4} {changed_pairs:>16}"
              f" {changed_sites:>6} {changed_entries:>8}")
        total += pairs
        moved += changed_pairs
        diff_sites += changed_sites
        diff_entries += changed_entries
    assert (total,moved,diff_sites,diff_entries)==(124,40,284,1368)
    assert witness == ((0,),0,8,(1,0,0,0),0,0,16,0)
    assert f.charge(states[0]) != f.charge(states[8])
    print("Front tests:", total, "per response. Exact ordered entries matched per response:",
          total * len(sites) * 16)
    print("Uniform tests:", len(states), "per response. Exact ordered entries matched per response:",
          len(states) * len(sites) * 16)
    print("Lag differs on", moved, "moving fronts,", diff_sites,
          "front-site pairs,", diff_entries, "ordered entries.")
    print("The responses differ exactly where n0 = -1 and -n0*t + n_spatial dot x = 1.")
    print("Witness (J,a,b,x,i,j,now,lag):", witness)
    print("These are two realizable prescribed responses on open boxes.")
    print("Uniform data and conservation alone do not choose between them.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()

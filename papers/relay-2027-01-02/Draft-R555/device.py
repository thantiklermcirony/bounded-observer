"""Exact Born weights for a delayed tag and two protected marker bits."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


# Marker amplitudes, with the common denominator 4 suppressed.
# A row stores (Alice, Bob), route coefficients and a squared radical.
MARKERS = [((1, 0), (3, 1), 1), ((0, 1), (1, 3), 1),
           ((1, 1), (0, 0), 1), ((0, 0), (1, 1), 6)]
H = ((1, 1), (1, -1))
BASES = {"Z": ((1, 0), (0, 1)), "X": H}
PORTS = {"accept": H[0], "reject": H[1]}


def norm(v):
    return sum(x*x for x in v)


def branch(state, bra):
    return tuple(sum(a*v[r] for a, v in zip(bra, state)) for r in (0, 1))


def measured(state, basis):
    """Contract the entire tag, route, marker and port circuit."""
    d = sum(map(norm, state))
    out = {}
    for j, bra in enumerate(BASES[basis]):
        for bits, m, rad in MARKERS:
            for port, h in PORTS.items():
                amp = sum(state[t][r] * bra[t] * m[r] * h[r]
                          for t, r in product(range(2), repeat=2))
                out[bits + (port, j)] = F(rad * amp**2, 32*d*norm(bra))
    assert sum(out.values()) == 1
    return out


def direct(v):
    """Fresh route preparation, no tag. Per-launch probabilities."""
    x, y = v
    result = {}
    for bits, (p, q), rad in MARKERS:
        for port, sign in (("accept", 1), ("reject", -1)):
            result[bits + (port,)] = F(rad * (p*x + sign*q*y)**2, 32*norm(v))
    assert sum(result.values()) == 1
    return result


def bypass(state, basis, j, target):
    """Use an independent route analyzer in place of the marker apparatus."""
    bra = BASES[basis][j]
    v = branch(state, bra)
    d = sum(map(norm, state))
    weight = F(norm(target), d * norm(bra))
    for analyzer in BASES.values():
        for h in analyzer:
            dot = sum(v[r]*h[r] for r in range(2))
            observed = F(dot**2, d * norm(bra) * norm(h))
            test = F(sum(target[r]*h[r] for r in range(2))**2,
                     norm(target) * norm(h))
            assert observed == weight * test
    return weight


def marginal(table, positions):
    result = Counter()
    for row, p in table.items():
        result[tuple(row[i] for i in positions)] += p
    return result


def with_losses(table, basis):
    """Keep all 16 erasure patterns. Tag efficiency differs by basis."""
    survival = (F(99, 100), F(49, 50), F(97, 100),
                F(24, 25) if basis == "Z" else F(19, 20))
    obs = Counter()
    for present in product((False, True), repeat=4):
        chance = F(1)
        for ok, rate in zip(present, survival):
            chance *= rate if ok else 1-rate
        for row, p in table.items():
            reported = tuple(value if ok else "?" for value, ok in zip(row, present))
            obs[reported] += p * chance
    missing = sum(p for row, p in obs.items() if "?" in row)
    assert sum(obs.values()) == 1
    for row, p in table.items():
        assert obs[row] <= p <= obs[row] + missing
    return obs, missing


def rejected(v, bits):
    return 2*norm(v) * direct(v)[bits + ("reject",)]


def run():
    routes = ((1, 0), (0, 1))
    p, q = [[rejected(v, bits) for bits, _, _ in MARKERS] for v in routes]
    assert p == [F(k, 16) for k in (9, 1, 0, 6)]
    assert q == [F(k, 16) for k in (1, 9, 0, 6)]
    print("Axis laws a,b,c,d in sixteenths", [int(16*k) for k in p],
          [int(16*k) for k in q])
    for v in ((1, 1), (1, 3), (3, 1)):
        rate = sum(rejected(v, bits) for bits, _, _ in MARKERS) / (2*norm(v))
        print("Direct route", v, "rejection", rate)
        assert rate == (F(1, 8) if v == (1, 1) else F(11, 40))

    for reverse, side in ((False, (1, 0)), (True, (0, 1))):
        def w(k):
            return (k, 1) if reverse else (1, k)

        e = (1, 0) if reverse else (0, 1)
        for k in (1, 2):
            state = (w(k), e)
            d = norm(w(k)) + 1
            z, x = (measured(state, basis) for basis in ("Z", "X"))
            assert marginal(z, (0, 1, 2)) == marginal(x, (0, 1, 2))
            for basis, full, targets in (("Z", z, state),
                                        ("X", x, (w(k+1), w(k-1)))):
                branch_weights, raw = [], []
                for j, target in enumerate(targets):
                    weight = bypass(state, basis, j, target)
                    branch_weights.append(str(weight))
                    for early, value in direct(target).items():
                        assert full[early + (j,)] == value * weight
                    raw.append(full[side + ("reject", j)])
                scale = 2*d if basis == "Z" else 4*d
                assert [scale * r for r in raw] == [rejected(t, side) for t in targets]
                print("bin", "b" if reverse else "a", "k", k, basis,
                      "weights", *branch_weights, "raw reject", *map(str, raw),
                      "scale", scale)
            for bits, _, _ in MARKERS:
                assert rejected(w(k+1), bits) + rejected(w(k-1), bits) == \
                    2 * (rejected(w(k), bits) + rejected(e, bits))
            obs_z, missing_z = with_losses(z, "Z")
            obs_x, missing_x = with_losses(x, "X")
            assert marginal(obs_z, (0, 1, 2)) == marginal(obs_x, (0, 1, 2))
            assert sum(v for row, v in obs_z.items() if "?" not in row) != \
                sum(v for row, v in obs_x.items() if "?" not in row)
        assert 3*rejected(w(1), side) - rejected(w(3), side) == \
            2*rejected(w(0), side) - 6*rejected(e, side) == F(3, 4)
    print("Both exclusive contrasts 3/4. All 16 loss patterns retained.")
    print("At least one missing field Z, X", missing_z, missing_x)

    # Change the first X table while preserving *all* untagged early events.
    state = ((1, 1), (0, 1))
    genuine = measured(state, "X")
    other = genuine.copy()
    keys = [(1, 0, port, j) for port in ("reject", "accept") for j in (0, 1)]
    for key, change in zip(keys, (4, -4, -4, 4)):
        other[key] += F(change, 192)
    assert min(other.values()) >= 0 and sum(other.values()) == 1
    for sub in ((0, 1, 2), (0, 1, 3), (3,)):
        assert marginal(genuine, sub) == marginal(other, sub)
    assert other[keys[0]] != F(5, 6)*direct((1, 2))[keys[0][:-1]]
    print("Matched marginals, changed X cells in 1/192 units",
          [int(192*genuine[k]) for k in keys], [int(192*other[k]) for k in keys])
    print("All checks passed. Exact synthetic probabilities only.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()

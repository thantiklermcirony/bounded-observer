"""Binary reminder pair with unknown common errors. Exact counts, order 11 10 01 00."""
from itertools import product

RULES = tuple(product((0, 1), repeat=4))
SLOPES = (1, -1, -1, 1)


def rows(n, r, u, v):
    """n is the four pair totals. r, u, v count true ones, also first one, also second one."""
    if len(n) != 4 or any(type(k) is not int or k < 0 for k in (*n, r, u, v)) or sum(n) == 0:
        raise ValueError("Expected nonnegative integer counts with positive total")
    lo = max(0, u - n[1], v - n[2], u + v - r)
    hi = min(n[0], u, v, n[3] - r + u + v)
    if lo > hi:
        raise ValueError("Inconsistent marginals")
    return lo, hi, (0, u, v, r - u - v)


def solve(n, r, u, v):
    """Guaranteed correct count, all optimal deterministic rules, sharp family interval."""
    lo, hi, intercept = rows(n, r, u, v)
    bounds = []
    for k in (lo, hi):
        ones = [i + k * s for i, s in zip(intercept, SLOPES)]
        bounds.append([sum(a if d else m-a for m, a, d in zip(n, ones, policy))
                       for policy in RULES])
    worst = list(map(min, *bounds))
    robust = max(worst)
    return robust, [rule for rule, x in zip(RULES, worst) if x == robust], (lo, hi)


def check_saddle(n, r, u, v):
    """Allow a real-valued hidden table. Find an adversary against *all* rules."""
    lo, hi, intercept = rows(n, r, u, v)
    # Doubled scale keeps every crossing of the two label masses integral.
    candidates = [2 * lo, 2 * hi]
    for m, i, s in zip(n, intercept, SLOPES):
        cross = (m-2*i)*s
        if 2*lo <= cross <= 2*hi:
            candidates.append(cross)
    def best(k):
        ones = [2*i+k*s for i, s in zip(intercept, SLOPES)]
        assert sum(ones) == 2*r and ones[0]+ones[1] == 2*u and ones[0]+ones[2] == 2*v
        assert all(0 <= a <= 2*m for m, a in zip(n, ones))
        return sum(max(a, 2*m-a) for m, a in zip(n, ones))
    robust, rules, interval = solve(n, r, u, v)
    assert 2*robust == min(map(best, candidates))
    return robust, rules, interval


def compositions(total, size):
    if size == 1:
        yield (total,)
    else:
        for x in range(total + 1):
            for suffix in compositions(total - x, size - 1):
                yield (x, *suffix)


def profiles(total):
    grouped = {}
    for table in compositions(total, 8):
        one, zero = table[:4], table[4:]
        n = tuple(a+b for a, b in zip(one, zero))
        key = n, sum(one), one[0] + one[1], one[0] + one[2]
        grouped.setdefault(key, []).append(one[0])
    for args, samples in grouped.items():
        _, _, (lo, hi) = check_saddle(*args)
        assert sorted(samples) == list(range(lo, hi + 1))
    print(f"Tables of mass {total}: {sum(map(len, grouped.values()))} tables, "
          f"{len(grouped)} observable profiles, all intervals and game values matched.")


def symmetric(d):
    checked = costs = 0
    for p in range(d//2, d+1):
        r = d-p
        for q in range(d//2+1):
            a, b = r*(d-2*q), (2*p-d)*q
            for z in range(q*d+1):
                n = (a + z, q*d-z, q*d-z, p*(d-2*q) + z)
                k = r*(d-q)
                answer = check_saddle(n, r*d, k, k)[0]
                base = max(p*d, (d-q)*d)
                assert answer == max(base, p*d + a-z)
                checked += 1
                for c in range(d*d+1):
                    assert (answer > base+c) == (z+c < min(a, b))
                    costs += 1
    print(f"Equal conditional errors: {checked} cases, {costs} cost comparisons matched.")


def example():
    n = (248, 60, 60, 632)
    r, u, v = 180, 144, 144
    robust, rules, interval = check_saddle(n, r, u, v)
    assert robust == 820 and rules == [(0, 0, 0, 0)] and interval == (108, 144)
    for t, want in ((144, 860), (118, 820), (108, 844)):
        ones = (t, u-t, v-t, r-u-v+t)
        zero = tuple(m-a for a, m in zip(ones, n))
        best_rule = tuple(int(a > b) for a, b in zip(ones, zero))
        hits = sum(map(max, ones, zero))
        assert hits == want
        print(f"Pair totals {n}, true ones {ones}, best informed rule {best_rule}, {hits}/1000.")
    print(f"Unlabelled pair, robust rule {rules[0]}, {robust}/1000.")
    for z, want in ((40, 888), (200, 820)):
        totals = (108+z, 200-z, 200-z, 492+z)
        game = check_saddle(totals, r, u, v)
        assert game[0] == want
        print(f"Double-error mass {z}/1000, guaranteed {want}/1000, rule {game[1][0]}.")
    # z=40 per thousand with independent errors in each class. In 100000 units use 3280 and 720.
    assert 82000 + 10800 - 3280 + 720 == 90240
    try:
        solve(n, 180, 20, 144)
    except ValueError:
        pass
    else:
        raise AssertionError("Inconsistent joint table accepted")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    example()
    profiles(10)
    symmetric(12)
    print("PASS")

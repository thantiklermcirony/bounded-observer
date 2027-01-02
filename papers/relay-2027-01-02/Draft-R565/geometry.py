"""Checks for the five-door operational distance. Python standard library."""
from itertools import combinations, product
from math import cos, fsum, pi, sin, sqrt


def edges(z):
    return {a: abs2(z[a[0]] - z[a[1]]) for a in combinations(range(5), 2)}


def abs2(z):
    return int(z.real) ** 2 + int(z.imag) ** 2


def invariants(z):
    chords = edges(z)
    K = sum(chords.values())
    twice_H = sum(chords[e] * chords[f] for e, f in combinations(chords, 2)
                  if set(e).isdisjoint(f))
    X = abs2(sum(z)) - 5
    Y = abs2(sum(z[i] * z[j] for i, j in chords)) - 10 - 3 * X
    assert K == 20 - X
    assert twice_H == 2 * (30 - 3 * X + Y)
    assert 0 <= 2 * twice_H <= min(K * K, 12 * K)
    return K, twice_H // 2


def return_numerators(limit):
    # Number of pairs of words with identical letter counts, 1 to 5 doors.
    counts = [1] * (limit + 1)
    for _ in range(4):
        nxt = []
        for t in range(limit + 1):
            choose = 1
            total = 0
            for k in range(t + 1):
                total += choose * choose * counts[t - k]
                choose = choose * (t - k) // (k + 1)
            nxt.append(total)
        counts = nxt
    return counts


def direct_word_count(t):
    hist = {}
    for w in product(range(5), repeat=t):
        key = tuple(w.count(i) for i in range(4))
        hist[key] = hist.get(key, 0) + 1
    return sum(v * v for v in hist.values())


def check_lattice(l):
    for n in product(range(1-l, l), repeat=4):
        if any(n):
            value = sum(k * l**j for j, k in enumerate(n))
            assert 0 < abs(value) < l**4


def grid_spectrum(l, double_first):
    sizes = [2 * l if double_first else l, l, l, l]
    trig = [[complex(cos(2*pi*j/n), sin(2*pi*j/n)) for j in range(n)] for n in sizes]
    # Differences on these finite subgroups are uniform again.
    return [min(1, abs(1 + sum(z))**2 / 25) for z in product(*trig)]


def main():
    for z in product((1, 1j, -1, -1j), repeat=4):
        invariants(z + (1,))
    assert invariants((-1, 1, 1, 1, 1)) == (16, 0)
    assert invariants((1j, -1j, 1, 1, 1)) == (16, 12)
    print("256 fourth-root lists: exact K,H identities and bounds passed")
    print("Matching clocks: (K,H) = (16,0) and (16,12)")
    for l in range(2, 9):
        check_lattice(l)
    print("Low-frequency exclusion by integer dot products for l=2 through 8 passed")
    for m in range(1, 41):
        a = [sqrt(2 / (m + 1)) * sin(pi * (k+1) / (m+1)) for k in range(m)]
        assert abs(sum(t*t for t in a) - 1) < 1e-13
        assert abs(sum(x*y for x, y in zip(a, a[1:])) - cos(pi/(m+1))) < 1e-13
    print("Sine window: 40 normalization and adjacent-coefficient checks passed")
    counts = return_numerators(256)
    for t in range(7):
        assert counts[t] == direct_word_count(t)
    limit = 5**2.5 / (16 * pi**2)
    print(f"Haar t^2 p_t(0), predicted limit {limit:.9f}")
    for t in (4, 16, 64, 256):
        scaled = counts[t] * t**2 / 25**t
        print(f"  {t:3}   {scaled:.9f}")
    assert abs(scaled / limit - 1) < 0.005
    l = 5
    q = 2 * l**4
    both = [grid_spectrum(l, flag) for flag in (False, True)]
    print(f"q={q} paired grids: t, q*B_t repeated, q*B_t shifted")
    for t in (1, 2, 3, 4, 5, 10, 20, 100, 1000):
        values = [q * fsum(x**t for x in spec) / len(spec) for spec in both]
        if t < l:
            assert max(abs(x - q * counts[t] / 25**t) for x in values) < 1e-11
        if t == l:
            assert values[0] > values[1]
        print(f"  {t:4}   {values[0]:.9f}   {values[1]:.9f}")
    assert abs(values[0] - 2) + abs(values[1] - 1) < 1e-10


if __name__ == "__main__":
    main()

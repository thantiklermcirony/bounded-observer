"""Independent finite enumeration and clock checks for Clock.md (Python 3.9+).

No history.py imports or stored sample values enter the enumeration.
"""
from cmath import exp
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, factorial, fsum, pi, sin, sqrt

Z = range(6)
OMEGA = exp(2j * pi / 6)


def fourier_label(amplitudes):
    """Read a unit phase ramp. Input omits the common factor 1/sqrt(6)."""
    p = [abs(sum(z * OMEGA ** (-j * k) for j, z in enumerate(amplitudes)) / 6) ** 2
         for k in Z]
    assert abs(sum(p) - 1) < 1e-12 and max(p) > 1 - 1e-12
    return p.index(max(p))


def signals(n):
    """All source settings. A and B start in |j,3j>; B is cleared before reading."""
    for x, s in product(Z, range(1 if n == 3 else 2)):
        z = OMEGA ** x
        U, V = (z**-2, z**3) if n == 3 else (z, (-1)**s / z)
        A, B = (U.conjugate() if n == 3 else U), V.conjugate()
        C = (A * B).conjugate()
        a, b, c = [fourier_label([v**j for j in Z]) for v in (A, B, C)]
        u = fourier_label([A**j * B**((3*j) % 6) for j in Z])
        assert (a + b + c) % 6 == 0 and (a + 3*b) % 6 == u
        assert c == ((-u if n == 3 else u) % 6)
        yield a, b, c, u


def fit(residuals):
    """Only (y-u, y+u) mod 6 reach this function. No sign or detector setting."""
    plus, minus = zip(*residuals)
    valid_plus = len({v % 3 for v in plus}) == 1
    valid_minus = len({v % 3 for v in minus}) == 1
    assert valid_plus or valid_minus
    sign, chosen = (1, plus) if valid_plus else (-1, minus)
    offset, votes = Counter(chosen).most_common(1)[0]
    assert 2 * votes > len(chosen)
    return sign, offset


def enumerate_training(rows, d, r):
    """Sum over ordered iid training records via their unordered histograms.

    Each signal occurs once per source setting. The two error outcomes have
    integer weights 4 and 1. Permutations carry their multinomial weight.
    Fresh trials are separate and clean. Also score full-input calibration.
    """
    counts = Counter()
    for a, b, c, u in rows:
        for error, weight in ((0, 4), (3, 1)):
            y = (c + d + error) % 6
            counts[((y-u) % 6, (y+u) % 6, (a+b+y) % 6)] += weight
    total = hits = full_hits = 0
    fac = [factorial(k) for k in range(r+1)]
    for hist in combinations_with_replacement(counts, r):
        multiplicity = fac[r]
        for event, frequency in Counter(hist).items():
            multiplicity //= fac[frequency]
            multiplicity *= counts[event] ** frequency
        sign, offset = fit([(p, m) for p, m, _ in hist])
        direct = Counter(v for _, _, v in hist).most_common(1)[0][0]
        for a, b, c, u in rows:
            target = (c + d) % 6
            total += multiplicity
            hits += multiplicity * ((sign*u + offset) % 6 == target)
            full_hits += multiplicity * ((direct - a - b) % 6 == target)
    assert total == len(rows) * (5 * len(rows)) ** r
    return F(hits, total), F(full_hits, total)


def vote(r):
    return F(sum(comb(r, i) * 4**(r-i) for i in range(r//2+1)), 5**r)


def quality(r):
    assert r % 2 and r > 0
    return vote(r) * (1 - F(1, 3**r))


def balanced_check():
    inputs = (0, 1, 2, 3, 4)
    words = {tuple((s*u+d) % 6 for u in inputs): (s, d)
             for s, d in product((-1, 1), Z)}
    assert len(words) == 12

    def dist(x, y):
        return sum(a != b for a, b in zip(x, y))

    distance = min(dist(x, y) for x in words for y in words if x != y)
    assert distance == 3
    tested = 0
    for word in words:
        for j, inc in product(range(5), range(1, 6)):
            received = list(word)
            received[j] = (received[j] + inc) % 6
            winners = [q for q in words if dist(q, received) <= 1]
            assert winners == [word]
            tested += 1
    print("balanced labels, minimum distance, single corruptions corrected", inputs, distance, tested)


def energy(n):
    # X,Y are defining-representation electric contributions, not bare couplings.
    if n == 3:
        X = Y = F(47, 72)
        gamma, a, b, c, d = F(1, 36), 2, -3, 1, 6
    else:
        X = Y = F(3, 8)
        gamma, a, b, c, d = F(1, 4), 1, 1, -2, -2
    A, B, C, D = X+a*a*gamma, Y+b*b*gamma, X+Y+c*c*gamma, d*d*gamma
    assert A+B+C == 3 and D == 1
    print("n A B C D contrast", n, A, B, C, D, (C-A-B)/D)


def timing(r):
    # Independent Simpson integration, flat expanding example with a(0)=1.
    L = 4*r + 5 + 24
    omega = F(4, L+1)
    R = 3*(r+1) + (r+3) + omega*L/2
    assert max(omega**2*(j+1)*(L-j)/4 for j in range(L)) == 1

    def horizon(n):
        def f(x):
            return (1e-5 + .01*float(R)*x**4)**(-.5)
        return (f(0) + f(1) + fsum((4 if j % 2 else 2)*f(j/n)
                                     for j in range(1, n))) / (3*n)

    T = horizon(4096)
    assert abs(horizon(2048) - T) < 1e-9
    transfer = pi/omega
    done = sin(min(float(omega)*T, pi)/2)**(2*L)
    q = F(L-13, L)
    window = sum(comb(L, j)*q**j*(1-q)**(L-j) for j in range(L-25, L))
    return L, R, transfer, T, float(window), done, done*float(quality(r))


def main():
    tables = {n: tuple(signals(n)) for n in (3, 2)}
    for n, rows in tables.items():
        energy(n)
        assert Counter(row[3] for row in rows) == Counter({u: len(rows)//6 for u in Z})
        print("n distinct source settings distinct (u,c)", n, len(rows), len({row[2:] for row in rows}))
    print("r ordinary rival equal_prior full_input")
    for r in (1, 3, 5, 7, 9):
        scores = []
        for rows in tables.values():
            values = {enumerate_training(rows, d, r) for d in Z}
            assert len(values) == 1
            score, full = values.pop()
            assert full == vote(r)
            scores.append(score)
        avg = sum(scores)/2
        assert avg == quality(r)
        print(r, *scores, avg, full)
    balanced_check()
    print("r L R transfer horizon forecast_window end_supremum correct_and_end")
    for r in (1, 3, 5, 7, 9, 11):
        L, R, *numbers = timing(r)
        print(r, L, R, *(f"{x:.9g}" for x in numbers))
    print("All checks passed.")


if __name__ == "__main__":
    main()

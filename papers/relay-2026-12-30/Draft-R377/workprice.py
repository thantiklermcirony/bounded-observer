"""Finite checks for Work.md. Python 3, standard library, no inputs."""

from math import log, sqrt


def close(a, b):
    if abs(a - b) > 2e-12:
        raise ArithmeticError((a, b))


def at_least(a, b):
    if a < b - 2e-12:
        raise ArithmeticError((a, b))


def kl(p, q):
    return sum(a * log(a / b) for a, b in zip(p, q) if a > 0)


def pair(p):
    return p, 1 - p


def f(u):
    at_least(u, 0)
    at_least(1, u)
    return kl(pair((1 + sqrt(min(1, max(0, u)))) / 2), (0.5, 0.5))


def score(lam, enc, exact=False):
    # Signs are indexed 0, 1. enc[x][m] is the probability of m given x.
    # Form the joint (X, M, Y) independently of the formula for the gain.
    mset = range(len(enc[0]))
    signs = range(2)
    joint = {(x, m, y): enc[x][m] * (1 + (lam if x == y else -lam)) / 4
             for x in signs for m in mset for y in signs}
    xm = [[sum(joint[x, m, y] for y in signs) for m in mset] for x in signs]
    ym = [[sum(joint[x, m, y] for x in signs) for m in mset] for y in signs]
    pm = [xm[0][m] + xm[1][m] for m in mset]
    close(sum(pm), 1)
    close(sum(joint[x, m, x] for x in signs for m in mset), (1 + lam) / 2)
    ix = sum(kl([2 * t for t in row], pm) for row in xm) / 2
    iy = sum(kl([2 * t for t in row], pm) for row in ym) / 2
    loss = sum(ym[y][m] * 2 * (1 - ym[y][m] / pm[m]) ** 2
               for y in signs for m in mset if pm[m])
    gain = 0.5 - loss
    u = sum((xm[0][m] - xm[1][m]) ** 2 / pm[m] for m in mset if pm[m])
    close(gain, lam ** 2 * u / 2)
    at_least(lam / 2, gain)
    bound = f(2 * gain / lam ** 2)
    check = close if exact else at_least
    check(ix, bound)
    check(ix - iy, bound - f(2 * gain))
    return gain, ix, ix - iy


def encoders():
    for i in range(33):
        for j in range(33):
            yield pair(i / 32), pair(j / 32)
    rows = [(i / 6, j / 6, (6 - i - j) / 6)
            for i in range(7) for j in range(7 - i)]
    for a in rows:
        for b in rows:
            yield a, b


def conditional():
    # For a binary target take two posteriors, varying weights and prior.
    count = 0
    for i in range(17):
        for j in range(17):
            for k in range(1, 16):
                a, b, w = i / 16, j / 16, k / 16
                prior = w * a + (1 - w) * b
                gain = 2 * (w * (a - prior) ** 2 + (1 - w) * (b - prior) ** 2)
                info = w * kl(pair(a), pair(prior)) + (1 - w) * kl(pair(b), pair(prior))
                at_least(info, f(2 * gain))
                at_least(f(2 * gain), gain)
                count += 1
    return count


def jump(state, before, after):
    # Energy levels in units k_B T are -log(before_i) and -log(after_i).
    return sum(p * (log(b) - log(a)) for p, b, a in zip(state, before, after))


def stairs(start, end, n):
    # Change energies at fixed state. Completely thermalize after each change.
    w = 0
    old = start
    for i in range(1, n + 1):
        new = tuple(((n - i) * a + i * b) / n for a, b in zip(start, end))
        w += jump(old, old, new)
        old = new
    return w


def protocol(n, strength, lam):
    pi = pair(0.7)
    def prepare(d):
        return stairs(pi, d, n) + jump(d, d, pi)
    def restore(d):
        return jump(d, pi, d) + stairs(d, pi, n)
    def mixtures(v):
        return [pair((1 + s * v) / 2) for s in [-1, 1]]
    write = sum(prepare(d) for d in mixtures(strength)) / 2
    local = restore(pair(0.5))
    with_y = sum(restore(d) for d in mixtures(strength * lam)) / 2
    return write + local, write + with_y


def main():
    count = symmetric = 0
    for lam in (0.1, 0.25, 0.5, 0.9, 1.0):
        for enc in encoders():
            score(lam, enc)
            count += 1
        for i in range(33):
            score(lam, (pair(i / 32), pair(1 - i / 32)), exact=True)
            symmetric += 1
    print("Binary and ternary encoder cases:", count)
    print("Symmetric encoder equality checks:", symmetric)
    print("Conditional binary posterior cases:", conditional())
    lam, strength = 0.6, 0.8
    gain, local, with_y = score(lam, (pair(0.9), pair(0.1)), exact=True)
    print("lambda=0.6  copy accuracy=0.9  Brier gain=%.6f" % gain)
    print("Mean net memory work / (k_B T)")
    print("  steps      local    with Y")
    previous = (float("inf"), float("inf"))
    for n in (1, 4, 16, 64, 256, 1024, 4096):
        result = protocol(n, strength, lam)
        for a, b, c in zip(previous, result, (local, with_y)):
            at_least(a, b)
            at_least(b, c)
        previous = result
        print("%7d   %.6f  %.6f" % (n, *result))
    print("  limit   %.6f  %.6f" % (local, with_y))
    at_least(0.0003, max(result[0] - local, result[1] - with_y))
    print("All checks passed. Calculations only.")


if __name__ == "__main__":
    main()

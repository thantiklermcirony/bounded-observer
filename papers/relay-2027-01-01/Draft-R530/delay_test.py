"""Exact finite checks for a fresh-word delay test. No experimental data."""
from fractions import Fraction as F
from itertools import product
from math import comb


def threshold():
    trials, allowance = 1200, 5
    rate = F(1266, 100000)
    recovery = (1 - 2 * rate) ** 2
    cap = 3 ** allowance * (1 - 2 * rate / 3) ** trials
    assert recovery > F(95, 100) and cap < F(930, 100000)
    print(f"Low-recovery null: bound {float(cap):.9f}, joint threshold {float(recovery):.10f}")
    error = F(1, 500)
    power = sum(comb(trials, j) * error**j * (1-error)**(trials-j)
                for j in range(allowance+1))
    print(f"Independent 0.2% losses: power {float(power):.9f}")


def adaptive_check():
    # Exact small tree. The next loss probability depends on prior losses.
    level = [(F(1), F(1), 0)]
    for step in range(10):
        children = []
        for probability, value, losses in level:
            rate = F(1 + (step + losses) % 4, 5)
            scale = value / (1 - 2*rate/3)
            children.append((probability*(1-rate), scale, losses))
            children.append((probability*rate, scale/3, losses+1))
        level = children
        assert sum(p*m for p, m, _ in level) == 1
    print(f"Adaptive tree: {len(level)} terminal paths, product expectation 1")


def checks():
    def chi(u, mask):
        return (-1)**((u & mask).bit_count())

    old = 5
    counts = [0]*6
    for u, a, b, c in product(range(8), repeat=4):
        masks = (a, b, c)
        target = chi(u, a ^ b ^ c)
        counts[0] += chi(old, a ^ b ^ c) == target
        for site, mask in enumerate(masks):
            # Reader at this site drops the final bit.
            answer = chi(u & 6, mask) * chi(u, a ^ b ^ c ^ mask)
            counts[site+1] += answer == target
        counts[4] += chi(u, a ^ b ^ (a ^ b)) == 1
        counts[5] += chi(old, a)*chi(old, b)*chi(old, c) == chi(old, a ^ b ^ c)
    scores = [F(x, 8**4) for x in counts]
    assert scores == [F(9,16), F(3,4), F(3,4), F(3,4), 1, 1]
    print("Old word, each weak site, forced mask, reused source:", *scores)


if __name__ == "__main__":
    threshold()
    adaptive_check()
    checks()

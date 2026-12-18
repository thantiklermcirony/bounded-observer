"""A controlled comparison using one register per end of each link."""
from fractions import Fraction as F
from math import comb


def flood(n, links, root, h):
    """Simulate reversible flag calculation, saving the final flags for inspection."""
    layers = [[0]*n for _ in range(h+1)]
    layers[0][root] = 1

    def toggle(t):
        new = layers[t].copy()
        for i, j in links:
            new[i] |= layers[t][j]
            new[j] |= layers[t][i]
        for i in range(n):
            layers[t+1][i] ^= new[i]

    for t in range(h):
        toggle(t)
    flags = tuple(layers[h])
    for t in reversed(range(h)):
        toggle(t)
    layers[0][root] ^= 1
    assert not any(map(any, layers))
    return flags


def overlap(flags, links, live, x):
    """Exchange labels. Each changed endpoint contributes sqrt(x)."""
    before = [flags[i] for edge in links for i in edge]
    after = before.copy()
    for j in live:
        a = 2*j
        after[a], after[a+1] = after[a+1], after[a]
    changes = sum(a != b for a, b in zip(before, after))
    assert changes % 2 == 0
    return x**(changes//2)


def direct(flags, links, live):
    """Independent small-system calculation at x = 9/25 using all basis amplitudes."""
    amps = [F(1)]
    for a, b in links:
        for i in (a, b):
            pair = (F(3,5), F(4,5)) if flags[i] else (1, 0)
            amps = [p*q for q in pair for p in amps]
    value = F(0)
    for i, amplitude in enumerate(amps):
        j = i
        for link in live:
            shift = 2*link
            if ((j >> shift) ^ (j >> (shift+1))) & 1:
                j ^= 3 << shift
        value += amplitude*amps[j]
    return value


def derivative(values):
    """Endpoint derivative from exact values R(j/M) of a degree <= M polynomial."""
    m = len(values)-1
    return m*sum((-1)**(j+1)*F(comb(m,j),j)*(values[-1]-values[m-j])
                 for j in range(1, m+1))

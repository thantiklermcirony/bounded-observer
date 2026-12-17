"""Checks with numbers for Nested.lean, made without its proofs: two clocks are run in turns of tiny steps, as places move under them."""
import numpy as np
rng = np.random.default_rng(8)


def clock(x, a, b, t):  # where the place x is after the time t by the clock of the edge a, b (2 pi to the unit): (x-a)/(b-x) grows by exp(2 pi t)
    w = (x - a) / (b - x) * np.exp(2 * np.pi * t); return (a + b * w) / (1 + w)


wrong = tried = 0
for _ in range(300):
    a, b = np.sort(rng.uniform(-3, 3, 2)); c, d = np.sort(rng.uniform(-3, 3, 2))
    if min(b - a, d - c, abs(a - c), abs(b - d)) < .25: continue
    nested = (a < c and d < b) or (c < a and b < d); n = 4000; T = 6.; h = T / n; far = lambda v: v[0] / v[1]
    # follow one place, told by an angle, so that being infinitely far is nothing special; count how often it goes round
    x = .37; ang = np.arctan(x); total = 0.
    for _ in range(n):
        y = clock(clock(clock(x, a, b, h / 2), c, d, -h), a, b, h / 2); new = np.arctan(y); step = (new - ang + np.pi / 2) % np.pi - np.pi / 2; total += step; x, ang = y, new
    rounds = abs(total) / np.pi; want = 2 * np.sqrt(abs((c - a) * (b - d) / ((b - a) * (d - c)))) * T if nested else 0
    tried += 1; wrong += abs(rounds - want) > 1.01 if nested else rounds > 1.01
    if tried <= 6: print("  %s  rounds in six units of time: %.2f, foretold %s" % ("one within the other" if nested else "crossing or apart  ", rounds, "%.2f" % want if nested else "none"))
print("two clocks in tiny turns: %d pairs of edges, %d wrong" % (tried, wrong))
# Is every place home after exactly the time foretold for one round?
off = 0
for _ in range(200):
    a, b = np.sort(rng.uniform(-3, 3, 2)); m = b - a
    if m < .5: continue
    c, d = a + m * rng.uniform(.1, .4), b - m * rng.uniform(.1, .4); T = 1 / (2 * np.sqrt((c - a) * (b - d) / ((b - a) * (d - c)))); n = 20000; h = T / n; x = x0 = rng.uniform(a, b)
    for _ in range(n): x = clock(clock(clock(x, a, b, h / 2), c, d, -h), a, b, h / 2)
    off = max(off, abs(np.arctan(x) - np.arctan(x0)))
print("after one round, the farthest that a place is from home: %.1e" % off)
# From the middle outwards. A place passes what is infinitely far when it jumps from far on one side to far on the other.
R = 4.; x = 1e-9; n = 200000; T = np.sqrt(R) / (R - 1); h = T / n
for t in range(n):
    y = clock(clock(x, -R, R, h), -1, 1, -h)
    if x > 1 and y < 0: break
    x = y
print("from the middle to the far end: %.4f of a round (foretold 0.5), and the farthest place met before it was %.0f" % ((t + 1) / n, x))
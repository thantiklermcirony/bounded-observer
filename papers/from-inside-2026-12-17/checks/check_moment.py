"""Checks with numbers for Moment.lean, made without its proofs."""
import numpy as np
rng = np.random.default_rng(11)

# 1. Lives with notes at random places, in order. What is told as "here" during a note, against the ball of that note.
wrong = seen = inside = shares = 0; fewest = {}
for _ in range(4000):
    a, b = 0., rng.uniform(1, 9); N = int(rng.integers(1, 9)); cuts = np.sort(rng.uniform(a, b, N - 1)); note = lambda t: np.searchsorted(cuts, t, side="right"); ends = np.concatenate([[a], cuts, [b]])
    L = np.diff(ends).max(); strictly = [(c, d) for c, d in zip(ends[:-1], ends[1:]) if a < c and d < b and d > c]
    if 2 * L < b - a: inside += 1; wrong += not strictly; fewest[N] = fewest.get(N, 0) + 1
    if N <= 2: shares += 1; wrong += bool(strictly)
    for _ in range(20):
        out, back = np.sort(rng.uniform(a, b, 2)); i, j = note(out), note(back); seen += 1; here = i == j; ball = any(c < out and back < d for c, d in zip(ends[:-1], ends[1:])); wrong += here != ball
print("1. %d lives, %d echoes, %d wrong. Lives where no note lasts half: %d, by number of notes %s" % (4000, seen, wrong, inside, dict(sorted(fewest.items()))))

# 2. The clock of a ball in space and time, as the books have it (Casini, Huerta, Myers): it moves the time t by (R^2 - t^2 - r^2) / 2R and the distance r by - t r / R.
R, m = 2.3, .7; worst = 0; clock = lambda a, b, u: (u - a) * (b - u) / (b - a)
for _ in range(10000):
    t, r = rng.uniform(-3, 3), rng.uniform(0, 4); dt, dr = (R * R - t * t - r * r) / (2 * R), -t * r / R
    worst = max(worst, abs((dt - dr) - clock(-R, R, t - r)), abs((dt + dr) - clock(-R, R, t + r)))
print("2. our clock of a stretch, against the known clock of a ball: largest difference %.1e" % worst)
T = 2 * R; print("3. how warm a life is in its middle, times its length: ours %.6f, Martinetti and Rovelli 2/pi = %.6f" % (T / (2 * np.pi * clock(0, T, T / 2)), 2 / np.pi))

# 4. What if notes are not in order? Room 0 is used twice.
note = lambda t: 0 if t < 1 else 1 if t < 2 else 0
print("4. notes out of order: an echo out at 0.5 and back at 2.5 is told as", "here, though it was far. So the order is needed" if note(.5) == note(2.5) else "far")
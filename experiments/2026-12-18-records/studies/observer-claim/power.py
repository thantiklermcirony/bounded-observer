"""Can 18 people with 96 trials each tell one reading from two? Made-up people only, no real data.

On every trial a person says MINE or not, and TOGETHER or not.
One reading:  both answers are cuts through one and the same inner reading. Then, slips of the finger aside, one of the
              two kinds of disagreement never happens: (together, not mine) or (late, mine).
Two readings: each answer has a reading of its own. rho says how much the two readings wobble together.

S = over all people, how often the rarer kind of disagreement happened, divided by how often it would happen if the two
answers had nothing in common but the kind of trial. 0: one reading. 1: two separate ones.
"""
import numpy as np

rng = np.random.default_rng(20261218)
PEOPLE, TRIALS, RUNS = 36, 48, 4000  # 18 people, the two delays that they had got used to scored apart


def score(mine, together, kind):
    num = den = 0.0
    for m, t, k in zip(mine, together, kind):
        seen = np.array([(t & ~m).sum(), (~t & m).sum()], float)
        due = np.zeros(2)
        for s in (0, 1):
            w = k == s
            pm, pt = m[w].mean(), t[w].mean()
            due += w.sum() * np.array([pt * (1 - pm), (1 - pt) * pm])
        j = int(np.argmin(seen - 1e-9 * due))
        if due[j] >= 3:
            num += seen[j]
            den += due[j]
    return num / den if den else np.nan


def people(rho, slip):
    kind = np.tile(np.arange(TRIALS) % 2, (PEOPLE, 1))
    shift_m, shift_t = rng.uniform(0.3, 2.5, (2, PEOPLE, 1))
    if rho == 1:
        shift_t = shift_m
    cut_m, cut_t = rng.normal(0, 0.6, (2, PEOPLE, 1))
    common = rng.standard_normal((PEOPLE, TRIALS))
    x = common
    y = rho * common + np.sqrt(1 - rho ** 2) * rng.standard_normal((PEOPLE, TRIALS))
    mine = x + shift_m * (kind - 0.5) > cut_m
    together = y + shift_t * (kind - 0.5) > cut_t
    mine ^= rng.random(mine.shape) < slip
    together ^= rng.random(mine.shape) < slip
    return score(mine, together, kind)


for rho, slip in [(1, 0.0), (1, 0.02), (1, 0.05), (0.95, 0.02), (0.9, 0.02), (0.8, 0.02), (0.6, 0.02), (0.3, 0.02), (0, 0.02)]:
    s = np.array([people(rho, slip) for _ in range(RUNS)])
    q = np.nanpercentile(s, [2.5, 50, 97.5])
    print(f"rho {rho:<4} slips {slip:.2f}:  S = {q[1]:.2f}  (95 of 100 runs {q[0]:.2f} to {q[2]:.2f})   S<0.30: {np.mean(s < 0.30):.3f}   S>0.45: {np.mean(s > 0.45):.3f}")

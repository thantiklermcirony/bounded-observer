"""Made-up water for the judge in `cyano_test.py`. No real data here.

  python cyano_madeup.py <pairs> <kind> <seed> [loudness of the sensor]          needs numpy and scipy

Two vessels with the plan of the experiment: light 477 + 23 and 571 + 29 a day, pump 0.18 and 0.21 a day, a flush every 4 or 5
days two hours after the light step. The same cells in both, drawn at random, kept only if both populations fall between day 14
and day 50 (day 68 for `memory`). The sensor adds noise and small leftovers of being taken off once a day.

KINDS
  honest   each cell earns by the light it sees now, and cells leave only through the pump
  memory   cells get used to stronger light, with a delay of 1 to 4 days
  bleach   in strong light cells lose colour, with a delay of 1 to 4 days, so the water clears faster than the pump works
  dying    in strong light cells also die, up to twice as fast as the pump takes them
  stick    a part of the cells sits on the walls and comes back within a day or so, so a flush heals faster than the pump allows
"""
import copy
import json
import sys
import time

import numpy as np

import cyano_test as judge

G = np.linspace(-9, 11, 4001)
EG = np.exp(G)


def cells(rng):
    return dict(top=rng.uniform(0.35, 1.6), h=np.exp(rng.uniform(np.log(8), np.log(120))), best=np.exp(rng.uniform(np.log(50), np.log(700))), bare=rng.uniform(0.0, 0.6))


def table(c, best=None):
    p = c["top"] * EG / (c["h"] / (best or c["best"]) ** 2 * EG ** 2 + EG + c["h"])
    return np.concatenate([[0], np.cumsum((p[1:] + p[:-1]) / 2 * (G[1] - G[0]))])


def speed(b, L, P, pump, bare):
    s, x = b + bare, np.log(L)
    return b / s * (np.interp(x, G, P) - np.interp(x - s, G, P)) - pump * b


def rest(L, P, pump, bare):
    b = np.linspace(0.05, 14, 1400)
    f = speed(b, L, P, pump, bare)
    s = np.where((f[:-1] > 0) & (f[1:] <= 0))[0]
    return b[s[-1]] if len(s) else None


def water(rng, c, v, kind, days, dt):
    pump, (first, step), P = judge.PUMP[v], judge.LIGHT[v], table(c)
    b = rest(first, P, pump, c["bare"])
    if b is None or not 1.0 < b < 12:
        return None
    flush = [rng.uniform(0.3, 0.6)]
    start, day = flush[0] - 2 / 24, 0
    while day < days:
        day += rng.choice([4, 5], p=[0.6, 0.4])
        flush.append(day + flush[0])
    drop, tau, strength, kill = rng.uniform(0.035, 0.09), rng.uniform(1.0, 4.0), rng.uniform(0.1, 0.45), rng.uniform(0.3, 2.0)
    wall, swap = rng.uniform(0.1, 0.5), rng.uniform(0.7, 3.0)          # share on the walls, exchange per day
    used, colour, stuck, n, i_f = first, 1.0, wall * b, int(days / dt), 0
    K, tables = np.empty(n), {}
    for i in range(n):
        t = i * dt
        L = first + step * max(0, int(np.floor(t - start)))
        if kind == "memory":
            used += dt / tau * (L - used)
            key = round(used / 10)
            if key not in tables:
                tables[key] = table(c, c["best"] * (key * 10 / first) ** strength)
            P = tables[key]
        if i_f < len(flush) and t >= flush[i_f]:
            b *= 1 - drop * rng.uniform(0.8, 1.2)
            i_f += 1
        b += dt * speed(b, L, P, pump, c["bare"])
        middle = L * np.exp(-(b * colour + c["bare"]) / 2)
        if kind == "bleach":
            colour += dt / tau * (1 / (1 + (middle / (2.5 * c["best"])) ** 2) - colour)
        if kind == "dying":
            x = (middle / (2.5 * c["best"])) ** 2
            b -= dt * kill * pump * x / (1 + x) * b
        if kind == "stick":
            go = dt * swap * (wall * b - stuck)
            b, stuck = b - go, stuck + go
        b = max(b, 1e-4)
        K[i] = b * colour + c["bare"]
    return np.arange(n) * dt, K


def sensor(rng, t, y, loud):
    noise, daily = loud * np.exp(rng.uniform(np.log(0.001), np.log(0.006))), loud * np.exp(rng.uniform(np.log(0.0005), np.log(0.006)))
    off = np.cumsum(rng.normal(0, daily, int(t[-1]) + 3))[(t + 0.6).astype(int)] * 0.6
    a, e, slow = np.exp(-1 / 12), rng.normal(0, 1, len(t)), np.empty(len(t))
    slow[0] = e[0]
    for i in range(1, len(t)):
        slow[i] = a * slow[i - 1] + np.sqrt(1 - a * a) * e[i]
    return y * (1 + noise * (0.6 * slow + 0.8 * rng.normal(0, 1, len(t))) + off)


def fallen(t, y):
    low = np.where(y < np.maximum.accumulate(y) / 2)[0]
    return t[low[0]] if len(low) else np.inf


def vessel(rng, c, v, kind, loud):
    days = 76 if kind == "memory" else 58
    if rest(judge.LIGHT[v][0], table(c), judge.PUMP[v], c["bare"]) is None:
        return None
    quick = water(copy.deepcopy(rng), c, v, kind, days, 1 / 24)
    if quick is None or not 13 < fallen(*quick) < days - 6:
        rng.random()
        return None
    t, y = water(rng, c, v, kind, days, 1 / 288)
    return (t, sensor(rng, t, y, loud)) if 14 < fallen(t, y) < days - 8 else None


if __name__ == "__main__":
    many, kind, seed, loud = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    rng, t0, rows = np.random.default_rng(seed), time.time(), []
    while len(rows) < many and time.time() - t0 < 1500:
        c = cells(rng)
        pair = []
        for v in (0, 1):
            x = vessel(rng, c, v, kind, loud)
            if x is None:
                break
            pair.append(x)
        if len(pair) < 2:
            continue
        r = judge.judge(pair, say=None)
        rows.append(r)
        print(len(rows), " ".join(f"{k}:{'yes' if p else 'no '}" for k, p in r["passed"].items()), "|", " || ".join(
            f"fall {x['fall']:.1f}, fastest {x['fastest']:.2f}, rate {x['rate']:.2f}, 12 days {x['far'][1]:+.1f}, 7 days {x['close'][1]:+.1f}, other {x['other']:+.1f}, g {x['g']:+.2f}+-{x['g_error']:.2f}, left {100 * x['left']:.2f}%"
            for x in r["vessels"]), f"({time.time() - t0:.0f} s)", flush=True)
    json.dump(dict(kind=kind, loud=loud, seed=seed, rows=rows), open(f"madeup_{kind}_{loud}_{seed}.json", "w"), default=float)
    print("share that passes:", {k: round(float(np.mean([r["passed"][k] is True for r in rows])), 2) for k in "123456"}, "of", len(rows))

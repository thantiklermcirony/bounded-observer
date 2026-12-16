"""Why the water test came out as it did. Written after the judge had run, so nothing here counts as a prediction.

  python cyano_why.py <the .zip or .ods from DANS> [figure.json]          needs numpy and scipy

It uses the locked judge (`cyano_test.py`) for reading, fitting and following, and changes only what the judge got wrong about the
record: which drops were flushes. The judge asked for drops of at least 1.5%. Three flushes of M2 were a little shallower, so it missed
them, and it took a stretch of the steep fall near day 28.5 for a flush. The true ones come two hours after the light step, 4 to 6 days
apart, six in each vessel. Days are days of the file's own clock.
"""
import json
import sys

import numpy as np
from scipy.optimize import least_squares

import cyano_test as J

H = J.HOUR
FLUSH = ([1.55, 5.42, 11.59, 15.55, 20.42, 25.41], [1.55, 5.58, 11.59, 15.55, 20.42, 25.41])
QUIET = (4, 5)                                                       # how many of them were followed by some way back


def middle(t, y, a, b):
    k = (t >= a) & (t < b) & np.isfinite(y)
    return np.median(y[k]) if k.sum() > 3 else np.nan


def true_record(t, y, v):
    f = np.array(FLUSH[v])
    start = f[0] - 2 * H
    th, yh = J.hours(t, y)
    k = th > start - 2 * H
    drop = np.array([1 - middle(t, y, x + 0.8 * H, x + 2.5 * H) / middle(t, y, x - 6 * H, x - 2.5 * H) for x in f])
    return dict(t=th[k], y=yh[k], flush=f, drop=drop, start=start, fall=np.inf, top=J.half(th[k], yh[k])[1])


def end_of(t, y, v, top):
    """the last day, the last six hours, and when half of the top would have been reached"""
    ok = np.isfinite(y)
    t, y = t[ok], y[ok]
    day = np.log(np.mean(y[np.abs(t - (t[-1] - 1)) < 0.5 * H]) / np.mean(y[-6:]))
    k = t > t[-1] - 0.25
    share = -np.polyfit(t[k], np.log(y[k]), 1)[0]
    return dict(last=y[-1] / y.max(), day=day / J.PUMP[v], six=share / J.PUMP[v], half=t[-1] + np.log(y[-1] / (top / 2)) / share)


def alarm(track, horizon):
    run = 0
    for now, day in track:
        run = run + 1 if day - now <= horizon else 0
        if run == 2:
            return now, day
    return np.nan, np.nan


def parabola(r, days=10):
    """no law at all: a parabola through the last ten days, followed until half of the highest level so far"""
    out, n = [], 10
    while r["start"] + n - 0.5 * H <= r["t"][-1]:
        now = r["start"] + n - 0.5 * H
        k = (r["t"] <= now) & (r["t"] > now - days)
        p, a = np.polyfit(r["t"][k] - now, r["y"][k], 2), np.arange(0, 45, H)
        low = np.where(np.polyval(p, a) < J.half(r["t"][r["t"] <= now], r["y"][r["t"] <= now])[1] / 2)[0]
        out.append((now, now + a[low[0]] if len(low) else np.inf))
        n += 1
    return out


def way_back(r, v):
    """the first four days after each quiet flush, all flushes of a vessel together: one pace, one drop, a slope for each"""
    f, T, Y, G = r["flush"], [], [], []
    for g, x in enumerate(f[:QUIET[v]]):
        base = np.median(r["y"][(r["t"] > x - 7 * H) & (r["t"] < x - 3 * H)])
        k = (r["t"] > x + 4 * H) & (r["t"] < min(x + 4, f[g + 1] - 2 * H))
        T, Y, G = T + [r["t"][k] - x], Y + [100 * (r["y"][k] / base - 1)], G + [np.full(k.sum(), g)]
    T, Y, G = map(np.concatenate, (T, Y, G))
    free = least_squares(lambda q: -q[0] * np.exp(-q[1] * T) + q[2 + G] * T - Y, [2.0, 0.5] + [0.0] * QUIET[v])
    held = least_squares(lambda q: -q[0] * np.exp(-J.PUMP[v] * T) + q[1 + G] * T - Y, [2.0] + [0.0] * QUIET[v])
    return free.x[1], np.sqrt(np.mean(free.fun ** 2)), np.sqrt(np.mean(held.fun ** 2))


if __name__ == "__main__":
    V, fig = J.read(sys.argv[1]), []
    for v, (t, y) in enumerate(V):
        pump, r = J.PUMP[v], true_record(t, y, v)
        e = end_of(t, y, v, r["top"])
        print(f"\nM{v + 1}   pump {pump:.2f} a day")
        print("  one flush, three rulers: a tenth of the water, 3 to 5% of the cells (the authors' correction), and of the reading "
              + ", ".join("in a hole" if np.isnan(d) else f"{100 * d:.1f}%" for d in r["drop"]))
        back = J.returns(dict(r, fall=1e9), v)
        print("  pace of the way back after each flush, in pumps: " + ", ".join(f"{a[1] / pump:+.1f} +- {a[2] / pump:.1f}" for a in back))
        pace, free, held = way_back(r, v)
        print(f"  all quiet flushes together: {pace:.2f} a day, {pace / pump:.1f} pumps. It misses the readings by {free:.2f}%. At the pace of the pump it would miss by {held:.2f}%")
        print(f"  the end: {100 * e['last']:.0f}% of the highest reading is left. Lost in the last day: {e['day']:.2f} pumps. In the last six hours: {e['six']:.2f} pumps")
        print(f"  going on like that, half of the top would be crossed on day {e['half']:.1f}. The record stops on day {t[-1]:.1f}")
        r["drop"] = np.where(np.isfinite(r["drop"]), r["drop"], np.nanmedian(r["drop"]))
        edge = J.forward(r, J.any_edge(v), 7.0, whole_way=True)[2]
        ends = J.forward(r, J.two_ends(v), 12.0, whole_way=True)[2]
        curve = parabola(r)
        for name, track, far in (("any edge", edge, 7.0), ("two ends", ends, 12.0), ("a parabola", curve, 7.0)):
            now, day = alarm(track, far)
            print(f"  {name}: " + ("no alarm up to the end" if np.isnan(now) else f"alarm on day {now:.1f}, {e['half'] - now:.1f} days ahead. It says day {day:.1f}, off by {day - e['half']:+.1f}"))
        print("    any edge, evening > day foretold: " + " ".join(f"{a:.0f}>{b:.1f}" if np.isfinite(b) else f"{a:.0f}>never" for a, b in edge))
        P = J.pieces(r, t[-1])
        a0, s, b, c = J.fit(J.any_edge(v), [(x, z / np.median(P[0][1][:6])) for x, z in P], r["start"], J.any_edge(v).starts)["p"]
        first, step = J.LIGHT[v]
        light = first * np.exp((b * b / (4 * c) - a0) / s)
        print(f"  on the whole record the number d of the edge goes through zero at light {light:.0f}, on day {r['start'] + (light - first) / step:.0f}")
        k = np.arange(0, len(r["t"]), 4)
        fig.append(dict(t=np.round(r["t"][k], 2).tolist(), y=np.round(r["y"][k] / r["y"].max(), 4).tolist(), flush=FLUSH[v], half=round(e["half"], 2),
                        edge=[[round(a, 2), round(b, 2) if np.isfinite(b) else None] for a, b in edge], curve=[[round(a, 2), round(b, 2) if np.isfinite(b) else None] for a, b in curve]))
    if len(sys.argv) > 2:
        json.dump(fig, open(sys.argv[2], "w"))

"""The judge for CYANO.md. It turns each of the six sentences into yes or no.

Written after reading how the experiment was done and how the file is laid out (with every digit hidden), and before
reading any number in it. It has been tried only on made-up water (`cyano_madeup.py`).

  python cyano_test.py <the .zip or .ods from DANS> [result.json]          needs numpy and scipy

INSIDE RULERS
  y      the reading: by how many factors of e the light gets weaker on its way through the water. Two waters one behind the
         other multiply what they let through, so this is the number that adds. The file gives it per metre. We undo that with
         the thickness of the vessel (0.05 m), which then drops out: no length is left anywhere
  pump   the share of the water that is replaced, 0.18 a day in M1 and 0.21 a day in M2. It is the same at all times and at all
         levels, so it is the clock
  light  only ratios count. M1: 477 at the first flush and 23 more each day. M2: 571 and 29 more. The unit drops out

WORDS
  hour   the middle reading of each clock hour. All rules use hours
  flush  a sudden drop: the middle of one hour against the middle of the hour before. Drops at least 3 days apart, at least 1.5%
         deep (1.0%, then 0.7%, if fewer than three are found) and at least 0.35 times as deep as the usual big one. They come
         at one time of day, two hours after the light step. Those more than 4 hours off are dropped
  start  two hours before the first flush. Light steps are counted from there. Nothing before it is used
  fall   the first hour from which on the reading stays for a day below half of its highest level so far (middle of 13 hours)
  piece  the hours between two flushes, without the two hours after a flush. A hole of more than six hours cuts too.
         Every piece has a starting level of its own, so the size of a flush is never used in a fit
  noise  from hour to hour, plus 0.3% of the reading. One hour in three is used in a fit
  evening  the last half hour before a light step. A forecast made then uses nothing that was read later, and it knows the plan:
         a light step each day, and a flush every 4.5 days after the last one, as deep as the middle one so far

LAWS
  two ends   y' = (y - w) (earned - pump), where w is what the water dims without cells, and earned is the mean, over the
             light's way through the water, of what a cell earns in light L:  p = top / (1 + 2 q cosh(ln L - ln best)).
             Too little and too much light are mirror images when light is counted in ratios. Four numbers: top, q, best, w
  any edge   y' = y (A + s k + b z + c z^2), where z = y / y(start) - 1 and k = ln(light / light at the start). It knows nothing of
             light, pump or cells. Its edge is where d = b^2 - 4 c (A + s k) is zero, and d goes straight through it.
             Four numbers: A, s, b, c

RULES, each for both vessels
  1  Every stretch of 24 hours without a flush, from the first flush until the reading is below a fifth of its top:
     ln(reading before / reading after) per day. Passes if the largest is at most 1.1 times the pump.
  2  At every flush before the fall but the first: from 2.4 days before to 2.4 days after (not across another flush),
     y' = v + a (light steps) - rate (y - y before the flush). Passes if the middle rate is at most the pump.
  3  From the tenth evening on, two ends is fitted to everything read so far (from yesterday's numbers and from three fixed
     sets, the best is kept) and followed until the reading is half of the highest so far. Alarm: the second evening running
     on which that is at most 12 days away. Passes if the day foretold then is within 3 days of the fall.
  4  The same with any edge, and 7 days instead of 12.
  5  Two ends is fitted to one vessel, from the first flush until the reading is below a quarter of its top. From the other
     vessel only the reading 2 to 8 hours after its first flush is taken, its pump, its light and the times of its flushes.
     Passes if the day foretold for its fall is within 5 days.
  6  Two ends with a fifth number g: for a cell, light dims 1 + g times as fast as for the meter. Fitted to the same stretch
     as in 5, each vessel alone. Passes if g is within 0.3 of zero.
"""
import io
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.optimize import least_squares

DEPTH = 0.05
PUMP = (0.18, 0.21)
LIGHT = ((477.0, 23.0), (571.0, 29.0))
HOUR = 1 / 24


# ------------------------------------------------------------------------------------------------ reading the file
def read(path):
    """time in days, and the reading of M1 and M2 (how many factors of e)"""
    T, O = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}", "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
    z = zipfile.ZipFile(path)
    if "content.xml" not in z.namelist():
        z = zipfile.ZipFile(io.BytesIO(z.read([n for n in z.namelist() if n.lower().endswith(".ods")][0])))
    raw = z.read("content.xml")
    if b"<!DOCTYPE" in raw[:2000] or b"<!ENTITY" in raw:
        raise SystemExit("the file declares entities: not read")
    table, cols, out = next(ET.fromstring(raw).iter(T + "table")), None, []
    for row in table.iter(T + "table-row"):
        cells = []
        for c in row:
            if c.tag in (T + "table-cell", T + "covered-table-cell"):
                k = int(c.get(T + "number-columns-repeated", "1"))
                v = c.get(O + "value")
                cells += [(float(v) if v is not None else None, "".join(c.itertext()).strip())] * min(k, 20)
        if cols is None:
            if cells and cells[0][1].lower().startswith("time"):
                cols = {int(m.group(1)) - 1: j for j, (_, s) in enumerate(cells) for m in [re.fullmatch(r"M\s*([12])", s)] if m}
            continue
        if cells and cells[0][0] is not None:
            out += [[cells[0][0]] + [cells[cols[v]][0] if len(cells) > cols[v] and cells[cols[v]][0] is not None else np.nan for v in (0, 1)]]
    a = np.array(out, float)
    a = a[np.argsort(a[:, 0], kind="stable")]
    return [(a[:, 0], a[:, 1 + v] * DEPTH) for v in (0, 1)]


def hours(t, y):
    ok = np.isfinite(y) & np.isfinite(t)
    h, y = np.floor(t[ok] * 24 + 1e-6).astype(int), y[ok]
    u, i = np.unique(h, return_index=True)
    return (u + 0.5) / 24, np.array([np.median(v) for v in np.split(y, i[1:])])


def sudden(t, y, least, gap=3.0):
    ok = np.isfinite(y) & np.isfinite(t)
    t, y = t[ok], y[ok]
    w, n = max(3, int(round(HOUR / np.median(np.diff(t))))), len(y)
    s = np.median(sliding_window_view(y, w), axis=1)
    before, after = np.full(n, np.nan), np.full(n, np.nan)
    before[w:], after[: n - w] = s[: n - w], s[1: n - w + 1]
    far = np.concatenate([np.full(w, np.inf), t[w:] - t[:-w]]) > 2.5 * HOUR
    d = np.where(far | ~np.isfinite(after / before) | (before <= 0), 0, after / before - 1)
    found = []
    while len(found) < 60:
        i = int(np.argmin(d))
        if d[i] > -least:
            break
        found.append((t[i], -d[i]))
        d[np.abs(t - t[i]) < gap] = 0
    return np.array(sorted(found)).reshape(-1, 2)


def half(th, yh, share=0.5):
    """the hour of the fall, and the highest level up to then (or up to the end)"""
    level = np.array([np.median(yh[max(0, i - 6):i + 7]) for i in range(len(yh))])
    top = np.maximum.accumulate(level)
    for i in np.where(yh < top * share)[0]:
        if np.median(yh[i:i + 24]) < top[i] * share:
            return th[i], top[i]
    return np.nan, top[-1]


def record(t, y):
    for least in (0.015, 0.010, 0.007):
        f = sudden(t, y, least)
        if len(f) >= 3:
            break
    else:
        raise SystemExit("fewer than three flushes found")
    f = f[f[:, 1] > 0.35 * np.median(np.sort(f[:, 1])[::-1][: max(3, len(f) // 2)])]
    z = np.exp(2j * np.pi * f[:, 0])
    phase = np.angle(np.median(z.real) + 1j * np.median(z.imag)) / (2 * np.pi)
    f = f[np.abs((f[:, 0] - phase + 0.5) % 1 - 0.5) < 4 * HOUR]
    start = f[0, 0] - 2 * HOUR
    th, yh = hours(t, y)
    k = th > start - 2 * HOUR
    th, yh = th[k], yh[k]
    fall, top = half(th, yh)
    return dict(t=th, y=yh, flush=f[:, 0], drop=f[:, 1], start=start, fall=fall, top=top)


def until(r, share):
    """the hour at which the reading, after the fall, is below a share of its top"""
    k = r["t"][(r["y"] < share * r["top"]) & (r["t"] > r["fall"])] if np.isfinite(r["fall"]) else []
    return k[0] if len(k) else r["t"][-1]


def pieces(r, end):
    t, y, f = r["t"], r["y"], r["flush"]
    k = (t <= end) & (t > f[0])
    for x in f:
        k &= ~((t > x - 0.75 * HOUR) & (t < x + 2 * HOUR))
    i = np.where(k)[0]
    if len(i) == 0:
        return []
    cut = [t[b] - t[a] > 0.25 or np.any((f > t[a]) & (f < t[b])) for a, b in zip(i[:-1], i[1:])]
    part = np.concatenate([[0], np.cumsum(cut)])
    return [(t[i[part == p]], y[i[part == p]]) for p in range(part[-1] + 1) if np.sum(part == p) >= 10]


# ------------------------------------------------------------------------------------------------ the two laws
def summed(L, a, h):
    """what a cell earns, summed over the light's way: L / (a L^2 + L + h), over ln L"""
    q = 1 - 4 * a * h
    r = np.sqrt(np.abs(q)) + 1e-9
    u = 2 * a * L + 1
    return np.where(q > 0, np.log(np.abs((u - r) / (u + r)) + 1e-300) / r, 2 / r * np.arctan(u / r))


def two_ends(v, own_ruler=False):
    pump, (first, step) = PUMP[v], LIGHT[v]

    def law(p, n):
        top, q, best, w = np.exp(p[0]), np.exp(p[1]), np.exp(p[2]), p[3]
        g = 1 + (p[4] if own_ruler else 0.0)
        a, h, L = q / best, q * best, first + step * max(n, 0)
        front = summed(L, a, h)

        def speed(y):
            y = np.maximum(y, w + 1e-6)
            return (y - w) * (top * (front - summed(L * np.exp(-g * y), a, h)) / (g * y) - pump)
        return speed
    law.longest = 0.5
    law.starts = [[np.log(0.8), np.log(0.2), np.log(200), 0.2], [np.log(0.5), np.log(0.15), np.log(120), 0.1], [np.log(1.3), np.log(0.3), np.log(350), 0.3]]
    law.lower, law.upper = [np.log(0.2), np.log(0.005), np.log(15), 0.0], [np.log(6), np.log(5), np.log(3000), 1.5]
    law.likely = lambda q: [(q[0] - np.log(0.8)) / 1.0, (q[1] - np.log(0.2)) / 1.5, (q[2] - np.log(200)) / 1.5, (q[3] - 0.2) / 0.4]
    if own_ruler:
        base = law.likely
        law.starts, law.lower, law.upper = [s + [0.0] for s in law.starts], law.lower + [-0.6], law.upper + [1.5]
        law.likely = lambda q: base(q) + [q[4] / 0.5]
    law.floor, law.relative = (lambda p: p[3]), False
    return law


def any_edge(v):
    ratio = LIGHT[v][1] / LIGHT[v][0]

    def law(p, n):
        A, b, c = p[0] + p[1] * np.log1p(ratio * max(n, 0)), p[2], p[3]
        return lambda y: y * (A + (y - 1) * (b + c * (y - 1)))
    law.longest = 0.34
    law.starts = [[0.0, -0.1, -0.1, -0.3], [0.02, -0.2, -0.2, -1.0], [0.0, -0.05, 0.0, -0.1]]
    law.lower, law.upper = [-0.6, -3, -4, -30], [0.6, 1, 4, 6]
    law.likely = lambda q: [q[2] / 1.0, (q[3] + 0.5) / 3.0]
    law.floor, law.relative = (lambda p: 0.0), True
    return law


def steps(speed, y0, dt, longest):
    """fourth-order steps, read off between them by a cubic"""
    n = max(1, int(np.ceil(dt[-1] / longest)))
    h = dt[-1] / n
    if h <= 0:
        return np.repeat(y0[None], len(dt), 0)
    ys, fs = [y0], [speed(y0)]
    for _ in range(n):
        y, k1 = ys[-1], fs[-1]
        k2 = speed(y + h / 2 * k1)
        k3 = speed(y + h / 2 * k2)
        k4 = speed(y + h * k3)
        ys.append(np.clip(y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), 1e-9, 50.0))
        fs.append(speed(ys[-1]))
    i = np.minimum((dt / h - 1e-12).astype(int), n - 1)
    u, Y, F = (dt / h - i)[:, None], np.array(ys), np.array(fs)
    return ((2 * u ** 3 - 3 * u ** 2 + 1) * Y[i] + (u ** 3 - 2 * u ** 2 + u) * h * F[i]
            + (-2 * u ** 3 + 3 * u ** 2) * Y[i + 1] + (u ** 3 - u ** 2) * h * F[i + 1])


def follow(law, p, y0, t0, times, start, flushes=(), after=None):
    """the light stands still from one light step to the next. p: (numbers, sets), y0: (sets,)"""
    out, y, t, i, flushes = np.empty((len(times), len(y0))), y0, t0, 0, list(flushes)
    while i < len(times):
        n = np.floor(t - start + 1e-9)
        stop, flush = start + n + 1, False
        if flushes and flushes[0] < stop:
            stop, flush = max(flushes.pop(0), t), True
        j = i
        while j < len(times) and times[j] <= stop + 1e-12:
            j += 1
        dt = np.maximum.accumulate(np.maximum(np.append(times[i:j], stop) - t, 0))
        v = steps(law(p, n), y, dt, law.longest)
        out[i:j] = v[:-1]
        y, t, i = after(v[-1]) if flush else v[-1], stop, j
    return out


def fit(law, parts, start, guesses, rounds=40, thin=3):
    """the numbers of the law are shared by all pieces, the starting levels are not"""
    ts, ys, m, k = [t[::thin] for t, _ in parts], [y[::thin] for _, y in parts], len(parts), len(law.lower)
    data = np.concatenate(ys)
    d = np.concatenate([np.diff(y) for _, y in parts])
    noise = 1.4826 * np.median(np.abs(d - np.median(d))) / np.sqrt(2)
    w = 1 / np.sqrt(noise ** 2 + (0.003 * data) ** 2)

    def model(Q):
        return np.concatenate([follow(law, Q[:, :k].T, Q[:, k + j], ts[j][0], ts[j], start) for j in range(m)])

    def miss(q):
        return np.concatenate([(model(q[None])[:, 0] - data) * w, law.likely(q)])

    def slope(q):
        e = 1e-5 * np.maximum(np.abs(q), 1e-2)
        M, b = model(np.vstack([q, q + np.diag(e)])), np.array(law.likely(q))
        return np.vstack([((M[:, 1:] - M[:, :1]) / e) * w[:, None], np.array([(np.array(law.likely(q + x)) - b) / x[i] for i, x in enumerate(np.diag(e))]).T])

    lo, hi, best = np.r_[law.lower, np.full(m, 1e-6)], np.r_[law.upper, np.full(m, 49.0)], None
    for g in guesses:
        q0 = np.clip(np.r_[g, [np.median(y[:3]) for y in ys]], lo + 1e-9, hi - 1e-9)
        try:
            r = least_squares(miss, q0, jac=slope, bounds=(lo, hi), x_scale="jac", max_nfev=rounds)
        except (ValueError, np.linalg.LinAlgError):
            continue
        if best is None or r.cost < best.cost:
            best = r
    if best is None:
        return None
    cov = np.linalg.pinv(best.jac.T @ best.jac) * 2 * best.cost / max(1, len(data) - len(best.x)) * thin
    return dict(p=best.x[:k], y0=best.x[k:], error=np.sqrt(np.diag(cov))[:k], left=float(np.sqrt(np.mean((best.fun[: len(data)] / w / data) ** 2))))


# ------------------------------------------------------------------------------------------------ the rules
def fastest_fall(r):
    t, y, best, end = r["t"], r["y"], (0.0, np.nan), until(r, 0.2)
    for i in np.where((t > r["flush"][0]) & (t <= end))[0]:
        j = np.searchsorted(t, t[i] + 1 - 0.01)
        if j >= len(t) or t[j] - t[i] > 1.1 or np.any((r["flush"] > t[i] - 0.05) & (r["flush"] < t[j] + 0.05)):
            continue
        a, b = np.median(y[max(0, i - 1):i + 2]), np.median(y[j - 1:j + 2])
        s = np.log(a / b) / (t[j] - t[i]) if a > 0 and b > 0 else 0.0
        best = max(best, (s, t[i]))
    return best


def returns(r, v, wide=2.4):
    """for every flush: time, rate, its error, light out, light in, level before, drop"""
    t, y, f, out = r["t"], r["y"], r["flush"], []
    for i in range(1, len(f)):
        if f[i] > r["fall"]:
            break
        a = (t > max(f[i] - wide, f[i - 1] + 2 * HOUR)) & (t < f[i] - 0.75 * HOUR)
        b = (t > f[i] + 2 * HOUR) & (t < min(f[i] + wide, f[i + 1] - HOUR if i + 1 < len(f) else np.inf))
        if a.sum() < 24 or b.sum() < 24 or max(np.diff(t[a]).max(), np.diff(t[b]).max()) > 0.25:
            continue
        level, n0 = np.median(y[a][-5:]), np.floor(f[i] - r["start"])

        def road(q, y0, x):
            z, now, j, res = y0, x[0], 0, np.empty(len(x))
            lam = q[2] if abs(q[2]) > 1e-6 else 1e-6
            while j < len(x):
                n = np.floor(now - r["start"] + 1e-9)
                e = j + np.searchsorted(x[j:], r["start"] + n + 1, side="right")
                s = np.append(x[j:e], r["start"] + n + 1) - now
                u = z - (q[0] + q[1] * (n - n0) - lam * (z - 1)) * np.expm1(-lam * s) / lam
                res[j:e], z, now, j = u[:-1], u[-1], r["start"] + n + 1, e
            return res

        miss = lambda q: np.r_[road(q, q[3], t[a]) - y[a] / level, road(q, q[4], t[b]) - y[b] / level, 0.2 * q[1] * 0.01]
        s = min((least_squares(miss, [0.0, 0.0, g, y[a][0] / level, y[b][0] / level], x_scale=[0.01, 0.003, 0.1, 0.01, 0.01],
                               bounds=([-5, -1, -5, 0, 0], [5, 1, 40, 5, 5])) for g in (PUMP[v] / 2, 1.5)), key=lambda s: s.cost)
        # neighbouring hours err together: one free reading in six
        cov = np.linalg.pinv(s.jac.T @ s.jac) * np.sum(s.fun ** 2) / max(1, a.sum() + b.sum() - 5) * 6
        L = LIGHT[v][0] + LIGHT[v][1] * max(n0, 0)
        out.append((f[i], s.x[2], np.sqrt(cov[2, 2]), L * np.exp(-level), L, level, 1 - s.x[4]))
    return np.array(out).reshape(-1, 7)


def forward(r, law, horizon, first=10, whole_way=False):
    """evening after evening. Returns the alarm, the day foretold then, and all forecasts up to it"""
    track, last, running, n, alarm = [], None, 0, first, (np.nan, np.nan)
    while True:
        now = r["start"] + n - 0.5 * HOUR
        if now > r["t"][-1] or now >= r["fall"]:
            return alarm[0], alarm[1], track
        n += 1
        parts = pieces(r, now)
        if len(parts) < 2:
            continue
        scale = np.median(parts[0][1][:6]) if law.relative else 1.0
        parts = [(t, y / scale) for t, y in parts]
        f = fit(law, parts, r["start"], ([last] if last is not None else []) + law.starts, rounds=15 if last is not None else 40)
        if f is None:
            continue
        last = f["p"]
        seen = r["flush"] < now
        drop, top = np.median(r["drop"][seen]), half(r["t"][r["t"] <= now], r["y"][r["t"] <= now])[1] / scale
        ahead = now + np.arange(0, 45, 1 / 12)
        plan = [x for x in r["flush"][seen][-1] + 4.5 * np.arange(1, 14) if x > now]
        y = follow(law, last[:, None], f["y0"][-1:], parts[-1][0][0], ahead, r["start"], plan, lambda y: np.maximum(y * (1 - drop), law.floor(last) + 1e-6))[:, 0]
        low = np.where(y < top / 2)[0]
        day = ahead[low[0]] if len(low) else np.inf
        track.append((now, day))
        running = running + 1 if day - now <= horizon else 0
        if running == 2 and np.isnan(alarm[0]):
            alarm = (now, day)
            if not whole_way:
                return alarm[0], alarm[1], track


def carried(r, p, v):
    """the fall of vessel v with the cells' numbers from elsewhere"""
    t, f = r["t"], r["flush"]
    k = (t > f[0] + 2 * HOUR) & (t < f[0] + 8 * HOUR)
    t0, y0 = np.mean(t[k]), np.median(r["y"][k])
    before = f < (r["fall"] if np.isfinite(r["fall"]) else np.inf)
    drop, plan = np.median(r["drop"][before]), list(f[before & (f > t0)])
    plan += list((plan[-1] if plan else f[0]) + 4.5 * np.arange(1, 18))
    ahead = np.arange(t0, t0 + 75, 1 / 12)
    y = follow(two_ends(v), p[:4, None], np.array([y0]), t0, ahead, r["start"], plan, lambda y: np.maximum(y * (1 - drop), p[3] + 1e-6))[:, 0]
    low = np.where(y < np.maximum.accumulate(y) / 2)[0]
    return (ahead[low[0]] if len(low) else np.inf), ahead, y


def judge(vessels, say=print):
    R = [record(t, y) for t, y in vessels]
    near = lambda x, d: bool(np.isfinite(x) and abs(x) <= d)
    out = dict(vessels=[], passed={})
    whole = [fit(two_ends(v), pieces(R[v], until(R[v], 0.25)), R[v]["start"], two_ends(v).starts) for v in (0, 1)]
    for v, r in enumerate(R):
        fast, back = fastest_fall(r), returns(r, v)
        far, close = forward(r, two_ends(v), 12.0), forward(r, any_edge(v), 7.0)
        other = carried(r, whole[1 - v]["p"], v)[0]
        own = fit(two_ends(v, True), pieces(r, until(r, 0.25)), r["start"], [np.r_[whole[v]["p"], 0.0]] + two_ends(v, True).starts)
        out["vessels"].append(dict(start=r["start"], fall=r["fall"] - r["start"], top=r["top"], flushes=(r["flush"] - r["start"]).tolist(), drops=r["drop"].tolist(),
                                   fastest=fast[0] / PUMP[v], fastest_day=fast[1] - r["start"], returns=back.tolist(), rate=float(np.median(back[:, 1])) / PUMP[v] if len(back) else np.nan,
                                   far=(far[0] - r["start"], far[1] - r["fall"]), far_track=far[2], close=(close[0] - r["start"], close[1] - r["fall"]), close_track=close[2],
                                   other=other - r["fall"], g=own["p"][4], g_error=own["error"][4], numbers=whole[v]["p"].tolist(), left=whole[v]["left"]))
    V = out["vessels"]
    fell = all(np.isfinite(x["fall"]) for x in V)
    out["passed"] = {"1": all(x["fastest"] <= 1.1 for x in V), "2": all(x["rate"] <= 1.0 for x in V),
                     "3": all(near(x["far"][1], 3) for x in V), "4": all(near(x["close"][1], 3) for x in V),
                     "5": all(near(x["other"], 5) for x in V), "6": all(near(x["g"], 0.3) for x in V)}
    if not fell:
        for k in "1345":
            out["passed"][k] = None
    if say:
        for v, x in enumerate(V):
            say(f"M{v + 1}: {len(x['flushes'])} flushes found, the first at {x['start'] + 2 * HOUR:.2f} days on the file's clock, usual drop {100 * np.median(x['drops']):.1f}%; "
                f"fall {x['fall']:.1f} days after the first light step that counts")
        show = lambda s: " and ".join(s(x) for x in V)
        verdict = lambda k: {True: "PASS", False: "FAIL", None: "cannot be judged"}[out["passed"][k]]
        say(f"1  fastest fall over the pump: {show(lambda x: f'''{x['fastest']:.2f} (from day {x['fastest_day']:.1f})''')}; at most 1.1: {verdict('1')}")
        say(f"2  middle return rate over the pump: {show(lambda x: f'''{x['rate']:.2f} ({len(x['returns'])} flushes)''')}; at most 1: {verdict('2')}")
        say(f"3  two ends, 12 days ahead: alarm on day {show(lambda x: f'''{x['far'][0]:.1f}, miss {x['far'][1]:+.1f}''')}; within 3 days: {verdict('3')}")
        say(f"4  any edge, 7 days ahead: alarm on day {show(lambda x: f'''{x['close'][0]:.1f}, miss {x['close'][1]:+.1f}''')}; within 3 days: {verdict('4')}")
        say(f"5  fall foretold from the other vessel, miss: {show(lambda x: f'''{x['other']:+.1f}''')}; within 5 days: {verdict('5')}")
        say(f"6  the cells' own ruler of light, g: {show(lambda x: f'''{x['g']:+.2f} +- {x['g_error']:.2f}''')}; within 0.3 of zero: {verdict('6')}")
        say(f"   what the two-ends law leaves over on the whole run: {show(lambda x: f'''{100 * x['left']:.2f}%''')}")
    return out


if __name__ == "__main__":
    result = judge(read(sys.argv[1]))
    if len(sys.argv) > 2:
        json.dump(result, open(sys.argv[2], "w"), indent=1, default=float)

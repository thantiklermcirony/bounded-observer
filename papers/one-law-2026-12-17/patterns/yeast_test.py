"""The judge for YEAST.md. It turns each of the seven sentences into yes or no.

Written after reading the description of the files (README) and before opening any of them. What the sentences left open
is settled here. It has been tried only on made-up yeast (`yeast_madeup.py`).

  python yeast_test.py <folder with the unzipped data>          needs numpy and scipy

WORDS
  n      density of a population at the end of a day (optical density as given, less the middle reading of wells that died)
  s      the dilution: the part of it that goes into fresh food is n / s
  x      the sample, x = n / s. On day 0 it is set by the experimenters: 0.05, 0.025, ... eleven values, each half the last
  pair   today's n and tomorrow's n, from day 1 on. Day 0 is left out, because those cells come from another culture
  TOP    the highest density that is typical: the middle value, over repeats, of the densest wells on any day
  seen   a reading counts if it is above 2% of TOP and above ten times the scatter of wells that died. Tomorrow's may be half that
  curve  ln(tomorrow's n) against ln(x): a smooth curve made of cubic pieces, not swayed by single wild readings.
         How bendy it may be (3 to 8 pieces) is chosen by leaving out one repeat in turn and foretelling it
  lasts  a dilution at which at least half of the populations started from the three largest samples are above 20% of TOP
         on the last day, and whose own curve gives back, at some density, at least what it got
  dies   a dilution whose own curve gives back less than it got at every density seen (populations there may still be on
         their way down when the experiment ends), or at which no more than 1 in 20 of those is above 20% of TOP at the end
  edge   it lies between the highest dilution that lasts, A, and the lowest that dies, B. Any in between are undecided

RULES
  1  The typical miss (middle of the absolute misses of ln n) of one curve for all dilutions, over that of a separate curve
     for each, every repeat foretold from the other seven. Passes below 1.15.
  2  One curve from dilutions up to 0.8 A only. A population can last only if some sample multiplies by s in a day, so the
     edge is the largest value of n' / x on the curve. Passes if it lies between 0.9 A and 1.1 B.
  3  Same curve. For every population at a dying dilution that reached 20% of TOP from day 1 on: start from its reading on
     day 1 and step along the curve. The day it falls below a tenth of its own highest reading has to agree within one day.
     If it has not fallen by the last day, a forecast of the last day or later counts as right. Only dilutions at which at
     least half had fallen by the last day count, for "not yet" is cheap to foretell. Passes at 75%. For comparison: the best
     single day that one could name for all of them, with hindsight.
  4  Return rates r = -ln(slope at rest), resting places and points of no return are read from one curve through all
     lasting dilutions, and so is the edge E. Mirror rate r_m of a dying dilution m: the return rate at E^2/m, as far before
     the edge as m lies beyond it. Time foretold: (2/r_m) (arctan(r_i/r_m) + arctan(r_R/r_m)). True time: steps along the
     dying dilution's OWN curve, from the resting density at i to the point of no return at R, for all lasting i and R
     where both are seen. Passes if the middle of foretold / true lies between 0.5 and 1.5.
  5  At each dilution the law of two numbers, n' = (a n + b) / (c n + 1), is fitted to all pairs with n above 20% of TOP.
     N = (a + 1)^2 / (a - b c). Passes if N > 4 with its resting place above 20% of TOP wherever populations last, if
     N < 4 wherever they die, and if among the lasting dilutions N rises at most once on the way to the edge.
  6  Trembling: `all_dilution#`, repeats that stay above 20% of TOP on all five days, ln n minus the mean of the day. Rate
     = -ln(likeness of one day to the next). Returns: the slope at rest of the curve through all lasting dilutions.
     Passes if the two are within a factor 1.5 at three quarters of the dilutions that can be judged.
  7  The shock is the day with the lowest middle density. The miss of the next day, against the curve through all lasting
     dilutions, less the usual miss of the days before the shock. It fails if the middle size of it over the four dilutions
     is more than twice the usual scatter of single populations and at least three of the four lie to one side.

NOT PREDICTIONS, but printed, because rule 1 is blunt
  pull   at equal samples, does tomorrow still depend on the dilution, that is, on how crowded yesterday was? One more term,
         b ln(s), beside the one curve. If one number crosses, b = 0. Error: the larger of two, from drawing whole
         dilution-days afresh and from leaving out one dilution at a time
  first  are the samples set by hand on day 0 like the others?
"""
import os, re, sys
import numpy as np
from scipy.optimize import brentq, least_squares

X0 = 0.05 / 2.0 ** np.arange(11)


# ---------------------------------------------------------------- reading
def number(v):
    try: return float(v)
    except ValueError: return np.nan


def table(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        rows = [[number(v) for v in re.split(r"[\s,;]+", l.strip()) if v] for l in f if l.strip()]
    w = max(map(len, rows)); return np.array([r + [np.nan] * (w - len(r)) for r in rows])


def read(folder):
    bif, every, sub, salt = {}, {}, {}, {}
    for d, _, files in os.walk(folder):
        if "__MACOSX" in d: continue
        for f in files:
            p = os.path.join(d, f); g = f.lower()
            if f.startswith("."): continue
            if m := re.fullmatch(r"dilution(\d+)_day(\d+)\.txt", g): bif.setdefault(int(m[1]), {})[int(m[2])] = table(p)
            elif m := re.fullmatch(r"all_dilution(\d+)\.txt", g): every[int(m[1])] = table(p)
            elif m := re.fullmatch(r"subset_dilution(\d+)\.txt", g): sub[int(m[1])] = table(p)
            elif m := re.fullmatch(r"day(\d+)\.txt", g): salt[int(m[1])] = table(p)
    return bif, every, sub, salt


# ---------------------------------------------------------------- smooth curves
def robust(B, y):
    """Least squares in which single wild points count for little."""
    w = np.ones(len(y))
    for _ in range(12):
        c = np.linalg.lstsq(B * w[:, None], y * w, rcond=None)[0]; e = y - B @ c
        sd = 1.4826 * np.median(np.abs(e)) + 1e-9; w = np.sqrt(np.minimum(1, 1.5 * sd / np.maximum(np.abs(e), 1e-12)))
    return c


class Curve:
    """Natural cubic spline through (u, y)."""
    def __init__(self, u, y, pieces):
        self.k = np.unique(np.quantile(u, np.linspace(0.02, 0.98, pieces + 1))); self.c = robust(self.basis(u), y); self.lo, self.hi = u.min(), u.max()

    def basis(self, u, d=0):
        k = self.k; u = np.atleast_1d(np.asarray(u, float)); one = np.ones_like(u)
        if len(k) < 3: return np.stack([one, u] if not d else [0 * one, one], 1)
        p = lambda a: np.maximum(u - a, 0) ** 3 if not d else 3 * np.maximum(u - a, 0) ** 2
        D = lambda a: (p(a) - p(k[-1])) / (k[-1] - a)
        return np.stack(([one, u] if not d else [0 * one, one]) + [D(a) - D(k[-2]) for a in k[:-2]], 1)

    def __call__(self, u): v = self.basis(u) @ self.c; return v if np.ndim(u) else float(v[0])
    def slope(self, u): v = self.basis(u, 1) @ self.c; return v if np.ndim(u) else float(v[0])


def left_out(u, y, rep, pieces):
    miss = np.full(len(u), np.nan)
    for r in np.unique(rep):
        a, b = rep != r, rep == r
        if a.sum() > pieces + 3: miss[b] = y[b] - Curve(u[a], y[a], pieces)(u[b])
    return miss


def best(u, y, rep):
    """The curve whose number of pieces foretells left-out repeats best, with those misses."""
    out = None
    for q in range(3, 9):
        if len(u) < 4 * q: break
        m = left_out(u, y, rep, q); v = np.nanmean(np.minimum(np.abs(m), 0.5))
        if out is None or v < out[0] - 1e-4: out = (v, q, m)
    if out is None: out = (0, 1, left_out(u, y, rep, 1))
    return Curve(u, y, out[1]), out[2], out[1]


def roots(curve, s, lo=None, hi=None):
    """Where a population is given back exactly what it had: curve(u) = u + ln s. Lowest first."""
    u = np.linspace(curve.lo if lo is None else lo, curve.hi if hi is None else hi, 4001); v = curve(u) - u - np.log(s)
    return [brentq(lambda z: curve(z) - z - np.log(s), u[i], u[i + 1]) for i in np.flatnonzero(np.sign(v[:-1]) * np.sign(v[1:]) < 0)]


def rest_and_back(c, s):
    """Resting place (highest steady root) and point of no return (highest unsteady root below it), as ln x, or None."""
    r = roots(c, s); st = [z for z in r if c.slope(z) < 1]
    if not st: return None, None
    un = [z for z in r if c.slope(z) >= 1 and z < max(st)]
    return max(st), (max(un) if un else None)


def rate_at(c, z): return -np.log(np.clip(c.slope(z), 0.02, 0.98))


def top_of(c):
    """The largest n' / x on the curve, where it is, and whether that is inside the range seen."""
    u = np.linspace(c.lo, c.hi, 4001); v = c(u) - u; i = int(np.argmax(v)); return float(np.exp(v[i])), float(u[i]), 0 < i < 4000


def pull(u, y, ls, block, pieces, tries=100):
    X = np.column_stack([Curve(u, y, pieces).basis(u), ls - ls.mean()]); b = robust(X, y)[-1]; rng = np.random.default_rng(1)
    g = [np.flatnonzero(block == k) for k in np.unique(block)]
    days = np.std([robust(X[i], y[i])[-1] for i in (np.concatenate([g[k] for k in rng.integers(0, len(g), len(g))]) for _ in range(tries))])
    out = np.array([robust(X[ls != v], y[ls != v])[-1] for v in np.unique(ls)]); n = len(out)
    return b, max(days, np.sqrt((n - 1) / n * ((out - out.mean()) ** 2).sum()))


# ---------------------------------------------------------------- the judge
def judge(bif, every, sub, salt, say=print):
    S = sorted(bif); days = {s: sorted(d for d in bif[s] if d >= 1) for s in S}; V, X = {}, {}
    # the order of the starting samples: the dense end is the one with more cells on day 1
    m1 = np.nanmean([np.nanmean(bif[s][days[s][0]], 0) for s in S], 0); down = m1[:5].mean() >= m1[-5:].mean()
    dense, thin = (slice(0, 3), slice(-3, None)) if down else (slice(-3, None), slice(0, 3)); x0 = 0.05 / 2.0 ** np.arange(len(m1)); x0 = x0 if down else x0[::-1]
    TOP = max(np.nanmedian(np.nanmax(bif[s][d], 1)) for s in S for d in days[s]); e = bif[S[-1]][days[S[-1]][-1]][:, thin]; e = e[np.isfinite(e)]
    died = len(e) > 0 and np.median(e) < 0.05 * TOP; blank = float(np.median(e)) if died else 0.0; sd0 = 1.4826 * float(np.median(np.abs(e - blank))) if died else 0.0
    bif, every, sub, salt = [{k: ({j: w - blank for j, w in v.items()} if isinstance(v, dict) else v - blank) for k, v in q.items()} for q in (bif, every, sub, salt)]
    TOP -= blank; seen = max(0.02 * TOP, 10 * sd0)
    say(f"dilutions {S}; days {days[S[0]][0]} to {days[S[0]][-1]}; TOP {TOP:.3g}; wells that died read {blank:.2g} +- {sd0:.2g}; seen above {seen:.3g} ({100 * seen / TOP:.1f}% of TOP)")
    if len({tuple(v) for v in days.values()}) > 1: say("   days differ between dilutions: " + ", ".join(f"{s}: {days[s]}" for s in S))
    say("   largest sample first" if down else "   largest sample last")

    P = {}
    for s in S:
        c = [[], [], [], [], []]
        for d, e in zip(days[s][:-1], days[s][1:]):
            if e != d + 1: continue
            a, b = bif[s][d], bif[s][e]; ok = np.isfinite(a) & np.isfinite(b) & (a > seen) & (b > seen / 2); i, _ = np.nonzero(ok)
            for q, v in zip(c, (np.log(a[ok] / s), np.log(b[ok]), i, a[ok], np.full(ok.sum(), 1000 * s + d))): q += list(v)
        P[s] = tuple(map(np.array, c))
    use = [s for s in S if len(P[s][0]) >= 12]; pool = lambda L: tuple(np.concatenate([P[s][j] for s in L]) for j in range(3))
    own = {s: best(*P[s][:3]) for s in use}

    fate = {}
    for s in S:
        a, b = bif[s][days[s][-1]][:, dense].ravel(), bif[s][days[s][-2]][:, dense].ravel(); up = np.nanmean(a > 0.2 * TOP); ch = np.nanmedian(a / np.maximum(b, 1e-9))
        gives = s in own and top_of(own[s][0])[0] >= s
        fate[s] = "lasts" if up >= 0.5 and gives else "dies" if up <= 0.05 or (s in own and not gives) else "undecided"
        say(f"   dilution {s:5d}: on the last day {100 * up:3.0f}% of the dense starts are above 20% of TOP, last day's change x{ch:.2f}, its own best day multiplies by {top_of(own[s][0])[0] if s in own else np.nan:.0f}: {fate[s]}")
    last, dead = [s for s in S if fate[s] == "lasts"], [s for s in S if fate[s] == "dies"]
    if not last: say("no dilution lasts: nothing can be judged"); return V, X
    A = max(last); B = min([s for s in dead if s > A], default=None); say(f"   THE EDGE lies above {A}" + (f" and below {B}" if B else ", no dying dilution in the data"))

    # 1
    cu, mi, q = best(*pool(use)); one, sep = np.nanmedian(np.abs(mi)), np.nanmedian(np.abs(np.concatenate([own[s][1] for s in use]))); V[1] = bool(one / sep < 1.15)
    say(f"\n1  one curve ({q} pieces, {len(mi)} pairs): typical miss {100 * one:.1f}%; separate curves: {100 * sep:.1f}%; ratio {one / sep:.3f}"); X["ratio"] = one / sep
    at = np.cumsum([0] + [len(P[s][0]) for s in use]); say("   middle miss of the one curve by dilution: " + ", ".join(f"{s}: {100 * np.nanmedian(mi[at[i]:at[i + 1]]):+.1f}%" for i, s in enumerate(use)))
    scatter = 1.4826 * one; u, y, _ = pool(use); b, sb = pull(u, y, np.concatenate([np.full(len(P[s][0]), np.log(s)) for s in use]), np.concatenate([P[s][4] for s in use]), q); X["pull"] = (b, sb)
    say(f"   not a prediction: pull of the dilution itself at equal samples, b = {b:+.3f} +- {sb:.3f}; a twice as crowded yesterday changes tomorrow by {100 * (2 ** b - 1):+.1f}% (+- {100 * np.log(2) * sb:.1f})")
    # 2
    safe = [s for s in last if s <= 0.8 * A and s in use]
    if safe and B:
        cs, _, qs = best(*pool(safe)); E, ue, inside = top_of(cs); V[2] = bool(0.9 * A <= E <= 1.1 * B); X["edge"] = E
        say(f"\n2  one curve from {safe} only ({qs} pieces): the best day multiplies a sample by {E:.0f}. So the edge is foretold at {E:.0f}" + ("" if inside else " (at the end of the range seen)") + f"; the data place it between {A} and {B}")
    # 3
    if safe and dead:
        good, total, when, gap = 0, 0, [], []
        for s in dead:
            D = days[s]; a = np.stack([bif[s][d] for d in D]); hits, trues = [], []
            for i in range(a.shape[1]):
                for j in range(a.shape[2]):
                    v = a[:, i, j]
                    if not np.isfinite(v).all() or v.max() < 0.2 * TOP or v[0] <= seen: continue
                    lim = 0.1 * v.max(); below = [d for d, w in zip(D, v) if w < lim and d > D[int(np.argmax(v))]]; true = below[0] if below else np.inf
                    n, d, was = v[0], D[0], v[0]
                    while n >= lim and d < D[-1] + 30: was = n; n = float(np.exp(cs(np.log(max(n, 1e-9) / s)))); d += 1
                    hits.append(abs(d - true) <= 1 if np.isfinite(true) else d >= D[-1]); trues.append((true, D[-1]))
                    if np.isfinite(true) and n < lim:            # the same moment to a fraction of a day, on a straight line in ln n
                        i1 = D.index(true); frac = lambda hi, lo: np.log(hi / lim) / np.log(hi / max(lo, 1e-3 * lim)) if hi > lim else 0.0
                        gap.append((d - 1 + frac(was, n)) - (D[i1 - 1] + frac(v[i1 - 1], v[i1])))
            fell = np.mean([np.isfinite(t) for t, _ in trues]) if trues else 0.0; counts = fell >= 0.5
            say(f"{chr(10) if s == dead[0] else ''}{'3 ' if s == dead[0] else '  '} dilution {s}: {sum(hits)} of {len(hits)} foretold within one day; {100 * fell:.0f}% had fallen by the last day" + ("" if counts else ", so it does not count"))
            if counts: good += sum(hits); total += len(hits); when += trues
        if total:
            gap = gap or [np.nan]; base = max(np.mean([(abs(g - t) <= 1) if np.isfinite(t) else g >= D1 for t, D1 in when]) for g in range(1, 12)); V[3] = bool(good / total >= 0.75)
            say(f"   all that count: {good} of {total}, {100 * good / total:.0f}%. Naming one day for all of them, with hindsight: {100 * base:.0f}%. Foretold minus true: middle {np.median(gap):+.2f} days, most between {np.percentile(gap, 10):+.2f} and {np.percentile(gap, 90):+.2f}"); X["late"] = float(np.median(gap))
    # 4
    cl, ml, ql = best(*pool([s for s in last if s in use])); El, uel, inl = top_of(cl); rest, rate, back = {}, {}, {}; X["edge_all"] = El
    for s in last:
        st, un = rest_and_back(cl, s)
        if st is not None: rest[s], rate[s] = st, rate_at(cl, st)
        if un is not None: back[s] = un
    say("\n4  from one curve through all lasting dilutions, return rates a day: " + ", ".join(f"{s}: {rate[s]:.2f}" for s in rate) + f"; edge {El:.0f}" + ("" if inl else " (at the end of the range seen)"))
    say("   resting density: " + ", ".join(f"{s}: {np.exp(rest[s]) * s:.3g}" for s in rest) + "; point of no return: " + (", ".join(f"{s}: {np.exp(back[s]) * s:.3g}" for s in back) or "none seen"))
    ratios = []
    for m in dead:
        if m not in own or m <= El: continue
        st, _ = rest_and_back(cl, El ** 2 / m)
        if st is None: say(f"   dilution {m}: no resting place at its mirror, {El ** 2 / m:.0f}"); continue
        rm = rate_at(cl, st); c = own[m][0]; line = []
        for i in rest:
            for R in back:
                n, floor, t = np.exp(rest[i]) * i, np.exp(back[R]) * R, 0.0
                while n > floor and t < 60:
                    w = float(np.exp(c(np.log(n / m))))
                    if w >= n: t = np.inf; break
                    if w <= floor: t += np.log(n / floor) / np.log(n / w); n = w; break
                    n, t = w, t + 1
                if n <= floor and 0 < t < 60: f = 2 / rm * (np.arctan(rate[i] / rm) + np.arctan(rate[R] / rm)); ratios.append(f / t); line.append((i, R, f, t))
        say(f"   dilution {m}: mirror rate {rm:.2f} at {El ** 2 / m:.0f}; " + ("; ".join(f"{i}->{R}: foretold {f:.1f}, true {t:.1f} days" for i, R, f, t in line[:6]) if line else "no passage could be timed") + (" ..." if len(line) > 6 else ""))
    if ratios: mid = float(np.median(ratios)); V[4] = bool(0.5 <= mid <= 1.5); X["window"] = mid; say(f"   foretold over true, middle of {len(ratios)}: {mid:.2f} (from {min(ratios):.2f} to {max(ratios):.2f})")
    # 5
    Ns = {}
    for s in S:
        if s not in use: continue
        u, y, _, n, _ = P[s]; k = n > 0.2 * TOP
        if k.sum() < 10: continue
        z, yy = n[k] / TOP, y[k] - np.log(TOP); bestf = None
        for a0, b0, c0 in ((2, .1, 1), (5, 0, 5), (1, 0, .5), (.5, .1, 0), (10, -1, 10), (3, -.5, 2)):
            f = lambda p: np.log(np.maximum((p[0] * z + p[1]) / np.maximum(p[2] * z + 1, 1e-6), 1e-6)) - yy
            r = least_squares(f, (a0, b0, c0), loss="soft_l1", f_scale=0.1, max_nfev=2000)
            if bestf is None or r.cost < bestf.cost: bestf = r
        a, b, c = bestf.x; det = a - b * c; N = (a + 1) ** 2 / det if det > 0 else np.nan; where = np.nan
        if det > 0 and N >= 4 and abs(c) > 1e-9:
            rr = np.roots([c, 1 - a, -b]).real; sl = [det / (c * q + 1) ** 2 for q in rr]; where = float(rr[int(np.argmin(np.abs(sl)))])
        elif det > 0 and N >= 4: where = b / (1 - a) if a < 1 else np.inf
        Ns[s] = (N, where)
    say("\n5  " + "; ".join(f"{s} ({fate[s]}): N {Ns[s][0]:.2f}" + (f", rests at {100 * Ns[s][1]:.0f}% of TOP" if np.isfinite(Ns[s][1]) else "") for s in Ns)); X["N"] = Ns
    ok = all(Ns[s][0] > 4 and Ns[s][1] > 0.2 for s in last if s in Ns) and all(Ns[s][0] < 4 for s in dead if s in Ns); seq = [Ns[s][0] for s in last if s in Ns]
    up = sum(b > a for a, b in zip(seq, seq[1:])); V[5] = bool(ok and up <= 1 and len(seq) >= 2); say(f"   right side everywhere: {ok}; steps the wrong way: {up}")
    # 6
    def tremble(a):
        a = a[np.isfinite(a).all(1)]; k = (a > 0.2 * TOP).all(1)
        if k.sum() < 8: return None, k
        a = np.log(a[k]); a = a - a.mean(0); c = [(a[:, j:] * a[:, :a.shape[1] - j]).mean() for j in range(4)]
        return (-np.log(np.clip(c[1] / c[0], 0.02, 0.98)), np.sqrt(c[0]), [v / c[0] for v in c[1:]]), k
    agree = []
    for s in sorted(every):
        t, k = tremble(every[s]); st, _ = rest_and_back(cl, s); head = f"{chr(10) if s == min(every) else ''}{'6 ' if s == min(every) else '  '} dilution {s}: {k.sum()} of {len(k)} repeats stay up"
        if t is None or st is None: say(head + ("" if st is not None else "; the curve has no resting place here") + ": not judged"); continue
        ret = rate_at(cl, st); agree.append(1 / 1.5 <= t[0] / ret <= 1.5); ts, ks = tremble(sub[s]) if s in sub else (None, [])
        say(head + f", trembling {100 * t[1]:.1f}%, likeness " + " ".join(f"{v:+.2f}" for v in t[2]) + f"; rate from trembling {t[0]:.2f}, from returns {ret:.2f}" + ("  agree" if agree[-1] else "") + (f" (the authors' subset, {ks.sum()} repeats: {ts[0]:.2f})" if ts else ""))
    if agree: V[6] = bool(np.mean(agree) >= 0.75); say(f"   agree at {sum(agree)} of {len(agree)}")
    # 7
    if salt and any(v.shape[1] != 4 for v in salt.values()): say("\n7  the salt files are not laid out as described: " + str({d: v.shape for d, v in salt.items()}))
    elif salt:
        D = sorted(salt); a = np.stack([salt[d] for d in D]); f = np.array([250, 500, 750, 825.]); mid = [np.nanmedian(v) for v in a]; h = int(np.argmin(mid))
        mis = lambda i: np.nanmean(np.where((a[i] > seen) & (a[i + 1] > seen / 2), np.log(np.maximum(a[i + 1], 1e-9)) - cl(np.log(np.maximum(a[i], seen) / f).ravel()).reshape(a[i].shape), np.nan), 0)
        say(f"\n7  days {D}; middle density by day: " + ", ".join(f"{d}: {m:.2f}" for d, m in zip(D, mid)) + f"; the shock shows on day {D[h]}")
        if h + 1 < len(D):
            before = np.nanmean([mis(i) for i in range(h - 1)], 0) if h >= 2 else np.zeros(4); after = mis(h) - before; size = np.nanmedian(np.abs(after)); side = max((after > 0).sum(), (after < 0).sum())
            V[7] = bool(not (size > 2 * scatter and side >= 3)); X["salt"] = after
            say("   usual miss before the shock: " + ", ".join(f"{int(s)}: {100 * b:+.0f}%" for s, b in zip(f, before)) + "; first day back, less that: " + ", ".join(f"{int(s)}: {100 * b:+.0f}%" for s, b in zip(f, after)) + f"; usual scatter {100 * scatter:.0f}%")
            say(f"   middle size {100 * size:.0f}%, {side} of 4 to one side")
    # not a prediction: is the first day like the others?
    e = []
    for s in last:
        a = bif[s][days[s][0]]; u = np.log(x0); k = (u > cl.lo) & (u < cl.hi)
        if days[s][0] == 1 and k.any(): e.append(np.nanmean(np.where(a[:, k] > seen, np.log(np.maximum(a[:, k], 1e-9)), np.nan), 0) - cl(u[k]))
    if e: say("\nNot a prediction. The first day, from the samples set by hand, against the curve of the later days: " + ", ".join(f"{100 * v:+.0f}%" for v in np.nanmean(e, 0)))
    say("\n" + "   ".join(f"{i} {'PASSED' if V[i] else 'FAILED'}" if i in V else f"{i} not tested" for i in range(1, 8)))
    return V, X


if __name__ == "__main__": judge(*read(sys.argv[1]))

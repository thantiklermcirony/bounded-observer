# The blind test of PREDICTIONS.md.
#
# Seven predictions were written down before four public data files were opened. This program turns each sentence into yes
# or no. It was written, tried on known data and locked on 16 December 2026, while none of the four files was on this
# computer. The method is past.py, untouched.
#
# What the sentences left open is settled here, beforehand:
#   *  "Depends on" counts a change either way.
#   *  "Worth" is the number that slip() in past.py returns, as the page says. The worths of Torino quoted on the page came
#      from an older script that divided by a larger noise. That stricter number is printed as well, and where it would
#      change a verdict the verdict says so.
#   *  "Changes between jobs large enough to read a slip from": when a slip is allowed, the loudest third of the jobs minus
#      the quietest third is explained better than by read-out alone, by 40 or more. The same line as for the memory.
#   *  "Agree within their ranges": over 400 fresh draws of the jobs the middle 95% of the gap between the two roads holds 0.
#   *  What cannot be tested counts neither as passed nor as failed.
#
# Data: blind_runs.json, made by blind_read.py (public counts, CC BY 4.0, source named inside). Needs numpy, scipy.
# Run:  python blind_test.py
import json, os, sys, zlib, base64
import numpy as np
from past import load, Qubit, slip, wiped, who_came_before, W, G, HERE
from two_roads import GRID, PUSH, ONE, within, best_within

LINE, DRAWS = 40, 400
WORST = (5, 151, 115, 111, 130)                                # Pittsburgh's five worst, from the published tables
MAY = {("Brisbane, February", 24), ("Brisbane, March", 67), ("Brisbane, March", 81)}


def between(q, jobs, runs):
    "road 1: the slip that best explains the loudest third of the jobs minus the quietest third, and what it is worth"
    m = q.mean[jobs]
    contrast = np.linalg.lstsq(np.stack([ONE, G], 1), m.T, rcond=None)[0][1]
    order, n = np.argsort(contrast), len(jobs) // 3
    low, high = m[order[:n]].mean(0), m[order[-n:]].mean(0)
    y = low - high
    err = np.sqrt((low * (1 - low) + high * (1 - high)) / (n * runs * q.count[jobs].mean(0)))

    def miss(weight, *shape):
        a = np.stack([ONE, G, *shape], 1) / weight[:, None]
        return ((y / weight - a @ np.linalg.lstsq(a, y / weight, rcond=None)[0]) ** 2).sum()
    best = GRID[int(np.argmin([miss(ONE, s) for s in PUSH]))]   # every setting counts alike, as in two_roads.py
    return best, miss(err) - min(miss(err, s) for s in PUSH)


def facts(name, q, runs, rng, roads=False):
    "everything the predictions speak of, for one qubit"
    t = [q.fit([q.contrast * (1 - 2 * q.ideal)[q.c] * q.back(l)]) for l in (1, -1)]
    s = slip(q)
    noise = max(1.0, q.handed_on((1, 2), s[0])[3])
    f = dict(qubit=name, before=t[0][0][0] / t[0][1][0], after=t[1][0][0] / t[1][1][0], slip=s[0], slip_low=s[1], slip_high=s[2],
             worth=s[3], strict=s[3] * noise / ((q.rest / q.err) ** 2).mean())
    if q.J > 2:
        w = [W(v) for v in wiped(q)]
        boot = np.array([[W(v) for v in wiped(q, rng.integers(0, q.J, q.J))] for _ in range(300)])
        f.update(W=w[0], W_wiped=w[1], W_err=boot[:, 0].std(), W_wiped_err=boot[:, 1].std(), share=1 - w[1] / w[0], share_err=(boot[:, 1] / boot[:, 0]).std())
    if roads:
        every, sums = np.arange(q.J), within(q)
        f["jobs_slip"], f["jobs_worth"] = between(q, every, runs)
        draws = [rng.integers(0, q.J, q.J) for _ in range(DRAWS)]
        a = np.array([between(q, d, runs)[0] for d in draws])
        b = np.array([best_within(sums, d) for d in draws])
        f["memory_slip"] = best_within(sums, every)
        for key, v in (("jobs_range", a), ("memory_range", b), ("gap_range", b - a)):
            f[key] = [float(x) for x in np.percentile(v, [2.5, 97.5])]
    return {k: v if isinstance(v, (list, int)) else float(v) for k, v in f.items()}


def garnet(job, known):
    "left-over 1 and worth, in the one job and in the twelve known ones"
    rows = []
    for name, one, many in zip(known[0], job, known[1]):
        (b1, e1), (b2, e2) = (tuple(v[0, 0] for v in q.handed_on(range(1, 7), -0.70)[:2]) for q in (one, many))
        rows.append(dict(qubit=int(name), worth=float(slip(one)[3]), left_over=float(b1), twelve=float(b2), apart=float((b1 - b2) / np.hypot(e1, e2))))
    return rows


def judge(ibm, gar, worst=WORST, may=MAY, first="Pittsburgh"):
    "the seven verdicts: True, False, or None where the prediction could not be tested. Twice: with worth, and with the stricter number"
    out = []
    for key in ("worth", "strict"):
        v = {}
        v[1] = all(sum(abs(f["before"]) > 5 for f in fs) >= 8 for fs in ibm.values()) and all(abs(f["after"]) <= 4 for fs in ibm.values() for f in fs)
        a = [f for f in ibm[first] if f["qubit"] in worst]
        b = [f for f in ibm[first] if f["qubit"] not in worst]
        on = [f for f in ibm[first] if f[key] >= LINE]
        v[2] = sum(f[key] >= LINE for f in a) >= 3 and sum(f[key] >= LINE for f in b) <= 1
        both = [f for f in on if f["jobs_worth"] >= LINE]
        v[3] = all(f["gap_range"][0] <= 0 <= f["gap_range"][1] for f in both) if both else None
        v[4] = sum(f["share"] >= 0.25 for f in a) >= 2
        hit = {(s, f["qubit"]) for s, fs in ibm.items() if s != first for f in fs if f[key] >= LINE}
        v[5] = len(hit) <= 2 and hit <= may
        v[6] = all(r["worth"] < LINE and abs(r["apart"]) <= 4 for r in gar) if gar else None
        v[7] = all(f["slip"] < 0 for f in on) if on else None
        out.append(v)
    return out


def unpack(m):
    shape = m["jobs"], m["circuits"], len(m["qubits"])
    raw = lambda key, kind: np.frombuffer(zlib.decompress(base64.b64decode(m[key])), kind).reshape(shape)
    c, z = raw("setting", "uint8").astype(int), raw("zeros", "<u2") / m["runs_per_circuit"]
    return m["qubits"], [Qubit(c[:, :, i], z[:, :, i], m["runs_per_circuit"]) for i in range(shape[2])], m["runs_per_circuit"]


def show(ibm, gar):
    for s, fs in ibm.items():
        print("\n%s\nqubit  run before  run after   worth (strict)   slip per pulse         W         past wiped        written by the past" % s)
        for f in fs:
            print("%5d   %6.1f      %5.1f    %6.0f (%.0f)     %5.2f (%.2f to %.2f)   %+.2e   %+.2e (%.1e)   %4.0f%% (+-%.0f)" % (
                f["qubit"], f["before"], f["after"], f["worth"], f["strict"], f["slip"], f["slip_low"], f["slip_high"], f["W"], f["W_wiped"], f["W_wiped_err"], 100 * f["share"], 100 * f["share_err"]))
            if f["worth"] >= LINE and "jobs_worth" in f:
                print("        two roads: memory %.2f (%.2f to %.2f), changes between jobs %.2f (%.2f to %.2f), worth %.0f, gap %+.2f to %+.2f" % (
                    f["memory_slip"], *f["memory_range"], f["jobs_slip"], *f["jobs_range"], f["jobs_worth"], *f["gap_range"]))
    if gar:
        print("\nGarnet, the missing job\nqubit  worth   left-over 1   in the twelve others   apart (s.e.)")
        for r in gar:
            print("%5d  %5.0f   %8.2f%%      %8.2f%%            %5.1f" % (r["qubit"], r["worth"], 100 * r["left_over"], 100 * r["twelve"], r["apart"]))


WORDS = {1: "runs remember", 2: "the same switch on another machine", 3: "two roads to one number", 4: "the past writes part of the failure",
         5: "no switch where nothing fails", 6: "Garnet stays plain", 7: "downwards again"}


def say(v, strict):
    word = {True: "PASSED", False: "FAILED", None: "could not be tested"}
    print()
    for k in v:
        print("%d  %-38s %s%s" % (k, WORDS[k], word[v[k]], "" if v[k] == strict[k] else "   (by the stricter number: %s)" % word[strict[k]]))


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    sets = {m["set"]: m for m in json.load(open(os.path.join(HERE, "blind_runs.json")))["machines"]}
    ibm = {}
    for s in ("Pittsburgh", "Brisbane, February", "Brisbane, March"):
        names, qs, runs = unpack(sets[s])
        print("%s: %d jobs of %d circuits, %d runs of each. The numbers alone name the circuit before for %d of %d places (luck: 1). For information only." % (
            s, qs[0].J, qs[0].K, runs, who_came_before(qs)[0], qs[0].K))
        ibm[s] = [facts(n, q, runs, rng, roads=s == "Pittsburgh") for n, q in zip(names, qs)]
    names, job, _ = unpack(sets["Garnet, missing job"])
    old, runs, c, z = load("IQM Garnet")
    assert names == old
    gar = garnet(job, (old, [Qubit(c[:, :, i], z[:, :, i], runs) for i in range(len(old))]))
    show(ibm, gar)
    v = judge(ibm, gar)
    say(*v)
    json.dump(dict(verdicts=[{str(k): x for k, x in d.items()} for d in v], ibm=ibm, garnet=gar), open(os.path.join(HERE, "blind_results.json"), "w"), indent=0)

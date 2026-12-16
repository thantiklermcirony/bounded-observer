"""A hidden switch on one of IBM's quantum computers.

Puzzle.  On the Torino machine five of ten qubits fail the size test badly (W far from zero).
Idea.    A non-zero W needs a hidden record that both halves of the run read (Lean: `shared_secret_shows`).
         If a few runs out of a hundred go wrong from start to finish, the failure must grow when contrast
         falls, the change in the table must have one definite shape, and that shape must give the change in W.
         If two qubits share the record, it should sit where both can reach.
Data.    40 jobs, measured on one machine in September 2025 (Zenodo 17223687, CC BY 4.0, Rybotycki, Bialecki,
         Batle, Tworzydlo, Bednorz). `torino_jobs.json` holds a summary of the raw files made for this test:
         W and contrast for each job, the average table of the 13 quietest and 13 loudest jobs, and how strongly
         each pair goes wrong together. Wiring and read-out errors are from IBM's public snapshot of February 2025.

Run:  python torino_switch.py        (needs numpy)
"""
import json, os
import numpy as np
from qubit_tail import B, F, H, det, slope, turn

rng = np.random.default_rng(0)


def run(shift=(0., 0., 0., 0.), decay=0., rest=0., steps=12):
    """Four smooth pulses on a qubit whose frequency is off by `shift` radians in each pulse and by `rest`
    radians in each pause between pulses, and which falls back towards 0 by `decay` in each pulse."""
    t = (np.arange(steps) + .5) / steps; shape = 1 - np.cos(2 * np.pi * t); shape /= shape.sum()
    spin = lambda v, a: (v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a), v[2])
    v = (0 * B, 0 * B, 0 * B + 1.)
    for n, (pulse, off) in enumerate(zip((0 * B, -B, -F, 0 * B), shift)):
        for k in range(steps):
            v = spin(turn(spin(v, off / steps / 2), H * shape[k] * np.exp(1j * pulse) + 1e-15), off / steps / 2)
            e = np.exp(-decay / steps); v = (v[0] * e ** .5, v[1] * e ** .5, 1 - (1 - v[2]) * e)
        if n < 3: v = spin(v, rest)
    return (1 + v[2]) / 2


GOOD = run()
READOUT = np.stack([np.ones(20), GOOD.ravel()], 1)                    # a new read-out floor and contrast
GRID = np.r_[np.linspace(-2, -.05, 79), np.linspace(.05, 2, 79)]
CAUSES = {"frequency off, whole run": lambda g: run((g,) * 4), "frequency off, first half": lambda g: run((g, g, 0, 0)),
          "frequency off, second half": lambda g: run((0, 0, g, g)), "frequency off, then fading": lambda g: run((g, g / 2, g / 4, g / 8)),
          "off either way": lambda g: (run((g,) * 4) + run((-g,) * 4)) / 2, "fast fall to 0, whole run": lambda g: run(decay=2 * abs(g))}


def beyond_readout(change):
    return change.ravel() - READOUT @ np.linalg.lstsq(READOUT, change.ravel(), rcond=None)[0]


def fit(change, guesses, hide=np.eye(20)):
    """Best mix of read-out change and extra bad runs: typical miss, setting, share of bad runs, fitted change."""
    best = (np.inf,)
    for g, bad in zip(GRID, guesses):
        a = np.column_stack([READOUT, (bad - GOOD).ravel()]); c = np.linalg.lstsq(hide @ a, hide @ change.ravel(), rcond=None)[0]
        m = np.sqrt(np.mean((hide @ (change.ravel() - a @ c)) ** 2))
        if m < best[0]: best = (m, g, c[2], (a @ c).reshape(4, 5))
    return best


if __name__ == "__main__":
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "torino_jobs.json"), encoding="utf-8")); pairs = d["pairs"]; d = d["qubits"]
    guesses = {k: [f(g) for g in GRID] for k, f in CAUSES.items()}
    print("1. DOES THE FAILURE GROW WHEN CONTRAST FALLS?  (W in units of 0.00001, 40 jobs)")
    print("   qubit  mean W   quietest and loudest job    link W-contrast   as good after sliding one list along the other")
    for q in d:
        w, c = 1e5 * np.array(q["W_by_job"]), np.array(q["contrast_by_job"]); r = np.corrcoef(w, c)[0, 1]
        slid = sum(np.corrcoef(np.roll(w, k), c)[0, 1] >= r for k in range(1, 40)); q["mean"] = w.mean()
        q["quiet"], q["loud"] = np.array(q["quiet_table"]), np.array(q["loud_table"]); q["change"] = q["loud"] - q["quiet"]
        print("   %4d   %5.0f      %5.0f and %5.0f             %5.2f            %2d of 39" % (q["qubit"], w.mean(), w[c.argmax()], w[c.argmin()], r, slid))
    bad = [q for q in d if q["mean"] < -90]

    print("\n2. JOBS IT NEVER SAW.  Rule learned on 20 jobs, share of the change in W explained in the other 20")
    for q in bad:
        w, c = np.array(q["W_by_job"]), np.array(q["contrast_by_job"]); o = []
        for a, b in ((slice(0, 20), slice(20, 40)), (slice(20, 40), slice(0, 20))):
            o.append(100 * (1 - ((w[b] - np.polyval(np.polyfit(c[a], w[a], 1), c[b])) ** 2).sum() / ((w[b] - w[a].mean()) ** 2).sum()))
        print("   %4d   %3.0f%% and %3.0f%%" % (q["qubit"], *o))

    for q in d: s = beyond_readout(q["change"]); q["shape"] = s / np.linalg.norm(s)
    common = np.mean([q["shape"] for q in bad], 0); common /= np.linalg.norm(common)
    print("\n3. ONE SHAPE?  Likeness of each qubit's loud-minus-quiet change to the common one (1 = the same)")
    print("   failing qubits", [round(float(q["shape"] @ common), 2) for q in bad], "  steady qubits", [round(float(q["shape"] @ common), 2) for q in d if q not in bad])

    print("\n4. WHICH CAUSE HAS THAT SHAPE?  Typical miss per entry of the table (counting noise is about 0.0005)")
    print("   %-28s" % "cause", "  ".join("%6d" % q["qubit"] for q in bad)); print("   %-28s" % "read-out only", "  ".join("%.4f" % np.sqrt(np.mean(beyond_readout(q["change"]) ** 2)) for q in bad))
    for k in CAUSES: print("   %-28s" % k, "  ".join("%.4f" % fit(q["change"], guesses[k])[0] for q in bad))
    flat = np.eye(20) - READOUT @ np.linalg.pinv(READOUT); family = np.array([beyond_readout(x - GOOD) for x in guesses["frequency off, whole run"]]); family /= np.linalg.norm(family, axis=1)[:, None]
    z = rng.standard_normal((20000, 20)) @ flat; z /= np.linalg.norm(z, axis=1)[:, None]
    print("   whole-run likeness to the common shape %.3f; the same family against 20,000 made-up shapes reaches %.2f at most" % ((family @ common).max(), (z @ family.T).max()))

    print("\n5. THE CHANGE IN W, PREDICTED BLIND.  The part of the table that carries W is hidden from the fit (units of 0.00001)")
    print("   qubit   measured       whole-run shift (radians per pulse, extra bad runs)   read-out only   typical rival")
    P, M = [], []
    for q in bad:
        s = slope((q["quiet"] + q["loud"]) / 2).ravel(); u = s / np.linalg.norm(s); hide = np.eye(20) - np.outer(u, u); v = slope(q["quiet"])
        gives = lambda f: 1e5 * (det(q["quiet"] + f) - det(q["quiet"])); m = 1e5 * (det(q["loud"]) - det(q["quiet"]))
        err = 1e5 * np.sqrt((v ** 2 * (q["quiet"] * (1 - q["quiet"]) + q["loud"] * (1 - q["loud"]))).sum() / 1.3e6)
        o = {k: fit(q["change"], guesses[k], hide) for k in CAUSES}; w = o["frequency off, whole run"]; q["shift"] = w[1]
        ro = (READOUT @ np.linalg.lstsq(hide @ READOUT, hide @ q["change"].ravel(), rcond=None)[0]).reshape(4, 5); P.append(gives(w[3])); M.append(m)
        print("   %4d   %5.0f +- %2.0f     %5.0f   (%.2f, %.1f%%)                                  %5.0f           %5.0f" % (q["qubit"], m, err, P[-1], w[1], 100 * w[2], gives(ro), np.median([gives(x[3]) for k, x in o.items() if k != "frequency off, whole run"])))
    print("   link between measured and predicted %.2f, typical miss %.0f" % (np.corrcoef(P, M)[0, 1], np.sqrt(np.mean((np.array(P) - np.array(M)) ** 2))))

    print("\n6. WHAT A SHORT REST BETWEEN PULSES SHOULD DO.  The part of W due to 3% bad runs, with a rest of half a pulse, against no rest")
    for q in bad: f = lambda r: det(.97 * GOOD + .03 * run((q["shift"],) * 4, rest=r * q["shift"])); print("   %4d   grows %.1f times" % (q["qubit"], f(.5) / f(0)))
    print("   A tail that fades in 8 ns would shrink about 8 times. Long rests do not separate the two: the shift then swings round.")

    near = {q["qubit"]: set(q["neighbours"]) for q in d}; pairs.sort(key=lambda p: -abs(p[2]))
    print("\n7. WHO GOES WRONG TOGETHER?  Strength, in standard errors, with which two qubits show their own bad pattern in the same runs")
    print("   strongest of 45 pairs:", ", ".join("%d and %d: %.1f" % tuple(p) for p in pairs[:3]))
    print("   pairs wired to a common neighbour:", ", ".join("%d and %d, through %s" % (a, b, sorted(near[a] & near[b])) for a, b, _ in pairs if near[a] & near[b]), "| pairs wired to each other:", sum(b in near[a] for a, b, _ in pairs))

    print("\n8. IBM'S OWN READ-OUT ERROR, SEVEN MONTHS EARLIER")
    print("   failing qubits", [q["readout_error_feb_2025"] for q in bad], "| steady qubits", [q["readout_error_feb_2025"] for q in d if q not in bad], "| chance of so clean a split: 1 in 252")

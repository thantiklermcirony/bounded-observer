"""Checks for THE_CLOSED_LAW.md. Run: python check_closed.py (needs numpy)."""
import itertools
import numpy as np

rng = np.random.default_rng(12)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def rule3(W, items):
    tot = 0
    for p in itertools.permutations(range(len(items))):
        seen, term, n = set(), 1, 0
        for s in range(len(p)):
            c = []
            while s not in seen: seen.add(s); c.append(items[s]); s = p[s]
            if c: term = term * W(c); n += 1
        tot += (-1) ** (len(p) - n) * term
    return tot


# 1. A classical record (commuting two-valued readings on three alternatives) obeys rules 1 to 3.
signs = [np.diag(s).astype(float) for s in itertools.product((1, -1), repeat=3)]
W = lambda c: np.trace(np.linalg.multi_dot([np.eye(3), np.eye(3)] + list(c)))
G = np.array([[W([a, b]) for b in signs] for a in signs])
worst = max(abs(rule3(W, [signs[i] for i in rng.integers(0, 8, 4)])) for _ in range(50))
sym = max(abs(W([a, b]) - W([b, a])) for a in signs for b in signs)
report("rules 1 to 3 allow a classical world", worst < 1e-12 and sym == 0 and np.linalg.eigvalsh(G).min() > -1e-12, "so quantum nature needs a further rule")

# 2. Twins exclude it: a definite classical pair has definite parts; a definite quantum pair need not.
cl = max(min(1 - m.max() for m in (p.sum(1), p.sum(0))) for p in (np.eye(9)[k].reshape(3, 3) for k in range(9)))
psi = np.eye(2).ravel() / np.sqrt(2); part = np.linalg.eigvalsh(np.outer(psi, psi).reshape(2, 2, 2, 2).trace(axis1=1, axis2=3))
report("the twin rule excludes it", cl == 0 and np.allclose(part, .5), "uncertain part of a definite whole: impossible classically, present for quantum twins")

# 3. A boost breaks rule 2 if going back is assumed to undo going out. See check_echoes.py for the resolution.
rows = []
for eta in (0.0, 0.1, 1.0):
    w = lambda k: 2 * np.cosh(k * eta / 2); M = np.array([[w(j - i) for j in range(4)] for i in range(4)])
    rows.append((eta, w(1), np.linalg.eigvalsh(M).min()))
turn = np.linalg.eigvalsh(np.array([[2 * np.cos((j - i) * .5) for j in range(4)] for i in range(4)])).min()
report("boosts break rule 2 if going back must undo", abs(rows[0][2]) < 1e-9 and rows[1][2] < -1e-3 and rows[2][2] < -1 and turn > -1e-9,
       "; ".join(f"rapidity {e}: loop value {v:.3f} (limit 2), least chance {m:.3f}" for e, v, m in rows) + f"; turns stay at {abs(turn):.0e}")

"""Let the theorems settle, with no number of dimensions chosen.

A dot is a theorem, a definition or a type. A link: one uses the other. Every link pulls like a spring; every two dots push.
    E(x) = 1/2 sum_links |x_i - x_j|^2  +  sum_pairs f(|x_i - x_j|^2)          f falls and is convex, e.g. f(s) = -1/2 log s
Told by the table of products X = x x^T, this is linear + convex. So if the number of dimensions is free, all distances at rest
are unique. Certificate: S = L - (push table) has no negative eigenvalue; then no further dimension would lower the energy.
"""
import os, re, sys, pickle, collections
os.environ.setdefault("OPENBLAS_NUM_THREADS", "8")
import numpy as np

P = "InsideKernel."
# what Lean writes by itself is folded into the thing that it belongs to
AUTO = re.compile(r"\.(eq_\d+|eq_def|injEq|inj|sizeOf_spec|noConfusion|noConfusionType|casesOn|recOn|brecOn|below|ctorIdx|toCtorIdx|ext|ext_iff|match_\d+|proof_\d+)$")


def read(path, col=4):
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")]
    kind, mod, uses = {}, {}, {}
    for r in rows:
        r += [""] * (6 - len(r))
        kind[r[0]], mod[r[0]] = r[1], r[2].replace(P, "")
        uses[r[0]] = [u for u in r[col].split(",") if u and u != r[0]]

    def owner(n):
        while n not in kind or kind[n] in ("rec", "ctor", "other") or AUTO.search(n):
            if "." not in n: return None
            n = n.rsplit(".", 1)[0]
            if n in kind and kind[n] not in ("rec", "ctor", "other") and not AUTO.search(n): return n
            if n.count(".") < 2: return None
        return n
    G = {n: {owner(u) for u in uses[n]} - {None, n} for n in kind if kind[n] in ("theorem", "def", "type") and not AUTO.search(n)}
    return {n: {u for u in G[n] if u in G} for n in G}, kind, mod


def body(G, names):
    """The largest connected piece, and the others."""
    und = {n: set() for n in names}
    for n in names:
        for u in G[n]:
            if u in und: und[n].add(u); und[u].add(n)
    seen, comp = set(), []
    for n in sorted(names):
        if n in seen: continue
        st, c = [n], set()
        while st:
            x = st.pop()
            if x in c: continue
            c.add(x); st += und[x] - c
        seen |= c; comp.append(sorted(c))
    comp.sort(key=len, reverse=True)
    return comp, und


def table(nodes, und):
    ix = {n: i for i, n in enumerate(nodes)}
    A = np.zeros((len(nodes),) * 2)
    for n in nodes:
        for u in und[n]:
            if u in ix: A[ix[n], ix[u]] = A[ix[u], ix[n]] = 1
    return A


def lap(W): return np.diag(W.sum(1)) - W


PUSH = {  # f(s), f'(s), s = distance squared
    "log": (lambda s: -0.5 * np.log(s), lambda s: -0.5 / s),
    "1/r": (lambda s: s ** -0.5, lambda s: -0.5 * s ** -1.5),
    "-r": (lambda s: -s ** 0.5, lambda s: -0.5 * s ** -0.5),
}


def dist2(x):
    q = (x * x).sum(1)
    s = q[:, None] + q[None] - 2 * x @ x.T
    np.fill_diagonal(s, 1.0)
    return np.maximum(s, 1e-12)


def settle(A, D, push="log", steps=1500, seed=0, start=None, tol=1e-9):
    n = len(A); L = lap(A); f, df = PUSH[push]
    inv = np.linalg.inv(L + np.ones((n, n)) / n) - np.ones((n, n)) / n
    k = 1.0 / n  # push strength; for log it only sets the size
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, D)) if start is None else start.copy()
    x -= x.mean(0)
    i, j = np.where(np.triu(A)); one = n * f(1.0)
    def energy(x, s): return 0.5 * s[i, j].sum() + k * 0.5 * (f(s).sum() - one)  # the diagonal of s is 1
    s = dist2(x); e = energy(x, s); eta = 0.5
    for it in range(steps):
        W = -2 * k * df(s); np.fill_diagonal(W, 0)
        goal = inv @ (W.sum(1)[:, None] * x - W @ x)
        while True:
            y = x + eta * (goal - x); sy = dist2(y); ey = energy(y, sy)
            if ey <= e or eta < 1e-6: break
            eta *= 0.5
        done = e - ey < tol * abs(e)
        x, s, e = y, sy, ey; eta = min(1.9, eta * 1.2)
        if done and it > 50: break
    W = -2 * k * df(s); np.fill_diagonal(W, 0)
    S = L - lap(W)
    return x, e, S, it


def wanted(x):
    """Share of the spread in each direction, largest first."""
    v = np.linalg.eigvalsh(x.T @ x)[::-1]
    return v / v.sum()


def eff(p): return 1 / (p ** 2).sum()


def rewire(A, rng, rounds=20):
    """Same number of links at each dot, otherwise at random."""
    i, j = np.where(np.triu(A)); E = [list(e) for e in zip(i, j)]; B = A.copy(); m = len(E)
    for _ in range(rounds * m):
        a, b = rng.integers(m, size=2)
        (p, q), (r, t) = E[a], E[b]
        if rng.random() < .5: r, t = t, r
        if len({p, q, r, t}) < 4 or B[p, t] or B[r, q]: continue
        B[p, q] = B[q, p] = B[r, t] = B[t, r] = 0; B[p, t] = B[t, p] = B[r, q] = B[q, r] = 1
        E[a], E[b] = [p, t], [r, q]
    return B


def biggest(A):
    n = len(A); seen = np.zeros(n, bool); best = []
    for s in range(n):
        if seen[s]: continue
        st, c = [s], []
        seen[s] = True
        while st:
            a = st.pop(); c.append(a)
            for b in np.where(A[a] > 0)[0]:
                if not seen[b]: seen[b] = True; st.append(b)
        if len(c) > len(best): best = c
    c = np.array(sorted(best)); return A[np.ix_(c, c)]


def returns(A, times):
    """Chance that a wanderer who waits half of the time is back where they began, averaged over all starts."""
    d = A.sum(1); M = A / np.sqrt(d[:, None] * d[None]); v = np.linalg.eigvalsh((M + np.eye(len(A))) / 2)
    return np.array([(np.clip(v, 0, 1) ** t).mean() - 1 / len(A) for t in times])


def ladder(A, dims, seed=1, push="log"):
    """Settle in one dimension more and more, each time from where it stood, with a little shake."""
    rng = np.random.default_rng(seed); out = {}; x = None
    for D in dims:
        if x is not None: x = np.hstack([x, 0.02 * x.std() * rng.normal(size=(len(A), D - x.shape[1]))])
        x, e, S, it = settle(A, D, push, seed=seed, start=x, steps=600, tol=3e-8)
        out[D] = (x, e, S, it)
    return out


def far(x): return np.sqrt(dist2(x))[np.triu_indices(len(x), 1)]


if __name__ == "__main__":
    G, kind, mod = read(sys.argv[1])
    new = {"FromTheLaw", "Closed"}
    old = [n for n in G if mod[n] not in new]
    dims = (2, 3, 4, 6, 10, 20, 40)
    rng = np.random.default_rng(7)
    for label, names in (("released", old), ("all", list(G))):
        comp, und = body(G, names)
        A = table(comp[0], und); n = len(A)
        print("\n%s: %d pieces (%d facts); main body %d pieces, %d links; %d smaller islands, %d alone" % (label, len(names), sum(kind[a] == "theorem" for a in names), n, A.sum() / 2, sum(len(c) > 1 for c in comp[1:]), sum(len(c) == 1 for c in comp)))
        R = ladder(A, dims); last = R[dims[-1]][1]
        for D in dims:
            x, e, S, it = R[D]; p = wanted(x); v = np.linalg.eigvalsh(S)
            print("  %2d free: tension left per dot %.5f   least eigenvalue %.4f   directions over 1e-4 of the spread: %d   steps %d" % (D, (e - last) / n, v[0], (p > 1e-4).sum(), it), flush=True)
        print("  share of each direction:", np.round(wanted(R[40][0])[:12], 4))
        if label == "released":
            for D in (2, 3, 4, 40):
                y = settle(A, D, seed=99, steps=900, tol=3e-8); print("  another start, %2d free: alike %.4f, energy differs by %.5f per dot" % (D, np.corrcoef(far(R[D][0]), far(y[0]))[0, 1], (y[1] - R[D][1]) / n), flush=True)
            for k in range(2):
                B = biggest(rewire(A, rng)); Q = ladder(B, dims); m = len(B)
                print("  scrambled %d (%d dots): tension left" % (k, m), ["%d: %.5f" % (D, (Q[D][1] - Q[40][1]) / m) for D in dims], "directions", (wanted(Q[40][0]) > 1e-4).sum(), "shares", np.round(wanted(Q[40][0])[:5], 3), flush=True)
        pickle.dump(dict(nodes=comp[0], A=A, x={D: R[D][0] for D in dims}, e={D: R[D][1] for D in dims}, comp=comp), open(sys.argv[2] + "/%s.pkl" % label, "wb"))
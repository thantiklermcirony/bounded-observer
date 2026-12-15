
import numpy as np, h5py, scipy.sparse as sp
from scipy.sparse.linalg import svds
SEED = 20261214; DEPTH = 3000; CHARTS = ("log", "sqrt")
def cat_col(h, grp, name):
    g = h[grp]
    if "__categories" in g and name in g["__categories"]:
        cats = np.array([x.decode() if isinstance(x, bytes) else str(x) for x in g["__categories"][name][:]]); return cats[g[name][:]]
    return np.array([x.decode() if isinstance(x, bytes) else str(x) for x in g[name][:]])
def mpow(S, g):
    w, V = np.linalg.eigh(S); return (V * w ** g) @ V.T
def pooled_basis(XJ, XH, k=32):
    """top-k eigenvectors of the pooled control covariance (S_J + S_H) / 2, each line centred on its own control mean"""
    M = np.vstack([(XJ - XJ.mean(0)) / np.sqrt(2 * (len(XJ) - 1)), (XH - XH.mean(0)) / np.sqrt(2 * (len(XH) - 1))]).astype(np.float32)
    tr = float((M.astype(np.float64) ** 2).sum()) if M.size < 2e8 else float(sum((M[i:i + 2000].astype(np.float64) ** 2).sum() for i in range(0, len(M), 2000)))
    u, s, vt = svds(M, k=k, tol=1e-8, v0=np.random.default_rng([SEED, 7]).normal(size=min(M.shape)).astype(np.float32)); o = np.argsort(-s); V = vt[o].T.astype(np.float64)
    V *= np.sign(V[np.abs(V).argmax(0), np.arange(k)]); return V, (s[o] ** 2).astype(np.float64), tr
def data_pass(path, targets, cols, V, seed_half, seed_thin, block=6000):
    """One pass over a file. Keeps the cells of the knockdowns in `targets` and the non-targeting controls; every other row is dropped as its block is read.
    Returns per (knockdown, half) and per control half: sums over cells of raw counts, log(1 + CP10k), sqrt(CP10k), counts thinned to DEPTH and detection after thinning;
    and, for knockdown cells, positions on the shared programs of each per-cell chart."""
    tix = {t: i for i, t in enumerate(targets)}; nT = len(targets)
    with h5py.File(path, "r") as h:
        lab = cat_col(h, "obs", "gene"); X = h["X"]; n = X.shape[0]; code = np.array([tix.get(x, -1) for x in lab]); ctrl = lab == "non-targeting"
        half = np.random.default_rng(seed_half).integers(0, 2, n); rth = np.random.default_rng(seed_thin); Gn = len(cols); K = 2 * nT + 2
        S = {q: np.zeros((K, Gn)) for q in ("counts", "log", "sqrt", "thin", "det")}; T = np.zeros(K); N = np.zeros(K, int); Nthin = np.zeros(K, int)
        cell = dict(code=[], half=[], depth=[], log=[], sqrt=[]); Vf = {c: V[c].astype(np.float32) for c in V}
        for lo in range(0, n, block):
            hi = min(lo + block, n); kd = code[lo:hi] >= 0; use = kd | ctrl[lo:hi]
            if not use.any(): continue
            blk = X[lo:hi][use]; tot = blk.sum(1, dtype=np.float64); sub = np.ascontiguousarray(blk[:, cols]); del blk
            cd = code[lo:hi][use]; hf = half[lo:hi][use]; key = np.where(cd >= 0, 2 * cd + hf, 2 * nT + hf); m = len(key)
            Ind = sp.csr_matrix((np.ones(m, np.float32), (key, np.arange(m))), shape=(K, m))
            cp = sub / tot[:, None].astype(np.float32) * 1e4; yl = np.log1p(cp); ys = np.sqrt(cp)
            S["counts"] += Ind @ sub; S["log"] += Ind @ yl; S["sqrt"] += Ind @ ys; T += np.bincount(key, weights=tot, minlength=K); N += np.bincount(key, minlength=K)
            kdu = cd >= 0
            if kdu.any():
                cell["code"].append(cd[kdu]); cell["half"].append(hf[kdu]); cell["depth"].append(np.log10(tot[kdu])); cell["log"].append(yl[kdu] @ Vf["log"]); cell["sqrt"].append(ys[kdu] @ Vf["sqrt"])
            ok = np.flatnonzero(tot >= DEPTH)
            if len(ok):
                s2 = sub[ok]; r, c = np.nonzero(s2); th = np.zeros(s2.shape, np.float32); th[r, c] = rth.binomial(s2[r, c].astype(np.int64), (DEPTH / tot[ok])[r])
                Ind2 = sp.csr_matrix((np.ones(len(ok), np.float32), (key[ok], np.arange(len(ok)))), shape=(K, len(ok)))
                S["thin"] += Ind2 @ th; S["det"] += Ind2 @ (th > 0).astype(np.float32); Nthin += np.bincount(key[ok], minlength=K)
    cell = {k: np.concatenate(v) for k, v in cell.items()}
    return dict(T=T, N=N, Nthin=Nthin, **{"S_" + q: S[q].astype(np.float32) for q in S}, **{"cell_" + k: (v.astype(np.float32) if v.dtype.kind == "f" else v) for k, v in cell.items()})

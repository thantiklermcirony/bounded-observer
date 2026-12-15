
import numpy as np, pandas as pd, time
def stream_pass(path, nC, G_, key, K, depth, seed, skiprows=3, chunk=20_000_000, sep=" "):
    """one pass over a MatrixMarket file sorted by cell: per group-half sums of counts, of counts thinned to `depth`, and of detection after thinning; also every cell's total"""
    rd = pd.read_csv(path, sep=sep, header=None, skiprows=skiprows, names=["g", "c", "v"], dtype=np.int32, chunksize=chunk, engine="c"); tot = np.zeros(nC); Sc = np.zeros(K * G_); Sd = np.zeros(K * G_); Sth = np.zeros(K * G_); rng = np.random.default_rng(seed); carry = None; nrow = 0
    def work(g, c, v):
        c0 = c.astype(np.int64) - 1; g0 = g.astype(np.int64) - 1; t = np.bincount(c0, weights=v, minlength=nC); tot[:] += t; k = key[c0]; use = k >= 0
        Sc[:] += np.bincount(k[use] * G_ + g0[use], weights=v[use], minlength=K * G_); sel = use & (t[c0] >= depth); th = rng.binomial(v[sel], depth / t[c0][sel]); idx = k[sel] * G_ + g0[sel]; Sth[:] += np.bincount(idx, weights=th, minlength=K * G_); Sd[:] += np.bincount(idx[th > 0], minlength=K * G_)
    for ch in rd:
        g, c, v = ch.g.values, ch.c.values, ch.v.values; nrow += len(g)
        if carry is not None: g, c, v = np.concatenate([carry[0], g]), np.concatenate([carry[1], c]), np.concatenate([carry[2], v])
        assert (np.diff(c) >= 0).all(), "matrix is not sorted by cell"; cut = np.searchsorted(c, c[-1], side="left"); carry = (g[cut:].copy(), c[cut:].copy(), v[cut:].copy()); work(g[:cut], c[:cut], v[:cut])
    work(*carry); ok = key >= 0; N = np.bincount(key[ok], minlength=K); T = np.bincount(key[ok], weights=tot[ok], minlength=K); deep = ok & (tot >= depth); Nthin = np.bincount(key[deep], minlength=K)
    return dict(N=N, T=T, Nthin=Nthin, S_counts=Sc.reshape(K, G_).astype(np.float32), S_det=Sd.reshape(K, G_).astype(np.float32), S_thin=Sth.reshape(K, G_).astype(np.float32), tot=tot, rows=nrow)
def cell_totals(path, nC, nrows, skiprows=3, sep=" "):
    d = pd.read_csv(path, sep=sep, header=None, skiprows=skiprows, names=["g", "c", "v"], dtype=np.int32, nrows=nrows, engine="c"); t = np.bincount(d.c.values - 1, weights=d.v.values, minlength=nC); return t[: d.c.values[-1] - 1]

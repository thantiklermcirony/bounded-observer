
import numpy as np, h5py, scipy.sparse as sp
def target_pass(path, kd_targets, all_targets, seed_half, block=6000):
    """Controls: per-cell log(1 + CP10k) of every eligible target gene. Knockdown cells of `kd_targets` only: split-half sums of the same chart over the `kd_targets` genes. Other rows are dropped as read."""
    tix = {t: i for i, t in enumerate(kd_targets)}; nT = len(kd_targets)
    with h5py.File(path, "r") as h:
        lab = cat_col(h, "obs", "gene"); names = cat_col(h, "var", "gene_name"); pos = {}
        for i, nm in enumerate(names): pos.setdefault(nm, i)
        found = np.array([t in pos for t in all_targets]); tcols = np.array([pos[t] for t in np.asarray(all_targets)[found]]); order = np.argsort(tcols); inv = np.argsort(order)
        kd_in = np.array([pos.get(t, -1) for t in kd_targets]); X = h["X"]; n = X.shape[0]; code = np.array([tix.get(x, -1) for x in lab]); ctrl = lab == "non-targeting"; half = np.random.default_rng(seed_half).integers(0, 2, n)
        kcols = np.where(kd_in >= 0, kd_in, 0); S = np.zeros((2 * nT, nT)); N = np.zeros(2 * nT, int); CY = []
        for lo in range(0, n, block):
            hi = min(lo + block, n); kd = code[lo:hi] >= 0; ct = ctrl[lo:hi]; use = kd | ct
            if not use.any(): continue
            blk = X[lo:hi][use]; tot = blk.sum(1, dtype=np.float64).astype(np.float32); kdu = kd[use]; ctu = ct[use]
            if ctu.any(): CY.append(np.log1p(blk[ctu][:, tcols[order]][:, inv] / tot[ctu, None] * 1e4))
            if kdu.any():
                y = np.log1p(blk[kdu][:, kcols] / tot[kdu, None] * 1e4); key = 2 * code[lo:hi][use][kdu] + half[lo:hi][use][kdu]; m = len(key)
                Ind = sp.csr_matrix((np.ones(m, np.float32), (key, np.arange(m))), shape=(2 * nT, m)); S += Ind @ y; N += np.bincount(key, minlength=2 * nT)
    S[:, kd_in < 0] = np.nan
    return dict(ctrl_Y=np.vstack(CY).astype(np.float32), found=found, S_target=S.astype(np.float32), N=N, kd_in_file=kd_in >= 0)

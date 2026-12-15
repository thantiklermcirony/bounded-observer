
import numpy as np
def observables(o, nT):
    N = o["N"][:, None]; Nt = o["Nthin"][:, None]; e = o["S_counts"] / o["T"][:, None] * 1e4; p = (o["S_det"] + 0.5) / (Nt + 1.0)
    return {"log (per cell)": o["S_log"] / N, "square root (per cell)": o["S_sqrt"] / N, "expression, raw": e, "expression, square root": np.sqrt(e), "expression, log": np.log(e + 0.1),
            "detection, raw share": p, "detection, arcsine": 2 * np.arcsin(np.sqrt(p)), "detection, log-odds": np.log(p / (1 - p)), "detection, log-rate": np.log(-np.log(1 - p))}
def responses(obs, nT, genes):
    """split-half responses: knockdown half minus the control half with the same label"""
    k = obs[:2 * nT][:, genes]; c = obs[2 * nT:][:, genes]; return k[0::2] - c[0], k[1::2] - c[1]
def binned_exponent(P_J, P_H, x, nb=20, idx=None):
    """slope of log size ratio (HepG2 over Jurkat) on a baseline log ratio x, over quantile bins of genes; P_k are per-knockdown, per-gene noise-free squared sizes"""
    q = np.quantile(x, np.linspace(0, 1, nb + 1)); b = np.clip(np.searchsorted(q, x, side="right") - 1, 0, nb - 1); M = np.zeros((nb, len(x))); M[b, np.arange(len(x))] = 1
    xb = (M @ x) / M.sum(1); SJ, SH = P_J @ M.T, P_H @ M.T                                  # (nT, nb)
    def fit(a, h):
        ok = (a > 0) & (h > 0)
        return (np.polyfit(xb[ok], 0.5 * np.log(h[ok] / a[ok]), 1)[0] if ok.sum() >= 4 else np.nan), 0.5 * np.log(np.where(ok, h / np.where(a > 0, a, 1), np.nan))
    if idx is None: s, y = fit(SJ.sum(0), SH.sum(0)); return float(s), xb, y
    return np.array([fit(SJ[i].sum(0), SH[i].sum(0))[0] for i in idx])

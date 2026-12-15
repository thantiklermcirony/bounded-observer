
import numpy as np, scipy.sparse as sp
def half_means(coords, code, half, nT):
    key = 2 * code + half; Ind = sp.csr_matrix((np.ones(len(key)), (key, np.arange(len(key)))), shape=(2 * nT, len(key))); cnt = np.bincount(key, minlength=2 * nT)
    m = (Ind @ np.asarray(coords, np.float64)) / cnt[:, None]; return m[0::2], m[1::2], cnt[0::2], cnt[1::2]
def terms(J1, J2, H1, H2, Minv=None):
    """per-knockdown pieces, free of sampling noise in expectation: true squared size of the carried Jurkat response, of the HepG2 response, and their product"""
    q = (lambda A, B: np.einsum("ai,ij,aj->a", A, Minv, B)) if Minv is not None else (lambda A, B: (A * B).sum(1))
    return q(J1, J2), q(H1, H2), 0.25 * (q(J1, H1) + q(J1, H2) + q(J2, H1) + q(J2, H2))
def summ(aJ, aH, c, idx=None):
    if idx is None: AJ, AH, Cx = aJ.sum(), aH.sum(), c.sum()
    else: AJ, AH, Cx = aJ[idx].sum(-1), aH[idx].sum(-1), c[idx].sum(-1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return Cx / np.sqrt(AJ * AH), 1 + (AJ - 2 * Cx) / AH, Cx / AJ          # shared part rho, share not carried at scale 1, best single scale
def ci(v): return float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))
def dist2(P, H, Minv=None):
    if Minv is not None:
        L = np.linalg.cholesky(Minv); P, H = P @ L, H @ L
    return (P ** 2).sum(1)[:, None] + (H ** 2).sum(1)[None, :] - 2 * P @ H.T


def delivered(D, zmin=3.0, ranges=None, nboot=2000):
    """same-way entries: the pair's effect, and each law's predicted effect, as a share of the summed single effects (log-odds).
    Selection, the same-way call and the choice of the larger single use one half of each input's cells; the estimates use the other half."""
    nP = len(D["pidx"]); keys = ["observed", "independent action within own range", "independent action on 0 to 1", "larger single effect alone"]; num = {k: np.zeros(nP) for k in keys}; den = np.zeros(nP); n = np.zeros(nP)
    for f in (0, 1):
        e = 1 - f; zS = zscore(D["kSh"][:, f], D["nSh"][:, f][:, None], D["k0h"][f], D["n0h"][f]); p0e = pt(D["k0h"][e], D["n0h"][e]); pSe = pt(D["kSh"][:, e], D["nSh"][:, e][:, None]); pSs = pt(D["kSh"][:, f], D["nSh"][:, f][:, None]); p0s = pt(D["k0h"][f], D["n0h"][f]); big = D["nSh"][:, e] >= RANGE_MIN_CELLS / 2
        for i, (a, b) in enumerate(D["pidx"]):
            ea_s, eb_s = _lg(pSs[a]) - _lg(p0s), _lg(pSs[b]) - _lg(p0s); sel = np.flatnonzero((np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin) & (np.sign(ea_s) == np.sign(eb_s)))
            if len(sel) == 0: continue
            if ranges is None:
                lo = np.minimum(np.minimum(pSe[a], pSe[b]), p0e); hi = np.maximum(np.maximum(pSe[a], pSe[b]), p0e)
                if big.any(): lo = np.minimum(lo, pSe[big].min(0)); hi = np.maximum(hi, pSe[big].max(0))
            else: lo, hi = ranges[i]
            L0 = _lg(p0e[sel]); ea, eb = _lg(pSe[a][sel]) - L0, _lg(pSe[b][sel]) - L0; sms = (ea_s + eb_s)[sel]; pD = pt(D["kD"][i].sum(0)[sel], D["nD"][i].sum()); eff = lambda p: _lg(np.clip(p, EPS, 1 - EPS)) - L0
            preds = {"observed": _lg(pD) - L0, "independent action within own range": eff(indep_action(p0e[sel], pSe[a][sel], pSe[b][sel], lo[sel], hi[sel])), "independent action on 0 to 1": eff(indep_action(p0e[sel], pSe[a][sel], pSe[b][sel], 0.0, 1.0)), "larger single effect alone": np.where(np.abs(ea_s[sel]) >= np.abs(eb_s[sel]), ea, eb)}
            for k in keys: num[k][i] += (preds[k] * sms).sum()
            den[i] += ((ea + eb) * sms).sum(); n[i] += len(sel)
    bi = np.random.default_rng([SEEDF, 21]).integers(0, nP, (nboot, nP)); out = {}
    for k in keys: b = num[k][bi].sum(1) / den[bi].sum(1); out[k] = (float(num[k].sum() / den.sum()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5)))
    return out, int(n.sum()), num, den
def excess(Dv, cnt, names, a, b, seed=3, nboot=2000):
    nU = len(cnt); bi = np.random.default_rng([SEEDF, 22, seed]).integers(0, nU, (nboot, nU)); d = Dv[:, names.index(a)] - Dv[:, names.index(b)]; db = d[bi].sum(1) / np.maximum(cnt[bi].sum(1), 1); return float(d.sum() / cnt.sum()), float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5))


def gapchart(p, up):
    """distance to the bound ahead, in logs: -log(1-p) for an upward push, -log(p) for a downward one; independent action is exact addition in this chart"""
    p = np.clip(p, EPS, 1 - EPS); return np.where(up, -np.log1p(-p), -np.log(p))
SP_KEYS = ["kappa", "kappa up", "kappa down", "delivered raw", "delivered gap", "delivered log-odds"]
def second_push(parts, zmin=3.0, nboot=2000, seed=0, min_entries=100, min_exp=None):
    """second-push share kappa = sum w*(pair change - larger single's change) / sum w*(smaller single's change), all in the gap chart.
    Same-way entries only; the entries, the direction, which single is larger, and the weights w come from one half of each input's cells; every value in the ratio comes from the other half (both ways round).
    Also the pair's change as a share of the two singles' summed change in three charts. Intervals: resampled units (pairs)."""
    N = {k: [] for k in SP_KEYS}; Dn = {k: [] for k in SP_KEYS}; C = []; names = []
    for D in parts:
        nP = len(D["pidx"]); n_ = {k: np.zeros(nP) for k in SP_KEYS}; d_ = {k: np.zeros(nP) for k in SP_KEYS}; c_ = np.zeros(nP)
        for f in (0, 1):
            e = 1 - f; zS = zscore(D["kSh"][:, f], D["nSh"][:, f][:, None], D["k0h"][f], D["n0h"][f]); p0e = pt(D["k0h"][e], D["n0h"][e]); pSe = pt(D["kSh"][:, e], D["nSh"][:, e][:, None]); pSs = pt(D["kSh"][:, f], D["nSh"][:, f][:, None]); p0s = pt(D["k0h"][f], D["n0h"][f])
            for i, (a, b) in enumerate(D["pidx"]):
                ua, ub = pSs[a] > p0s, pSs[b] > p0s; sel = np.flatnonzero((np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin) & (ua == ub))
                if len(sel) and min_exp:
                    # measurable-range filter, from the selection half alone: the pair's share predicted by independent action, and every input's share, must leave at least min_exp expected cells with and without the gene
                    cl = lambda x: np.clip(x, EPS, 1 - EPS); a_s, b_s, q_s = cl(pSs[a][sel]), cl(pSs[b][sel]), cl(p0s[sel]); pIA = np.where(ua[sel], 1 - (1 - a_s) * (1 - b_s) / (1 - q_s), a_s * b_s / q_s); nT = D["nD"][i].sum(); ok = (nT * pIA >= min_exp) & (nT * (1 - pIA) >= min_exp)
                    for arr, ncell in ((a_s, D["nSh"][a, e]), (b_s, D["nSh"][b, e]), (q_s, D["n0h"][e])): ok &= (ncell * arr >= min_exp / 2) & (ncell * (1 - arr) >= min_exp / 2)
                    sel = sel[ok]
                if len(sel) == 0: continue
                up = ua[sel]; pD = pt(D["kD"][i].sum(0)[sel], D["nD"][i].sum()); sg = np.where(up, 1.0, -1.0); CH = {"raw": lambda p: sg * p, "gap": lambda p: gapchart(p, up), "log-odds": lambda p: sg * _lg(np.clip(p, EPS, 1 - EPS))}
                ch = {c: dict(sa=g(pSs[a][sel]) - g(p0s[sel]), sb=g(pSs[b][sel]) - g(p0s[sel]), ea=g(pSe[a][sel]) - g(p0e[sel]), eb=g(pSe[b][sel]) - g(p0e[sel]), eD=g(pD) - g(p0e[sel])) for c, g in CH.items()}
                for c in CH: v = ch[c]; w = v["sa"] + v["sb"]; n_["delivered " + c][i] += (w * v["eD"]).sum(); d_["delivered " + c][i] += (w * (v["ea"] + v["eb"])).sum()
                v = ch["gap"]; La = v["sa"] >= v["sb"]; eL = np.where(La, v["ea"], v["eb"]); eS = np.where(La, v["eb"], v["ea"]); w = np.where(La, v["sb"], v["sa"]); x = w * (v["eD"] - eL); y = w * eS
                n_["kappa"][i] += x.sum(); d_["kappa"][i] += y.sum(); n_["kappa up"][i] += x[up].sum(); d_["kappa up"][i] += y[up].sum(); n_["kappa down"][i] += x[~up].sum(); d_["kappa down"][i] += y[~up].sum(); c_[i] += len(sel)
        for k in SP_KEYS: N[k].append(n_[k]); Dn[k].append(d_[k])
        C.append(c_); names += list(D["pair_names"])
    N = {k: np.concatenate(v) for k, v in N.items()}; Dn = {k: np.concatenate(v) for k, v in Dn.items()}; C = np.concatenate(C); nU = len(C); bi = np.random.default_rng([SEEDF, 51, seed]).integers(0, nU, (nboot, nU)); out = {}
    for k in SP_KEYS: b = N[k][bi].sum(1) / Dn[k][bi].sum(1); out[k] = (float(N[k].sum() / Dn[k].sum()), float(np.nanpercentile(b, 2.5)), float(np.nanpercentile(b, 97.5)))
    per = pd.DataFrame(dict(unit=names, entries=C.astype(int), kappa=N["kappa"] / np.where(Dn["kappa"] != 0, Dn["kappa"], np.nan))); return out, per[per.entries >= min_entries].reset_index(drop=True), int(C.sum())
def kappa_verdict(o):
    v, lo, hi = o["kappa"]; return "CONFIRMED (between winner-takes-all and independent action)" if lo > 0 and hi < 1 else "REFUTED (at or beyond independent action)" if lo >= 1 else "REFUTED (at or below winner-takes-all)" if hi <= 0 else "undecided"

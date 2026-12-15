
import numpy as np, pandas as pd
EPS = 1e-4; SEEDN = 20261215
_lg = lambda p: np.log(p / (1 - p)); _ex = lambda x: 1 / (1 + np.exp(-x)); _cl = lambda p: np.log(-np.log1p(-p)); _as = lambda p: np.arcsin(np.sqrt(p))
LO = "log-odds additive (hyperbolic)"; LR = "log-rate additive (multiplicative rate, saturating read-out)"; BIG = "larger single effect alone"; FLOOR = "noise floor (the doubles' own other half)"
DET_LAWS = {"raw additive": lambda p0, a, b: a + b - p0, "log additive (multiplicative share)": lambda p0, a, b: a * b / p0, LO: lambda p0, a, b: _ex(_lg(a) + _lg(b) - _lg(p0)),
            LR: lambda p0, a, b: -np.expm1(-np.exp(_cl(a) + _cl(b) - _cl(p0))), "arcsine additive": lambda p0, a, b: np.sin(np.clip(_as(a) + _as(b) - _as(p0), 0, np.pi / 2)) ** 2,
            BIG: lambda p0, a, b: np.where(np.abs(_lg(a) - _lg(p0)) >= np.abs(_lg(b) - _lg(p0)), a, b)}
ELOG = "log additive (fold changes multiply)"
EXP_LAWS = {"raw additive": lambda e0, a, b: a + b - e0, "square-root additive": lambda e0, a, b: np.clip(np.sqrt(a) + np.sqrt(b) - np.sqrt(e0), 0, None) ** 2, ELOG: lambda e0, a, b: a * b / e0,
            BIG: lambda e0, a, b: np.where(np.abs(np.log(a / e0)) >= np.abs(np.log(b / e0)), a, b)}
def bin_dev(k, n, p):
    p = np.clip(p, EPS, 1 - EPS)
    with np.errstate(divide="ignore", invalid="ignore"): t1 = np.where(k > 0, k * np.log(k / (n * p)), 0.0); t2 = np.where(n - k > 0, (n - k) * np.log((n - k) / (n * (1 - p))), 0.0)
    return 2 * (t1 + t2)
def poi_dev(k, mu):
    mu = np.clip(mu, 1e-6, None)
    with np.errstate(divide="ignore", invalid="ignore"): t = np.where(k > 0, k * np.log(k / mu), 0.0)
    return 2 * (t - (k - mu))
def prep(z):
    """everything except the doubles' expression: untreated cells, singles, and the doubles' cell numbers"""
    groups = z["groups"].astype(str); genes = z["genes"].astype(str); T, Nt = z["T"].astype(float), z["Nthin"].astype(float); singles = [g[2:] for g in groups if g.startswith("S:")]; pairs = [g[2:] for g in groups if g.startswith("D:")]; gi = {g: i for i, g in enumerate(groups)}
    si = np.array([gi["S:" + s] for s in singles]); di = np.array([gi["D:" + p] for p in pairs]); sx = {s: j for j, s in enumerate(singles)}; pidx = np.array([[sx[x] for x in p.split(" + ")] for p in pairs]); Sd, Sc = z["S_det"], z["S_counts"]
    P = dict(genes=genes, singles=singles, pairs=pairs, pidx=pidx, di=di, k0=(Sd[0] + Sd[1]).astype(float), n0=float(Nt[0] + Nt[1]), kS=(Sd[2 * si] + Sd[2 * si + 1]).astype(float), nS=Nt[2 * si] + Nt[2 * si + 1],
             c0=(Sc[0] + Sc[1]).astype(float), T0=float(T[0] + T[1]), cS=(Sc[2 * si] + Sc[2 * si + 1]).astype(float), TS=T[2 * si] + T[2 * si + 1], cS_h=np.stack([Sc[2 * si], Sc[2 * si + 1]], 1).astype(float), TS_h=np.stack([T[2 * si], T[2 * si + 1]], 1),
             nD=np.stack([Nt[2 * di], Nt[2 * di + 1]], 1), TD=np.stack([T[2 * di], T[2 * di + 1]], 1))
    tgt = np.isin(genes, singles); p0 = (P["k0"] + 0.5) / (P["n0"] + 1); P["gdet"] = (p0 > 0.05) & (p0 < 0.95) & ~tgt; P["gexp"] = (P["c0"] / P["T0"] * 1e4 >= 0.5) & ~tgt; return P
def doubles(z, P):
    """the only place where the doubles' expression is read"""
    di = P["di"]; return np.stack([z["S_det"][2 * di], z["S_det"][2 * di + 1]], 1).astype(float), np.stack([z["S_counts"][2 * di], z["S_counts"][2 * di + 1]], 1).astype(float)
def det_test(k0, n0, kS, nS, kD, nD, pidx, zmin=3.0):
    p0 = (k0 + 0.5) / (n0 + 1); pS = (kS + 0.5) / (nS[:, None] + 1); zS = (_lg(pS) - _lg(p0)) / np.sqrt(1 / ((nS[:, None] + 1) * pS * (1 - pS)) + 1 / ((n0 + 1) * p0 * (1 - p0)))
    laws = list(DET_LAWS) + [FLOOR]; nP = len(pidx); D = np.zeros((2, nP, len(laws))); cnt = np.zeros((2, nP)); W = np.zeros((nP, len(laws), len(laws)))
    for i, (a, b) in enumerate(pidx):
        sel = (np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin); dev = np.zeros((len(laws), kD.shape[2]))
        for j, name in enumerate(DET_LAWS): ph = DET_LAWS[name](p0, pS[a], pS[b]); dev[j] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], ph) + bin_dev(kD[i, 1], nD[i, 1], ph))
        q = (kD[i] + 0.5) / (nD[i][:, None] + 1); dev[-1] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], q[1]) + bin_dev(kD[i, 1], nD[i, 1], q[0]))
        D[0, i] = dev.sum(1); cnt[0, i] = dev.shape[1]; D[1, i] = dev[:, sel].sum(1); cnt[1, i] = sel.sum(); W[i] = (dev[:, None, sel] < dev[None, :, sel]).sum(2)
    return dict(laws=laws, D=D, cnt=cnt, W=W)
def exp_test(c0, T0, cS, TS, cS_h, TS_h, cD, TD, pidx, zmin=3.0, fold=1.5):
    e0 = (c0 + 0.5) / T0 * 1e4; eS = (cS + 0.5) / TS[:, None] * 1e4; lf = np.log(eS / e0); zS = lf / np.sqrt(1 / (cS + 0.5) + 1 / (c0 + 0.5)); lh = np.log((cS_h + 0.5) / TS_h[:, :, None] * 1e4 / e0); act = (np.abs(zS) >= zmin) & (np.abs(lf) >= np.log(fold)) & (np.sign(lh[:, 0]) == np.sign(lh[:, 1]))
    laws = list(EXP_LAWS) + [FLOOR]; nP = len(pidx); D = np.zeros((2, nP, len(laws))); cnt = np.zeros((2, nP)); W = np.zeros((nP, len(laws), len(laws)))
    for i, (a, b) in enumerate(pidx):
        sel = act[a] & act[b]; dev = np.zeros((len(laws), cD.shape[2]))
        for j, name in enumerate(EXP_LAWS): eh = np.clip(EXP_LAWS[name](e0, eS[a], eS[b]), 1e-4, None); dev[j] = 0.5 * (poi_dev(cD[i, 0], eh * TD[i, 0] / 1e4) + poi_dev(cD[i, 1], eh * TD[i, 1] / 1e4))
        r = (cD[i] + 0.5) / TD[i][:, None]; dev[-1] = 0.5 * (poi_dev(cD[i, 0], r[1] * TD[i, 0]) + poi_dev(cD[i, 1], r[0] * TD[i, 1]))
        D[0, i] = dev.sum(1); cnt[0, i] = dev.shape[1]; D[1, i] = dev[:, sel].sum(1); cnt[1, i] = sel.sum(); W[i] = (dev[:, None, sel] < dev[None, :, sel]).sum(2)
    return dict(laws=laws, D=D, cnt=cnt, W=W)
def summarise(R, ref, nboot=2000, seed=0):
    rng = np.random.default_rng([SEEDN, 5, seed]); nP = R["D"].shape[1]; bi = rng.integers(0, nP, (nboot, nP)); rows = []; r = R["laws"].index(ref)
    for s, scope in enumerate(("all entries", "entries where both singles act")):
        D, c = R["D"][s], R["cnt"][s]
        if c.sum() == 0: continue
        mean = D.sum(0) / c.sum(); mb = D[bi].sum(1) / np.maximum(c[bi].sum(1), 1)[:, None]
        for j, name in enumerate(R["laws"]):
            db = mb[:, j] - mb[:, r]; row = dict(scope=scope, law=name, entries=int(c.sum()), mean_deviance=mean[j], minus_reference=mean[j] - mean[r], lo=np.percentile(db, 2.5), hi=np.percentile(db, 97.5))
            if s == 1 and j != r:
                w, l = R["W"][:, r, j].sum(), R["W"][:, j, r].sum(); wb, lb = R["W"][bi][:, :, r, j].sum(1), R["W"][bi][:, :, j, r].sum(1); sh = wb / np.maximum(wb + lb, 1); row.update(reference_wins_share=w / max(w + l, 1), wins_lo=np.percentile(sh, 2.5), wins_hi=np.percentile(sh, 97.5))
            rows.append(row)
    return pd.DataFrame(rows)
def verdict(S, ref, rivals):
    s = S[S.scope == "entries where both singles act"].set_index("law"); st = {n: ("reference better" if s.loc[n, "lo"] > 0 else "rival better" if s.loc[n, "hi"] < 0 else "not separated") for n in rivals}
    if any(v == "rival better" for v in st.values()): ov = "NOT SUPPORTED"
    elif all(v == "reference better" for v in st.values()): ov = "SUPPORTED, distinctively"
    elif st["raw additive"] == "reference better": ov = "SUPPORTED, not distinctively"
    else: ov = "undecided"
    return ov, st
DET_RIVALS = ["raw additive", "log additive (multiplicative share)", LR, "arcsine additive"]; EXP_RIVALS = ["raw additive", "square-root additive"]
def sim_det(P, law, rng):
    g = P["gdet"]; p0 = (P["k0"][g] + 0.5) / (P["n0"] + 1); pS = (P["kS"][:, g] + 0.5) / (P["nS"][:, None] + 1)
    if law == "null": pS = np.broadcast_to(p0, pS.shape); pt = np.broadcast_to(p0, (len(P["pidx"]), len(p0)))
    else: pt = np.clip(DET_LAWS[law](p0[None], pS[P["pidx"][:, 0]], pS[P["pidx"][:, 1]]), EPS, 1 - EPS)
    return rng.binomial(int(P["n0"]), p0).astype(float), rng.binomial(P["nS"][:, None].astype(int), pS).astype(float), rng.binomial(P["nD"][:, :, None].astype(int), pt[:, None, :]).astype(float)
def sim_exp(P, law, rng):
    g = P["gexp"]; r0 = (P["c0"][g] + 0.5) / P["T0"]; rS = (P["cS"][:, g] + 0.5) / P["TS"][:, None]
    if law == "null": rS = np.broadcast_to(r0, rS.shape); rt = np.broadcast_to(r0, (len(P["pidx"]), len(r0)))
    else: rt = np.clip(EXP_LAWS[law](r0[None], rS[P["pidx"][:, 0]], rS[P["pidx"][:, 1]]), 1e-9, None)
    return rng.poisson(r0 * P["T0"]).astype(float), rng.poisson(rS[:, None, :] * P["TS_h"][:, :, None]).astype(float), rng.poisson(rt[:, None, :] * P["TD"][:, :, None]).astype(float)

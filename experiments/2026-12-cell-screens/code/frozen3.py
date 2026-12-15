
import numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
EPS = 1e-4; MARG = 0.02; SEEDF = 20261217; RANGE_MIN_CELLS = 50; FLOOR = "noise floor (own other half)"
_lg = lambda p: np.log(p / (1 - p)); _ex = lambda x: 1 / (1 + np.exp(-x)); _as = lambda p: np.arcsin(np.sqrt(p))
def bin_dev(k, n, p):
    p = np.clip(p, EPS, 1 - EPS)
    with np.errstate(divide="ignore", invalid="ignore"): t1 = np.where(k > 0, k * np.log(k / (n * p)), 0.0); t2 = np.where(n - k > 0, (n - k) * np.log((n - k) / (n * (1 - p))), 0.0)
    return 2 * (t1 + t2)
def load_sums(path):
    z0 = np.load(path, allow_pickle=True); return {k: (z0[k].astype(str) if z0[k].dtype.kind in "OU" else z0[k]) for k in z0.files}
def own_logodds(p0, a, b, lo, hi):
    w = np.maximum(hi - lo, 1e-6); q = lambda x: np.clip((x - lo) / w, MARG, 1 - MARG); return lo + _ex(_lg(q(a)) + _lg(q(b)) - _lg(q(p0))) * w
def indep_action(p0, a, b, lo, hi):
    """each single moves the gene a fraction of the way from the untreated value to the bound it heads for; in a pair each acts on what the other left (both orders averaged)"""
    def step(p, x):
        up = x > p0; fr = np.clip(np.where(up, (x - p0) / np.maximum(hi - p0, 1e-9), (p0 - x) / np.maximum(p0 - lo, 1e-9)), 0, 1); return np.where(up, hi - (hi - p) * (1 - fr), lo + (p - lo) * (1 - fr))
    return 0.5 * (step(step(p0, a), b) + step(step(p0, b), a))
PRIMARY = "independent action within own range"
PAIR_LAWS = {"raw additive": lambda p0, a, b, lo, hi: a + b - p0, "arcsine additive": lambda p0, a, b, lo, hi: np.sin(np.clip(_as(a) + _as(b) - _as(p0), 0, np.pi / 2)) ** 2, "log-odds additive on 0 to 1": lambda p0, a, b, lo, hi: _ex(_lg(a) + _lg(b) - _lg(p0)),
             "larger single effect alone": lambda p0, a, b, lo, hi: np.where(np.abs(_lg(a) - _lg(p0)) >= np.abs(_lg(b) - _lg(p0)), a, b), "independent action on 0 to 1": lambda p0, a, b, lo, hi: indep_action(p0, a, b, 0.0, 1.0),
             "log-odds additive within own range": own_logodds, PRIMARY: indep_action}
PAIR_MUST_BEAT = ["raw additive", "log-odds additive on 0 to 1", "larger single effect alone"]
def build_pairs(z, ctrl, singles, pairs, perturbed):
    """ctrl: control group names; singles: list of (group name, set of perturbed genes); pairs: list of (group name, index of input A, index of input B)"""
    gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); ci = np.array([gi[c] for c in ctrl]); k0 = (Sd[2 * ci] + Sd[2 * ci + 1]).sum(0).astype(float); n0 = float((Nt[2 * ci] + Nt[2 * ci + 1]).sum())
    si = np.array([gi[s] for s, _ in singles]); di = np.array([gi[p[0]] for p in pairs]); p0 = (k0 + 0.5) / (n0 + 1); gm = (p0 > 0.05) & (p0 < 0.95) & ~np.isin(z["genes"], sorted(perturbed))
    if "gene_ok" in z: gm &= z["gene_ok"].astype(bool)
    return dict(k0=k0[gm], n0=n0, kS=(Sd[2 * si] + Sd[2 * si + 1]).astype(float)[:, gm], nS=Nt[2 * si] + Nt[2 * si + 1], kD=np.stack([Sd[2 * di], Sd[2 * di + 1]], 1).astype(float)[:, :, gm], nD=np.stack([Nt[2 * di], Nt[2 * di + 1]], 1),
                pidx=np.array([[p[1], p[2]] for p in pairs]), sgenes=[s[1] for s in singles], gmask=gm, pair_names=[p[0] for p in pairs], single_names=[s[0] for s in singles])
def pair_range(D, i, pS, p0, big):
    a, b = D["pidx"][i]; lo = np.minimum(np.minimum(pS[a], pS[b]), p0); hi = np.maximum(np.maximum(pS[a], pS[b]), p0)
    if big.any(): lo = np.minimum(lo, pS[big].min(0)); hi = np.maximum(hi, pS[big].max(0))
    return lo, hi
def run_pairs(D, zmin=3.0, ranges=None):
    p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pS = (D["kS"] + 0.5) / (D["nS"][:, None] + 1); zS = (_lg(pS) - _lg(p0)) / np.sqrt(1 / ((D["nS"][:, None] + 1) * pS * (1 - pS)) + 1 / ((D["n0"] + 1) * p0 * (1 - p0)))
    names = list(PAIR_LAWS) + [FLOOR]; nP = len(D["pidx"]); Dv = np.zeros((3, nP, len(names))); cnt = np.zeros((3, nP)); num = np.zeros((2, nP)); den = np.zeros((2, nP)); kD, nD = D["kD"], D["nD"]; big = D["nS"] >= RANGE_MIN_CELLS
    for i, (a, b) in enumerate(D["pidx"]):
        lo, hi = pair_range(D, i, pS, p0, big) if ranges is None else ranges[i]; sel = (np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin); same = np.sign(pS[a] - p0) == np.sign(pS[b] - p0); dev = np.zeros((len(names), len(p0)))
        for j, f in enumerate(PAIR_LAWS.values()): ph = f(p0, pS[a], pS[b], lo, hi); dev[j] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], ph) + bin_dev(kD[i, 1], nD[i, 1], ph))
        q = (kD[i] + 0.5) / (nD[i][:, None] + 1); dev[-1] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], q[1]) + bin_dev(kD[i, 1], nD[i, 1], q[0]))
        for r, m in enumerate((sel, sel & same, sel & ~same)): Dv[r, i] = dev[:, m].sum(1); cnt[r, i] = m.sum()
        pD = (kD[i].sum(0) + 0.5) / (nD[i].sum() + 1); ob = _lg(pD) - _lg(p0); sm = (_lg(pS[a]) - _lg(p0)) + (_lg(pS[b]) - _lg(p0))
        for r, m in enumerate((sel & same, sel & ~same)): num[r, i] = (ob * sm)[m].sum(); den[r, i] = (sm ** 2)[m].sum()
    return dict(names=names, D=Dv, cnt=cnt, num=num, den=den)
def table(Dv, cnt, names, ref, nboot=2000, seed=0, extra=None):
    """mean misfit per entry by law, and each law minus the reference with an interval from resampling units (pairs or targets)"""
    nU = len(cnt); bi = np.random.default_rng([SEEDF, 5, seed]).integers(0, nU, (nboot, nU)); r = names.index(ref); m = Dv.sum(0) / max(cnt.sum(), 1); mb = Dv[bi].sum(1) / np.maximum(cnt[bi].sum(1), 1)[:, None]; rows = []
    for j, n in enumerate(names):
        db = mb[:, j] - mb[:, r]; row = dict(law=n, misfit=m[j], minus_primary=m[j] - m[r], lo=np.percentile(db, 2.5), hi=np.percentile(db, 97.5))
        if extra: row.update({k: v[j] for k, v in extra.items()})
        rows.append(row)
    return pd.DataFrame(rows)
def verdict(T, must_beat):
    s = T.set_index("law"); st = {n: ("primary better" if s.loc[n, "lo"] > 0 else "rival better" if s.loc[n, "hi"] < 0 else "not separated") for n in must_beat}
    return ("REFUTED" if any(v == "rival better" for v in st.values()) else "CONFIRMED" if all(v == "primary better" for v in st.values()) else "undecided"), st
def sim_pairs(D, law, rng):
    p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pS = (D["kS"] + 0.5) / (D["nS"][:, None] + 1); big = D["nS"] >= RANGE_MIN_CELLS; pt = np.empty((len(D["pidx"]), len(p0)))
    for i, (a, b) in enumerate(D["pidx"]): lo, hi = pair_range(D, i, pS, p0, big); pt[i] = np.clip(PAIR_LAWS[law](p0, pS[a], pS[b], lo, hi), EPS, 1 - EPS)
    S = dict(D); S["k0"] = rng.binomial(int(D["n0"]), p0).astype(float); S["kS"] = rng.binomial(D["nS"][:, None].astype(int), pS).astype(float); S["kD"] = rng.binomial(D["nD"][:, :, None].astype(int), pt[:, None, :]).astype(float); return S
# ---- dose: the same push at two strengths
def _ia_dose(p0, w, k, lo, hi):
    up = w > p0; fu = np.clip((hi - w) / np.maximum(hi - p0, 1e-9), 0, 1); fd = np.clip((w - lo) / np.maximum(p0 - lo, 1e-9), 0, 1); return np.where(up, hi - (hi - p0) * fu ** k, lo + (p0 - lo) * fd ** k)
def _lo_dose(p0, w, k, lo, hi):
    wd = np.maximum(hi - lo, 1e-6); q = lambda x: np.clip((x - lo) / wd, MARG, 1 - MARG); return lo + _ex(_lg(q(p0)) + k * (_lg(q(w)) - _lg(q(p0)))) * wd
DOSE_LAWS = {"raw share (flat)": lambda p0, w, k, lo, hi: p0 + k * (w - p0), "arcsine": lambda p0, w, k, lo, hi: np.sin(np.clip(_as(p0) + k * (_as(w) - _as(p0)), 0, np.pi / 2)) ** 2, "log-odds on 0 to 1": lambda p0, w, k, lo, hi: _ex(_lg(p0) + k * (_lg(w) - _lg(p0))),
             "independent action on 0 to 1": lambda p0, w, k, lo, hi: _ia_dose(p0, w, k, 0.0, 1.0), "log-odds within own range": _lo_dose, PRIMARY: _ia_dose}
DOSE_MUST_BEAT = ["raw share (flat)", "log-odds on 0 to 1"]; SAME = "same as the weaker guide (no dose effect)"
def build_dose(z, ctrl, guides, strong, perturbed):
    """guides: list of (group name, target gene); strong: target gene -> index into guides of its full-strength guide"""
    gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); ci = np.array([gi[c] for c in ctrl]); k0 = (Sd[2 * ci] + Sd[2 * ci + 1]).sum(0).astype(float); n0 = float((Nt[2 * ci] + Nt[2 * ci + 1]).sum()); p0 = (k0 + 0.5) / (n0 + 1)
    gm = (p0 > 0.05) & (p0 < 0.95) & ~np.isin(z["genes"], sorted(perturbed)); xi = np.array([gi[g] for g, _ in guides]); kh = np.stack([Sd[2 * xi], Sd[2 * xi + 1]], 1).astype(float)[:, :, gm]; nh = np.stack([Nt[2 * xi], Nt[2 * xi + 1]], 1)
    return dict(k0=k0[gm], n0=n0, kG_h=kh, nG_h=nh, kG=kh.sum(1), nG=nh.sum(1), guides=guides, strong=strong, targets=sorted(strong), gmask=gm)
def dose_range(D, t, pG, p0, with_strong=True):
    sset = set(D["strong"].values()); oth = np.array([(tg != t) and (D["nG"][j] >= RANGE_MIN_CELLS) and (with_strong or j not in sset) for j, (_, tg) in enumerate(D["guides"])])
    return np.minimum(pG[oth].min(0), p0), np.maximum(pG[oth].max(0), p0)
def run_dose(D, zmin=3.0, with_strong=True, min_entries=20, only=None):
    p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pG = (D["kG"] + 0.5) / (D["nG"][:, None] + 1); zG = (_lg(pG) - _lg(p0)) / np.sqrt(1 / ((D["nG"][:, None] + 1) * pG * (1 - pG)) + 1 / ((D["n0"] + 1) * p0 * (1 - p0)))
    names = list(DOSE_LAWS) + [SAME, FLOOR]; T_ = D["targets"]; Dv = np.zeros((len(T_), len(names))); cnt = np.zeros(len(T_)); ks = []
    for ti, t in enumerate(T_):
        s = D["strong"][t]; lo, hi = dose_range(D, t, pG, p0, with_strong); ksum, nsum = D["kG"][s], D["nG"][s]
        for w, (_, tg) in enumerate(D["guides"]):
            if tg != t or w == s or (only is not None and w not in only): continue
            idx = np.flatnonzero(np.abs(zG[w]) >= zmin)
            if len(idx) < min_entries: continue
            fold = np.random.default_rng([SEEDF, 7, w]).permutation(len(idx)) % 2; dev = np.zeros((len(names), len(idx))); kk = {}
            for j, (nm, f) in enumerate(DOSE_LAWS.items()):
                for fd in (0, 1):
                    tr, te = idx[fold != fd], idx[fold == fd]; kb = minimize_scalar(lambda k: bin_dev(ksum[tr], nsum, f(p0[tr], pG[w][tr], k, lo[tr], hi[tr])).sum(), bounds=(0.0, 30.0), method="bounded").x
                    ph = f(p0[te], pG[w][te], kb, lo[te], hi[te]); dev[j, fold == fd] = 0.5 * (bin_dev(D["kG_h"][s, 0][te], D["nG_h"][s, 0], ph) + bin_dev(D["kG_h"][s, 1][te], D["nG_h"][s, 1], ph)); kk.setdefault(nm, []).append(kb)
            dev[-2] = 0.5 * (bin_dev(D["kG_h"][s, 0][idx], D["nG_h"][s, 0], pG[w][idx]) + bin_dev(D["kG_h"][s, 1][idx], D["nG_h"][s, 1], pG[w][idx]))
            q = (D["kG_h"][s] + 0.5) / (D["nG_h"][s][:, None] + 1); dev[-1] = 0.5 * (bin_dev(D["kG_h"][s, 0][idx], D["nG_h"][s, 0], q[1][idx]) + bin_dev(D["kG_h"][s, 1][idx], D["nG_h"][s, 1], q[0][idx]))
            Dv[ti] += dev.sum(1); cnt[ti] += len(idx); ks.append(dict(target=t, weak=D["guides"][w][0], entries=len(idx), **{n: float(np.mean(v)) for n, v in kk.items()}))
    return dict(names=names, D=Dv, cnt=cnt, k=pd.DataFrame(ks))
def sim_dose(D, law, ktrue, rng, with_strong=False):
    """full-strength guides simulated under one law from each target's most informative weaker guide; returns the data and the weaker guides used"""
    p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pG = (D["kG"] + 0.5) / (D["nG"][:, None] + 1); zG = (_lg(pG) - _lg(p0)) / np.sqrt(1 / ((D["nG"][:, None] + 1) * pG * (1 - pG)) + 1 / ((D["n0"] + 1) * p0 * (1 - p0))); S = dict(D); kh = D["kG_h"].copy(); used = set(); sset = set(D["strong"].values())
    for t in D["targets"]:
        s = D["strong"][t]; cand = [w for w, (_, tg) in enumerate(D["guides"]) if tg == t and w != s]; w = max(cand, key=lambda w_: (np.abs(zG[w_]) >= 3).sum()); used.add(w); lo, hi = dose_range(D, t, pG, p0, with_strong)
        pt = np.clip(DOSE_LAWS[law](p0, pG[w], ktrue, lo, hi), EPS, 1 - EPS); kh[s] = rng.binomial(D["nG_h"][s][:, None].astype(int), pt[None, :]); kh[w] = rng.binomial(D["nG_h"][w][:, None].astype(int), pG[w][None, :])
    S["kG_h"] = kh.astype(float); S["kG"] = S["kG_h"].sum(1); S["k0"] = rng.binomial(int(D["n0"]), p0).astype(float); return S, used

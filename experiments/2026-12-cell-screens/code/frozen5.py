
import numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.special import gammaln
EPS = 1e-4; MARG = 0.02; SEEDF = 20261219; RANGE_MIN_CELLS = 50; M_DRAWS = 24; FLOOR = "noise floor (own other half)"
_lg = lambda p: np.log(p / (1 - p)); _ex = lambda x: 1 / (1 + np.exp(-x)); _as = lambda p: np.arcsin(np.sqrt(p))
def load_sums(path):
    z0 = np.load(path, allow_pickle=True); return {k: (z0[k].astype(str) if z0[k].dtype.kind in "OU" else z0[k]) for k in z0.files}
def pt(k, n): return (k + 0.5) / (n + 1)
def zscore(k, n, k0, n0): p, q = pt(k, n), pt(k0, n0); return (_lg(p) - _lg(q)) / np.sqrt(1 / ((n + 1) * p * (1 - p)) + 1 / ((n0 + 1) * q * (1 - q)))
def draws(k, n, rng): return rng.beta(k + 0.5, n - k + 0.5, size=(M_DRAWS,) + np.shape(k))
def score(k, n, P):
    """minus twice the log of the predictive probability of k out of n, averaged over draws of the inputs: sampling noise in every input is carried through"""
    P = np.clip(P, EPS, 1 - EPS); lp = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) + k * np.log(P) + (n - k) * np.log1p(-P); m = lp.max(0); return -2 * (m + np.log(np.exp(lp - m).mean(0)))
def own_logodds(p0, a, b, lo, hi):
    w = np.maximum(hi - lo, 1e-6); q = lambda x: np.clip((x - lo) / w, MARG, 1 - MARG); return lo + _ex(_lg(q(a)) + _lg(q(b)) - _lg(q(p0))) * w
def indep_action(p0, a, b, lo, hi):
    def step(p, x):
        up = x > p0; fr = np.clip(np.where(up, (x - p0) / np.maximum(hi - p0, 1e-9), (p0 - x) / np.maximum(p0 - lo, 1e-9)), 0, 1); return np.where(up, hi - (hi - p) * (1 - fr), lo + (p - lo) * (1 - fr))
    return 0.5 * (step(step(p0, a), b) + step(step(p0, b), a))
PRIMARY = "independent action within own range"
PAIR_LAWS = {"raw additive": lambda p0, a, b, lo, hi: a + b - p0, "arcsine additive": lambda p0, a, b, lo, hi: np.sin(np.clip(_as(a) + _as(b) - _as(p0), 0, np.pi / 2)) ** 2, "log-odds additive on 0 to 1": lambda p0, a, b, lo, hi: _ex(_lg(a) + _lg(b) - _lg(p0)),
             "larger single effect alone": lambda p0, a, b, lo, hi: np.where(np.abs(_lg(a) - _lg(p0)) >= np.abs(_lg(b) - _lg(p0)), a, b), "independent action on 0 to 1": lambda p0, a, b, lo, hi: indep_action(p0, a, b, 0.0, 1.0),
             "log-odds additive within own range": own_logodds, PRIMARY: indep_action}
PAIR_MUST_BEAT = ["raw additive", "log-odds additive on 0 to 1", "larger single effect alone"]
def build_pairs(z, ctrl, singles, pairs, perturbed):
    gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); ci = np.array([gi[c] for c in ctrl]); k0h = np.stack([Sd[2 * ci + h].sum(0) for h in (0, 1)]).astype(float); n0h = np.array([Nt[2 * ci + h].sum() for h in (0, 1)])
    si = np.array([gi[s] for s, _ in singles]); di = np.array([gi[p[0]] for p in pairs]); p0 = pt(k0h.sum(0), n0h.sum()); gm = (p0 > 0.05) & (p0 < 0.95) & ~np.isin(z["genes"], sorted(perturbed))
    if "gene_ok" in z: gm &= z["gene_ok"].astype(bool)
    return dict(k0h=k0h[:, gm], n0h=n0h, kSh=np.stack([Sd[2 * si], Sd[2 * si + 1]], 1).astype(float)[:, :, gm], nSh=np.stack([Nt[2 * si], Nt[2 * si + 1]], 1), kD=np.stack([Sd[2 * di], Sd[2 * di + 1]], 1).astype(float)[:, :, gm], nD=np.stack([Nt[2 * di], Nt[2 * di + 1]], 1),
                pidx=np.array([[p[1], p[2]] for p in pairs]), gmask=gm, pair_names=[p[0] for p in pairs], single_names=[s[0] for s in singles])
def run_pairs(D, zmin=3.0, seed=0, ranges=None):
    """entries are chosen on one half of each input's cells and the inputs are estimated on the other half (both ways round); every law is scored by its predictive probability of the pair's own cells"""
    rng = np.random.default_rng([SEEDF, 3, seed]); names = list(PAIR_LAWS) + [FLOOR]; nP = len(D["pidx"]); Dv = np.zeros((3, nP, len(names))); cnt = np.zeros((3, nP)); num = np.zeros((2, nP)); den = np.zeros((2, nP)); kD, nD = D["kD"], D["nD"]
    for f in (0, 1):
        e = 1 - f; zS = zscore(D["kSh"][:, f], D["nSh"][:, f][:, None], D["k0h"][f], D["n0h"][f]); p0e = pt(D["k0h"][e], D["n0h"][e]); pSe = pt(D["kSh"][:, e], D["nSh"][:, e][:, None]); big = D["nSh"][:, e] >= RANGE_MIN_CELLS / 2; pSs = pt(D["kSh"][:, f], D["nSh"][:, f][:, None]); p0s = pt(D["k0h"][f], D["n0h"][f])
        for i, (a, b) in enumerate(D["pidx"]):
            sel = np.flatnonzero((np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin))
            if len(sel) == 0: continue
            if ranges is None:
                lo = np.minimum(np.minimum(pSe[a], pSe[b]), p0e); hi = np.maximum(np.maximum(pSe[a], pSe[b]), p0e)
                if big.any(): lo = np.minimum(lo, pSe[big].min(0)); hi = np.maximum(hi, pSe[big].max(0))
            else: lo, hi = ranges[i]
            lo, hi = lo[sel], hi[sel]; d0 = draws(D["k0h"][e][sel], D["n0h"][e], rng); da = draws(D["kSh"][a, e][sel], D["nSh"][a, e], rng); db = draws(D["kSh"][b, e][sel], D["nSh"][b, e], rng); dev = np.zeros((len(names), len(sel)))
            for j, fn in enumerate(PAIR_LAWS.values()): P = fn(d0, da, db, lo, hi); dev[j] = 0.5 * (score(kD[i, 0][sel], nD[i, 0], P) + score(kD[i, 1][sel], nD[i, 1], P))
            dev[-1] = 0.5 * (score(kD[i, 0][sel], nD[i, 0], draws(kD[i, 1][sel], nD[i, 1], rng)) + score(kD[i, 1][sel], nD[i, 1], draws(kD[i, 0][sel], nD[i, 0], rng)))
            same = np.sign(pSs[a][sel] - p0s[sel]) == np.sign(pSs[b][sel] - p0s[sel])
            for r, m in enumerate((np.ones(len(sel), bool), same, ~same)): Dv[r, i] += dev[:, m].sum(1); cnt[r, i] += m.sum()
            pD = pt(kD[i].sum(0)[sel], nD[i].sum()); ob = _lg(pD) - _lg(p0e[sel]); sme = (_lg(pSe[a][sel]) - _lg(p0e[sel])) + (_lg(pSe[b][sel]) - _lg(p0e[sel])); sms = (_lg(pSs[a][sel]) - _lg(p0s[sel])) + (_lg(pSs[b][sel]) - _lg(p0s[sel]))
            for r, m in enumerate((same, ~same)): num[r, i] += (ob * sms)[m].sum(); den[r, i] += (sme * sms)[m].sum()
    return dict(names=names, D=Dv, cnt=cnt, num=num, den=den)
def table(Dv, cnt, names, ref, nboot=2000, seed=0):
    nU = len(cnt); bi = np.random.default_rng([SEEDF, 5, seed]).integers(0, nU, (nboot, nU)); r = names.index(ref); m = Dv.sum(0) / max(cnt.sum(), 1); mb = Dv[bi].sum(1) / np.maximum(cnt[bi].sum(1), 1)[:, None]; rows = []
    for j, n in enumerate(names): db = mb[:, j] - mb[:, r]; rows.append(dict(law=n, misfit=m[j], minus_primary=m[j] - m[r], lo=np.percentile(db, 2.5), hi=np.percentile(db, 97.5)))
    return pd.DataFrame(rows)
def slopes(R, nboot=2000, seed=0):
    nU = R["num"].shape[1]; bi = np.random.default_rng([SEEDF, 6, seed]).integers(0, nU, (nboot, nU)); out = {}
    for k, nm in enumerate(("same way", "opposite ways")):
        b = R["num"][k][bi].sum(1) / R["den"][k][bi].sum(1); out[nm] = (float(R["num"][k].sum() / R["den"][k].sum()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5)))
    return out
def verdict(T, must_beat):
    s = T.set_index("law"); st = {n: ("primary better" if s.loc[n, "lo"] > 0 else "rival better" if s.loc[n, "hi"] < 0 else "not separated") for n in must_beat}
    return ("REFUTED" if any(v == "rival better" for v in st.values()) else "CONFIRMED" if all(v == "primary better" for v in st.values()) else "undecided"), st
def sim_pairs(D, law, rng):
    """pairs simulated under one law from the real untreated cells and inputs (their pooled values taken as the truth), with fresh sampling noise in every half of every input"""
    p0 = pt(D["k0h"].sum(0), D["n0h"].sum()); pS = pt(D["kSh"].sum(1), D["nSh"].sum(1)[:, None]); big = D["nSh"].sum(1) >= RANGE_MIN_CELLS; S = dict(D); ptr = np.empty((len(D["pidx"]), len(p0)))
    for i, (a, b) in enumerate(D["pidx"]):
        lo = np.minimum(np.minimum(pS[a], pS[b]), p0); hi = np.maximum(np.maximum(pS[a], pS[b]), p0)
        if big.any(): lo = np.minimum(lo, pS[big].min(0)); hi = np.maximum(hi, pS[big].max(0))
        ptr[i] = np.clip(PAIR_LAWS[law](p0, pS[a], pS[b], lo, hi), EPS, 1 - EPS)
    S["k0h"] = rng.binomial(D["n0h"][:, None].astype(int), p0[None, :]).astype(float); S["kSh"] = rng.binomial(D["nSh"][:, :, None].astype(int), pS[:, None, :]).astype(float); S["kD"] = rng.binomial(D["nD"][:, :, None].astype(int), ptr[:, None, :]).astype(float); return S
# ---- dose: the same push at two strengths
def _ia_dose(p0, w, k, lo, hi):
    up = w > p0; fu = np.clip((hi - w) / np.maximum(hi - p0, 1e-9), 0, 1); fd = np.clip((w - lo) / np.maximum(p0 - lo, 1e-9), 0, 1); return np.where(up, hi - (hi - p0) * fu ** k, lo + (p0 - lo) * fd ** k)
def _lo_dose(p0, w, k, lo, hi):
    wd = np.maximum(hi - lo, 1e-6); q = lambda x: np.clip((x - lo) / wd, MARG, 1 - MARG); return lo + _ex(_lg(q(p0)) + k * (_lg(q(w)) - _lg(q(p0)))) * wd
DOSE_LAWS = {"raw share (flat)": lambda p0, w, k, lo, hi: p0 + k * (w - p0), "arcsine": lambda p0, w, k, lo, hi: np.sin(np.clip(_as(p0) + k * (_as(w) - _as(p0)), 0, np.pi / 2)) ** 2, "log-odds on 0 to 1": lambda p0, w, k, lo, hi: _ex(_lg(p0) + k * (_lg(w) - _lg(p0))),
             "independent action on 0 to 1": lambda p0, w, k, lo, hi: _ia_dose(p0, w, k, 0.0, 1.0), "log-odds within own range": _lo_dose, PRIMARY: _ia_dose}
DOSE_MUST_BEAT = ["raw share (flat)", "log-odds on 0 to 1"]; SAME = "same as the weaker guide (no dose effect)"
def build_dose(z, ctrl, guides, strong, perturbed):
    gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); ci = np.array([gi[c] for c in ctrl]); k0h = np.stack([Sd[2 * ci + h].sum(0) for h in (0, 1)]).astype(float); n0h = np.array([Nt[2 * ci + h].sum() for h in (0, 1)]); p0 = pt(k0h.sum(0), n0h.sum())
    gm = (p0 > 0.05) & (p0 < 0.95) & ~np.isin(z["genes"], sorted(perturbed)); xi = np.array([gi[g] for g, _ in guides])
    return dict(k0h=k0h[:, gm], n0h=n0h, kGh=np.stack([Sd[2 * xi], Sd[2 * xi + 1]], 1).astype(float)[:, :, gm], nGh=np.stack([Nt[2 * xi], Nt[2 * xi + 1]], 1), guides=guides, strong=strong, targets=sorted(strong), gmask=gm)
def dose_range(D, t, with_strong=True):
    p0 = pt(D["k0h"].sum(0), D["n0h"].sum()); pG = pt(D["kGh"].sum(1), D["nGh"].sum(1)[:, None]); sset = set(D["strong"].values()); oth = np.array([(tg != t) and (D["nGh"][j].sum() >= RANGE_MIN_CELLS) and (with_strong or j not in sset) for j, (_, tg) in enumerate(D["guides"])])
    return np.minimum(pG[oth].min(0), p0), np.maximum(pG[oth].max(0), p0)
def run_dose(D, zmin=3.0, with_strong=True, min_entries=20, only=None, seed=0):
    rng = np.random.default_rng([SEEDF, 4, seed]); names = list(DOSE_LAWS) + [SAME, FLOOR]; T_ = D["targets"]; Dv = np.zeros((len(T_), len(names))); cnt = np.zeros(len(T_)); ks = []
    for ti, t in enumerate(T_):
        s = D["strong"][t]; lo_, hi_ = dose_range(D, t, with_strong); ks_, ns_ = D["kGh"][s].sum(0), D["nGh"][s].sum()
        for w, (_, tg) in enumerate(D["guides"]):
            if tg != t or w == s or (only is not None and w not in only): continue
            for f in (0, 1):
                e = 1 - f; idx = np.flatnonzero(np.abs(zscore(D["kGh"][w, f], D["nGh"][w, f], D["k0h"][f], D["n0h"][f])) >= zmin)
                if len(idx) < min_entries: continue
                d0 = draws(D["k0h"][e][idx], D["n0h"][e], rng); dw = draws(D["kGh"][w, e][idx], D["nGh"][w, e], rng); lo, hi = lo_[idx], hi_[idx]; fold = np.random.default_rng([SEEDF, 7, w, f]).permutation(len(idx)) % 2; dev = np.zeros((len(names), len(idx))); kk = {}
                for j, (nm, fn) in enumerate(DOSE_LAWS.items()):
                    for fd in (0, 1):
                        tr, te = fold != fd, fold == fd; kb = minimize_scalar(lambda k: score(ks_[idx][tr], ns_, fn(d0[:, tr], dw[:, tr], k, lo[tr], hi[tr])).sum(), bounds=(0.0, 30.0), method="bounded").x
                        P = fn(d0[:, te], dw[:, te], kb, lo[te], hi[te]); dev[j, te] = 0.5 * (score(D["kGh"][s, 0][idx][te], D["nGh"][s, 0], P) + score(D["kGh"][s, 1][idx][te], D["nGh"][s, 1], P)); kk.setdefault(nm, []).append(kb)
                dev[-2] = 0.5 * (score(D["kGh"][s, 0][idx], D["nGh"][s, 0], dw) + score(D["kGh"][s, 1][idx], D["nGh"][s, 1], dw))
                dev[-1] = 0.5 * (score(D["kGh"][s, 0][idx], D["nGh"][s, 0], draws(D["kGh"][s, 1][idx], D["nGh"][s, 1], rng)) + score(D["kGh"][s, 1][idx], D["nGh"][s, 1], draws(D["kGh"][s, 0][idx], D["nGh"][s, 0], rng)))
                Dv[ti] += dev.sum(1); cnt[ti] += len(idx); ks.append(dict(target=t, weak=D["guides"][w][0], entries=len(idx), **{n: float(np.mean(v)) for n, v in kk.items()}))
    return dict(names=names, D=Dv, cnt=cnt, k=pd.DataFrame(ks))
def sim_dose(D, law, ktrue, rng, with_strong=False):
    p0 = pt(D["k0h"].sum(0), D["n0h"].sum()); pG = pt(D["kGh"].sum(1), D["nGh"].sum(1)[:, None]); zG = zscore(D["kGh"].sum(1), D["nGh"].sum(1)[:, None], D["k0h"].sum(0), D["n0h"].sum()); S = dict(D); kh = D["kGh"].copy(); used = set()
    for t in D["targets"]:
        s = D["strong"][t]; cand = [w for w, (_, tg) in enumerate(D["guides"]) if tg == t and w != s]; w = max(cand, key=lambda w_: (np.abs(zG[w_]) >= 3).sum()); used.add(w); lo, hi = dose_range(D, t, with_strong)
        kh[s] = rng.binomial(D["nGh"][s][:, None].astype(int), np.clip(DOSE_LAWS[law](p0, pG[w], ktrue, lo, hi), EPS, 1 - EPS)[None, :]); kh[w] = rng.binomial(D["nGh"][w][:, None].astype(int), pG[w][None, :])
    S["kGh"] = kh.astype(float); S["k0h"] = rng.binomial(D["n0h"][:, None].astype(int), p0[None, :]).astype(float); return S, used

# ---- set-ups for the three independent screens
def setup_crispri_pairs(MV):
    z = load_sums(MV / "exp6_sums.npz"); ci = pd.read_csv(MV / "exp6_cells.csv"); gene_of = {**{"SA:" + a: g for a, g in ci.groupby("A").gene_A.first().items()}, **{"SB:" + b: g for b, g in ci.groupby("B").gene_B.first().items()}}; clean = lambda g: g.replace("_2", "")
    sg = [g for g in z["groups"] if g[:3] in ("SA:", "SB:")]; sx = {g: i for i, g in enumerate(sg)}; pairs = [(g, sx["SA:" + g[2:].split("|")[0]], sx["SB:" + g[2:].split("|")[1]]) for g in z["groups"] if g.startswith("D:") and "SA:" + g[2:].split("|")[0] in sx and "SB:" + g[2:].split("|")[1] in sx]
    return build_pairs(z, ["control"], [(g, {clean(gene_of[g])}) for g in sg], pairs, {clean(v) for v in gene_of.values()})
def setup_dose(MV):
    zj = load_sums(MV / "jost_sums.npz"); gt = pd.read_csv(MV / "jost_guides.csv"); guides = [("G:" + r.sg, r.gene) for r in gt.itertuples()]; strong = {t: [i for i, (g, tg) in enumerate(guides) if tg == t and g.endswith("_00")][0] for t in sorted(set(gt.gene))}
    return build_dose(zj, ["control"], guides, strong, set(gt.gene))
def setup_three_genes(MV):
    """one set-up per lane: three true pairs from singles, and the triple from each pair plus the third single; a gene's range is taken over every other group in the screen"""
    z = load_sums(MV / "adamson_sums.npz"); gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); out = []; G3 = ["ATF6", "IRE1", "PERK"]; name = lambda s: "+".join(sorted(s))
    for lane in sorted({g.split("@")[1] for g in z["groups"]}):
        ins = [(f"{g}@{lane}", {g}) for g in G3] + [(f"{name([a, b])}@{lane}", {a, b}) for a, b in (("ATF6", "IRE1"), ("ATF6", "PERK"), ("IRE1", "PERK"))]; ix = {n: i for i, (n, _) in enumerate(ins)}; units = []
        for a, b in (("ATF6", "IRE1"), ("ATF6", "PERK"), ("IRE1", "PERK")):
            units.append((f"{name([a, b])}@{lane}", ix[f"{a}@{lane}"], ix[f"{b}@{lane}"])); c = [g for g in G3 if g not in (a, b)][0]; units.append((f"{name(G3)}@{lane}", ix[f"{name([a, b])}@{lane}"], ix[f"{c}@{lane}"]))
        D = build_pairs(z, [f"ctrl@{lane}"], ins, units, {"ATF6", "ERN1", "EIF2AK3"}); pall = pt(Sd[0::2] + Sd[1::2], (Nt[0::2] + Nt[1::2])[:, None])[:, D["gmask"]]; rg = []
        for u in units: m = np.array([g != u[0] for g in z["groups"]]); rg.append((pall[m].min(0), pall[m].max(0)))
        out.append((lane, D, rg, ["pair from two singles" if "+" not in ins[u[1]][0].split("@")[0] else "triple from a pair and a single" for u in units]))
    return out

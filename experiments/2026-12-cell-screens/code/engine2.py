
import numpy as np, pandas as pd
EPS = 1e-4; MARG = 0.02; SEEDE = 20261216; FLOOR = "noise floor (the pair's own other half)"
_lg = lambda p: np.log(p / (1 - p)); _ex = lambda x: 1 / (1 + np.exp(-x)); _cl = lambda p: np.log(-np.log1p(-p)); _as = lambda p: np.arcsin(np.sqrt(p))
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
LAWS = {"raw additive": lambda p0, a, b, R: a + b - p0, "arcsine additive": lambda p0, a, b, R: np.sin(np.clip(_as(a) + _as(b) - _as(p0), 0, np.pi / 2)) ** 2,
        "log-odds additive on 0 to 1": lambda p0, a, b, R: _ex(_lg(a) + _lg(b) - _lg(p0)), "log-rate additive": lambda p0, a, b, R: -np.expm1(-np.exp(_cl(a) + _cl(b) - _cl(p0))),
        "larger single effect alone": lambda p0, a, b, R: np.where(np.abs(_lg(a) - _lg(p0)) >= np.abs(_lg(b) - _lg(p0)), a, b), "independent action on 0 to 1": lambda p0, a, b, R: indep_action(p0, a, b, 0.0, 1.0),
        "log-odds additive within own range (other singles)": lambda p0, a, b, R: own_logodds(p0, a, b, R["lo_o"], R["hi_o"]), "independent action within own range (other singles)": lambda p0, a, b, R: indep_action(p0, a, b, R["lo_o"], R["hi_o"]),
        "log-odds additive within own range (all singles)": lambda p0, a, b, R: own_logodds(p0, a, b, R["lo_a"], R["hi_a"]), "independent action within own range (all singles)": lambda p0, a, b, R: indep_action(p0, a, b, R["lo_a"], R["hi_a"])}
def build(z, ctrl, singles, pairs, perturbed):
    """ctrl: control group names; singles: list of (group name, set of perturbed genes); pairs: list of (group name, index of single A, index of single B)"""
    gi = {g: i for i, g in enumerate(z["groups"])}; Sd, Nt = z["S_det"], z["Nthin"].astype(float); ci = np.array([gi[c] for c in ctrl]); k0 = (Sd[2 * ci] + Sd[2 * ci + 1]).sum(0).astype(float); n0 = float((Nt[2 * ci] + Nt[2 * ci + 1]).sum())
    si = np.array([gi[s] for s, _ in singles]); di = np.array([gi[p[0]] for p in pairs]); p0 = (k0 + 0.5) / (n0 + 1); gm = (p0 > 0.05) & (p0 < 0.95) & ~np.isin(z["genes"], sorted(perturbed))
    return dict(k0=k0[gm], n0=n0, kS=(Sd[2 * si] + Sd[2 * si + 1]).astype(float)[:, gm], nS=Nt[2 * si] + Nt[2 * si + 1], kD=np.stack([Sd[2 * di], Sd[2 * di + 1]], 1).astype(float)[:, :, gm], nD=np.stack([Nt[2 * di], Nt[2 * di + 1]], 1),
                pidx=np.array([[p[1], p[2]] for p in pairs]), sgenes=[s[1] for s in singles], gmask=gm, pair_names=[p[0] for p in pairs])
def run_pairs(D, zmin=3.0, laws=None):
    laws = LAWS if laws is None else laws; p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pS = (D["kS"] + 0.5) / (D["nS"][:, None] + 1); zS = (_lg(pS) - _lg(p0)) / np.sqrt(1 / ((D["nS"][:, None] + 1) * pS * (1 - pS)) + 1 / ((D["n0"] + 1) * p0 * (1 - p0)))
    names = list(laws) + [FLOOR]; nP = len(D["pidx"]); Dv = np.zeros((3, nP, len(names))); cnt = np.zeros((3, nP)); num = np.zeros((2, nP)); den = np.zeros((2, nP)); lo_a = np.minimum(pS.min(0), p0); hi_a = np.maximum(pS.max(0), p0); kD, nD = D["kD"], D["nD"]
    for i, (a, b) in enumerate(D["pidx"]):
        ga = D["sgenes"][a] | D["sgenes"][b]; oth = np.array([len(s & ga) == 0 for s in D["sgenes"]]); lo_o = np.minimum(pS[oth].min(0), p0) if oth.any() else p0; hi_o = np.maximum(pS[oth].max(0), p0) if oth.any() else p0
        R = dict(lo_o=lo_o, hi_o=hi_o, lo_a=lo_a, hi_a=hi_a); sel = (np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin); same = np.sign(pS[a] - p0) == np.sign(pS[b] - p0); dev = np.zeros((len(names), len(p0)))
        for j, f in enumerate(laws.values()): ph = f(p0, pS[a], pS[b], R); dev[j] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], ph) + bin_dev(kD[i, 1], nD[i, 1], ph))
        q = (kD[i] + 0.5) / (nD[i][:, None] + 1); dev[-1] = 0.5 * (bin_dev(kD[i, 0], nD[i, 0], q[1]) + bin_dev(kD[i, 1], nD[i, 1], q[0]))
        for r, m in enumerate((sel, sel & same, sel & ~same)): Dv[r, i] = dev[:, m].sum(1); cnt[r, i] = m.sum()
        pD = (kD[i].sum(0) + 0.5) / (nD[i].sum() + 1); ob = _lg(pD) - _lg(p0); sm = (_lg(pS[a]) - _lg(p0)) + (_lg(pS[b]) - _lg(p0))
        for r, m in enumerate((sel & same, sel & ~same)): num[r, i] = (ob * sm)[m].sum(); den[r, i] = (sm ** 2)[m].sum()
    return dict(names=names, D=Dv, cnt=cnt, num=num, den=den)
def table(R, ref, nboot=2000, seed=0):
    nP = R["D"].shape[1]; bi = np.random.default_rng([SEEDE, 5, seed]).integers(0, nP, (nboot, nP)); r = R["names"].index(ref); rows = []
    m = [R["D"][k].sum(0) / max(R["cnt"][k].sum(), 1) for k in range(3)]; mb = R["D"][0][bi].sum(1) / np.maximum(R["cnt"][0][bi].sum(1), 1)[:, None]
    for j, n in enumerate(R["names"]):
        db = mb[:, j] - mb[:, r]; rows.append(dict(law=n, both_singles_act=m[0][j], same_way=m[1][j], opposite_ways=m[2][j], minus_reference=m[0][j] - m[0][r], lo=np.percentile(db, 2.5), hi=np.percentile(db, 97.5)))
    T = pd.DataFrame(rows); sl = {}
    for k, nm in enumerate(("same way", "opposite ways")):
        b = R["num"][k][bi].sum(1) / np.maximum(R["den"][k][bi].sum(1), 1e-12); sl[nm] = (R["num"][k].sum() / max(R["den"][k].sum(), 1e-12), np.percentile(b, 2.5), np.percentile(b, 97.5))
    return T, sl, dict(entries=int(R["cnt"][0].sum()), same=int(R["cnt"][1].sum()), opposite=int(R["cnt"][2].sum()), pairs=int((R["cnt"][0] > 0).sum()))
def sim_pairs(D, law, rng):
    """pairs simulated under one law from the real untreated cells and singles, with fresh sampling noise for every input"""
    p0 = (D["k0"] + 0.5) / (D["n0"] + 1); pS = (D["kS"] + 0.5) / (D["nS"][:, None] + 1); lo_a = np.minimum(pS.min(0), p0); hi_a = np.maximum(pS.max(0), p0); pt = np.empty((len(D["pidx"]), len(p0)))
    for i, (a, b) in enumerate(D["pidx"]):
        ga = D["sgenes"][a] | D["sgenes"][b]; oth = np.array([len(s & ga) == 0 for s in D["sgenes"]]); R = dict(lo_o=np.minimum(pS[oth].min(0), p0) if oth.any() else p0, hi_o=np.maximum(pS[oth].max(0), p0) if oth.any() else p0, lo_a=lo_a, hi_a=hi_a); pt[i] = np.clip(LAWS[law](p0, pS[a], pS[b], R), EPS, 1 - EPS)
    S = dict(D); S["k0"] = rng.binomial(int(D["n0"]), p0).astype(float); S["kS"] = rng.binomial(D["nS"][:, None].astype(int), pS).astype(float); S["kD"] = rng.binomial(D["nD"][:, :, None].astype(int), pt[:, None, :]).astype(float); return S

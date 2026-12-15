
import os, re, pathlib, numpy as np, pandas as pd
WD = pathlib.Path(os.environ["CS_WORKDIR"]); C = WD / ".cache"; RES = WD / "results"; G = C / "gap"; MV = C / "mv"
for _f in (MV / "mvlib.py", G / "blib.py", MV / "englib.py", MV / "genelib.py", MV / "proglib.py"): exec(_f.read_text())
LINES = ("Jurkat", "HepG2"); LID = {"HepG2": 0, "Jurkat": 1}
CLASS_RULES = [("ribosome, small subunit", r"^RPS\d+[A-Z]?$|^RPS10-NUDT3$"), ("ribosome, large subunit", r"^RPL\d+[A-Z]?$|^RPLP[012]$"), ("translation initiation", r"^EIF\d"), ("tRNA synthetase", r"^[A-Z]ARS2?$"),
               ("spliceosome", r"^(LSM\d+|PRPF\d+|SF3[AB]\d+|SNRNP\d+|SNRP[A-Z]\d?)$"), ("mediator", r"^MED\d+$"), ("mitochondrial ribosome", r"^MRP[LS]\d+$"), ("DNA replication", r"^(GINS\d|MCM\d|RFC\d)$"),
               ("RNA polymerase", r"^POLR[123][A-Z]$"), ("chaperonin", r"^CCT\d"), ("exosome", r"^EXOSC\d+$"), ("nuclear pore", r"^NUP\d+$"), ("oxidative phosphorylation", r"^(ATP5|COX\d|NDUF)"), ("proteasome", r"^PSM[A-D]\d+$")]
MACHINERY = ("ribosome, small subunit", "translation initiation", "tRNA synthetase", "spliceosome")
def classify(names):
    out = []
    for t in names:
        for c, rx in CLASS_RULES:
            if re.search(rx, t): out.append(c); break
        else: out.append("other")
    return np.array(out)
def prog_inputs(D, B32, chart, d, cols=None, V=None, ctrl=None):
    """control positions and split-half responses on d programs: group-half mean minus the mean of all untreated cells"""
    out = {}
    for ln in LINES:
        cc = (B32[f"ctrl_{chart}_{ln}"][:, :d] if ctrl is None else ctrl[ln][:, :d]).astype(np.float64); N = D[ln]["N"].astype(np.float64); nT = (len(N) - 2) // 2; S = D[ln][f"S_{chart}"]
        gm = ((S if cols is None else S[:, cols]).astype(np.float64) / N[:, None])[:2 * nT] @ (B32[f"V_{chart}"][:, :d] if V is None else V[:, :d]) - cc.mean(0); out[ln] = (cc, gm[0::2], gm[1::2])
    return out["Jurkat"][0], out["HepG2"][0], out["Jurkat"][1], out["Jurkat"][2], out["HepG2"][1], out["HepG2"][2]
def gene_inputs(D, chart, gsel, centre):
    out = []
    for ln in LINES:
        nT = (len(D[ln]["N"]) - 2) // 2; a, b = responses(observables(D[ln], nT)[chart], nT, gsel)
        if centre: a, b = a - a.mean(0), b - b.mean(0)
        out += [a, b]
    return out
def recog_vec(PF, RF):
    Cm = sims(PF, RF, centre=False); n = len(Cm); dg = np.diag(Cm); return 0.5 * ((Cm < dg[None, :]).sum(0) + (Cm < dg[:, None]).sum(1)) / (n - 1)
def bci(v, rng, nb=2000):
    v = np.asarray(v, float); i = rng.integers(0, len(v), (nb, len(v))); return ci(v[i].mean(1))
def pcr_fit(AF, BF, k):
    u, s, vt = np.linalg.svd(AF, full_matrices=False); Vk = vt[:k].T; Z = AF @ Vk; return Vk, np.linalg.solve(Z.T @ Z, Z.T @ BF)
def lin_fit(A, B):
    d = A.shape[1]; return np.linalg.solve(A.T @ A + 1e-6 * np.trace(A.T @ A) / d * np.eye(d), A.T @ B).T
def gene_exponent(D, gsel, kind, centre, BI):
    nT = (len(D["Jurkat"]["N"]) - 2) // 2; R = {}; x = {}
    for ln in LINES:
        o = D[ln]; ob = observables(o, nT)
        if kind == "detection": a, b = responses(ob["detection, raw share"], nT, gsel); p = ((o["S_det"][2 * nT:].sum(0) + 0.5) / (o["Nthin"][2 * nT:].sum() + 1.0))[gsel]; x[ln] = np.log(p * (1 - p))
        else: a, b = responses(ob["expression, raw"], nT, gsel); x[ln] = np.log((o["S_counts"][2 * nT:].sum(0) / o["T"][2 * nT:].sum() * 1e4)[gsel])
        if centre: a, b = a - a.mean(0), b - b.mean(0)
        R[ln] = a * b
    xx = x["HepG2"] - x["Jurkat"]; s, _, _ = binned_exponent(R["Jurkat"], R["HepG2"], xx); sb = binned_exponent(R["Jurkat"], R["HepG2"], xx, idx=BI[:500]); return s, ci(sb)[0], ci(sb)[1]
def mixture(cc, clog, code, half, nT, d=8, strong=2.0):
    cc = cc[:, :d].astype(np.float64); mu = cc.mean(0); W = mpow(np.cov(cc.T), -0.5); cz = (cc - mu) @ W; z = (clog[:, :d].astype(np.float64) - mu) @ W; order = np.argsort(code, kind="stable"); bnd = np.searchsorted(code[order], np.arange(nT + 1)); obs, exp, grp, pool = [], [], [], []
    for a in range(nT):
        ii = order[bnd[a]:bnd[a + 1]]; za, ha = z[ii], half[ii]
        for h in (0, 1):
            A, Bc = za[ha == h], za[ha != h]
            if len(A) < 8 or len(Bc) < 8: continue
            m0 = A.mean(0); u = m0 / np.linalg.norm(m0); t = Bc @ u; tc = cz @ u; m = t.mean() - tc.mean()
            if m >= strong: obs.append(np.mean((t - tc.mean()) < 0.25 * m)); exp.append(np.mean((tc - tc.mean() + m) < 0.25 * m)); grp.append(a); pool.append((t - tc.mean()) / m)
    return np.array(obs), np.array(exp), np.array(grp), (np.concatenate(pool) if pool else np.zeros(0))
def fluct_slopes(ln, Yo, cc, dep):
    n = len(dep); hc = np.random.default_rng([SEED, 701 + LID[ln]]).integers(0, 2, n); dc = dep - dep.mean(); Dm = np.c_[np.ones(n), dc, dc ** 2]; out = []
    for h in (0, 1):
        ix = np.flatnonzero(hc == h); Q, _ = np.linalg.qr(Dm[ix]); r_ = lambda A: A - Q @ (Q.T @ A); Yh = r_(Yo[ix]); vy = (Yh ** 2).sum(0) / (len(ix) - 3); out.append((Yh.T @ r_(cc[ix])) / (len(ix) - 3) / vy[:, None])
    return out
def run_panel(tag, cv_maps):
    """every confirmation endpoint for one half; tag is 'open' or 'sealed'. With cv_maps the fitted maps are trained and scored by 5-fold cross-validation inside the half; otherwise the stored maps (trained on the open half) are applied."""
    tg = pd.read_csv(RES / ("crossline_open_half.csv" if tag == "open" else "crossline_sealed_targets.csv")).target.values; nT = len(tg); nOpen = len(pd.read_csv(RES / "crossline_open_half.csv")); off = 0 if tag == "open" else nOpen
    D = {ln: dict(np.load(MV / f"{tag}_{ln}.npz")) for ln in LINES}; B32 = np.load(MV / "basis32.npz"); FZ = np.load(MV / "frozen_maps.npz"); gsel = FZ["gsel"]; s0, s1 = (301, 302) if tag == "open" else (311, 312)
    folds = np.random.default_rng([SEED, s0]).permutation(nT) % 5; BI = np.random.default_rng([SEED, s1]).integers(0, nT, (2000, nT)); rg = np.random.default_rng([SEED, s1, 9]); rows = []; keep = {}
    def add(endpoint, what, value, lo=np.nan, hi=np.nan, n=nT, role="primary"): rows.append(dict(endpoint=endpoint, role=role, quantity=what, value=float(value), lo=float(lo), hi=float(hi), n=int(n)))
    # gene-level responses and the strong responders
    J1, J2, H1, H2 = gene_inputs(D, "expression, log", gsel, True); aJ, aH, cx = terms(J1, J2, H1, H2); strong = (aJ > np.median(aJ)) & (aH > np.median(aH)) & (aJ > 0) & (aH > 0); keep.update(aJ=aJ, aH=aH, cx=cx, strong=strong)
    # E1, E2, E3 on 8 programs
    P8 = prog_inputs(D, B32, "log", 8); r8, ex8, cur8 = program_spec(*P8, False, folds, BI); r = {(x["carry"], x["ruler"]): x for x in r8}; keep["curve8"] = cur8
    for nm, role in (("own frame, as pasted", "primary"), ("flat copy", "secondary"), ("own frame, geodesic (exponent 1/2)", "secondary"), ("fluctuation-response (exponent 1)", "secondary")):
        add("E1", f"share not carried, {nm}, 8 programs, flat ruler", r[(nm, "flat")]["not_carried"], r[(nm, "flat")]["not_carried_lo"], r[(nm, "flat")]["not_carried_hi"], role=role)
        add("E1", f"shared part, {nm}, 8 programs, flat ruler", r[(nm, "flat")]["shared"], r[(nm, "flat")]["shared_lo"], r[(nm, "flat")]["shared_hi"], role="secondary")
    add("E2", "size exponent, log chart, 8 programs", ex8["exponent"], ex8["exponent_lo"], ex8["exponent_hi"]); add("E2", "size offset, log chart, 8 programs", ex8["offset"], ex8["offset_lo"], ex8["offset_hi"], role="secondary")
    for lab, P, cen_ in (("log chart, 16 programs", prog_inputs(D, B32, "log", 16), False), ("log chart, 8 programs, centred", P8, True), ("square-root chart, 8 programs", prog_inputs(D, B32, "sqrt", 8), False),
                         ("log chart, 707 genes expressed alike in both lines, 8 programs", prog_inputs(D, B32, "log", 8, cols=FZ["alike"], V=FZ["V707"], ctrl={"Jurkat": FZ["c707_Jurkat"], "HepG2": FZ["c707_HepG2"]}), False)):
        _, ex, cur = program_spec(*P, cen_, folds, BI); add("E2", f"size exponent, {lab}", ex["exponent"], ex["exponent_lo"], ex["exponent_hi"], role="secondary"); keep["curve " + lab] = cur
    def paired(P, ruler):
        cJ, cH, a1, a2, b1, b2 = P; SJ, SH = np.cov(cJ.T), np.cov(cH.T); T = mpow(SH, 0.5) @ mpow(SJ, -0.5); Minv = np.linalg.inv(SH) if ruler == "own units" else None; tF = terms(a1, a2, b1, b2, Minv); tO = terms(a1 @ T.T, a2 @ T.T, b1, b2, Minv)
        return summ(*tO)[0] - summ(*tF)[0], ci(summ(*tO, BI)[0] - summ(*tF, BI)[0]), summ(*tO)[1] - summ(*tF)[1], ci(summ(*tO, BI)[1] - summ(*tF, BI)[1]), T, tO
    d_, c_, d2, c2, T8, _ = paired(P8, "flat"); add("E3", "shared part, own frame minus flat copy, 8 programs, flat ruler", d_, *c_); add("E3", "share not carried, own frame minus flat copy, 8 programs, flat ruler", d2, *c2, role="secondary")
    d_, c_, _, _, _, _ = paired(P8, "own units"); add("E3", "shared part, own frame minus flat copy, 8 programs, own-units ruler", d_, *c_, role="secondary")
    P16 = prog_inputs(D, B32, "log", 16); cJ, cH, a1, a2, b1, b2 = P16; d_, c_, _, _, T16o, tO16 = paired(P16, "flat"); add("E3", "shared part, own frame minus flat copy, 16 programs, flat ruler", d_, *c_, role="secondary")
    Lc = np.linalg.cholesky(np.linalg.inv(np.cov(cH.T))); HF = (b1 + b2) / 2 @ Lc; JF = (a1 + a2) / 2; uO = recog_vec(JF @ T16o.T @ Lc, HF); uF = recog_vec(JF @ Lc, HF)
    add("E3", "recognition among strong responders, own frame, 16 programs", uO[strong].mean(), *bci(uO[strong], rg), n=strong.sum(), role="secondary"); add("E3", "recognition among strong responders, flat copy, 16 programs", uF[strong].mean(), *bci(uF[strong], rg), n=strong.sum(), role="secondary")
    add("E3", "recognition among strong responders, own frame minus flat copy, 16 programs", (uO - uF)[strong].mean(), *bci((uO - uF)[strong], rg), n=strong.sum(), role="secondary")
    # E4 fitted maps
    if cv_maps:
        c1, c2_ = np.empty_like(a1), np.empty_like(a2)
        for f in range(5): tr, te = folds != f, folds == f; T = lin_fit(JF[tr], ((b1 + b2) / 2)[tr]); c1[te], c2_[te] = a1[te] @ T.T, a2[te] @ T.T
    else: c1, c2_ = a1 @ FZ["T16"].T, a2 @ FZ["T16"].T
    tL = terms(c1, c2_, b1, b2); sL = summ(*tL); bL = summ(*tL, BI); bO = summ(*tO16, BI); sO = summ(*tO16)
    add("E4", "share not carried, fitted linear map, 16 programs", sL[1], *ci(bL[1])); add("E4", "shared part, fitted linear map, 16 programs", sL[0], *ci(bL[0]), role="secondary")
    add("E4", "shared part, fitted linear map minus own frame, 16 programs", sL[0] - sO[0], *ci(bL[0] - bO[0])); add("E4", "shared part, own frame, 16 programs", sO[0], *ci(bO[0]), role="secondary")
    JFg, HFg = (J1 + J2) / 2, (H1 + H2) / 2
    if cv_maps:
        p1, p2 = np.empty_like(H1), np.empty_like(H2)
        for f in range(5): tr, te = folds != f, folds == f; Vk, Bc = pcr_fit(JFg[tr], HFg[tr], 32); p1[te], p2[te] = (J1[te] @ Vk) @ Bc, (J2[te] @ Vk) @ Bc
    else: p1, p2 = (J1 @ FZ["pcr_V"]) @ FZ["pcr_B"], (J2 @ FZ["pcr_V"]) @ FZ["pcr_B"]
    tG = terms(p1, p2, H1, H2); sG = summ(*tG); bG = summ(*tG, BI); sF = summ(aJ, aH, cx); bF = summ(aJ, aH, cx, BI)
    add("E4", "shared part, fitted map with 32 modes, gene level", sG[0], *ci(bG[0]), role="secondary"); add("E4", "share not carried, fitted map with 32 modes, gene level", sG[1], *ci(bG[1]), role="secondary")
    add("E4", "shared part, flat copy, gene level", sF[0], *ci(bF[0]), role="secondary"); add("E4", "share not carried, flat copy, gene level", sF[1], *ci(bF[1]), role="secondary")
    # E5 classes
    cls = classify(tg); keep["cls"] = cls; mach = np.isin(cls, MACHINERY); oth = cls == "other"; lrg = cls == "ribosome, large subunit"
    def grp(m): i = np.flatnonzero(m); v = float(summ(aJ[i], aH[i], cx[i])[0]); bi = i[rg.integers(0, len(i), (2000, len(i)))]; return v, summ(aJ, aH, cx, bi)[0]
    vm, bm = grp(mach); vo, bo = grp(oth); add("E5", "shared part, translation and splicing machinery, gene level", vm, *ci(bm), n=mach.sum(), role="secondary"); add("E5", "shared part, unclassified knockdowns, gene level", vo, *ci(bo), n=oth.sum(), role="secondary")
    add("E5", "shared part, machinery minus unclassified, gene level", vm - vo, *ci(bm - bo), n=mach.sum())
    if lrg.sum() >= 5: vl, bl = grp(lrg); add("E5", "shared part, large-subunit ribosome minus unclassified, gene level", vl - vo, *ci(bl - bo), n=lrg.sum(), role="secondary")
    for cname in sorted(set(cls)):
        m = cls == cname
        if m.sum() >= 6 and cname != "other": v, b = grp(m); add("E5", f"shared part, {cname}, gene level", v, *ci(b), n=m.sum(), role="descriptive")
    # E6 chart exponents at gene level
    for kind, lab in (("detection", "detection share (0 raw share, 1/2 arcsine, 1 log-odds)"), ("expression", "expression counts (0 additive, 1/2 square root, 1 fold change)")):
        s, lo, hi = gene_exponent(D, gsel, kind, False, BI); add("E6", f"chart exponent, {lab}", s, lo, hi); s, lo, hi = gene_exponent(D, gsel, kind, True, BI); add("E6", f"chart exponent, gene-specific part, {lab}", s, lo, hi, role="secondary")
    # E7 recognition at gene level
    u = recog_vec(JFg, HFg); add("E7", "recognition of the matched knockdown among all, gene level", u.mean(), *bci(u, rg)); add("E7", "recognition among strong responders, gene level", u[strong].mean(), *bci(u[strong], rg), n=strong.sum(), role="secondary")
    add("E7", "strong responders (count)", strong.sum(), role="descriptive")
    # E8 shift together or switch
    for ln in LINES:
        ob, ex_, gr, pool = mixture(B32[f"ctrl_log_{ln}"], D[ln]["cell_log"], D[ln]["cell_code"], D[ln]["cell_half"], nT); keep["pool_" + ln] = pool
        add("E8", f"cells left near the untreated state in strongly shifted groups, observed minus expected, {ln}", (ob - ex_).mean(), *bci(ob - ex_, rg), n=len(ob)); add("E8", f"cells left near the untreated state, observed, {ln}", ob.mean(), n=len(ob), role="descriptive"); add("E8", f"cells left near the untreated state, expected if all shift, {ln}", ex_.mean(), n=len(ob), role="descriptive")
    # E9 resting fluctuation against response, 32 programs, own units
    tgf = {ln: np.load(MV / ("targets_%s.npz" % ln if tag == "open" else "targets_sealed_%s.npz" % ln)) for ln in LINES}; TG0 = {ln: np.load(MV / f"targets_{ln}.npz") for ln in LINES}; fo = {}; pr = {}; V32 = B32["V_log"].astype(np.float64)
    for ln in LINES: found = TG0[ln]["found"]; fo[ln] = found[off:off + nT]
    fb = fo["Jurkat"] & fo["HepG2"]
    if fb.sum() > 20:
        bi = rg.integers(0, fb.sum(), (2000, fb.sum()))
        for ln in LINES:
            found = TG0[ln]["found"]; cm = np.cumsum(found) - 1; Yo = TG0[ln]["ctrl_Y"][:, cm[off:off + nT][fb]].astype(np.float64); cc = B32[f"ctrl_log_{ln}"].astype(np.float64); dep = np.load(G / f"ctrl_depth_{ln}.npy").astype(np.float64)
            St = tgf[ln]["S_target"].astype(np.float64); Nt = tgf[ln]["N"].astype(np.float64); ar = np.arange(nT); kdm = (St[0::2][ar, ar] + St[1::2][ar, ar]) / (Nt[0::2] + Nt[1::2]); dy = kdm[fb] - Yo.mean(0); sl = fluct_slopes(ln, Yo, cc, dep)
            N = D[ln]["N"].astype(np.float64); gm = (D[ln]["S_log"].astype(np.float64) / N[:, None])[:2 * nT] @ V32 - cc.mean(0); R1, R2 = gm[0::2][fb], gm[1::2][fb]; P1, P2 = sl[0] * dy[:, None], sl[1] * dy[:, None]; cen = lambda a: a - a.mean(0)
            t_ = terms(cen(P1), cen(P2), cen(R1), cen(R2), np.linalg.inv(np.cov(cc.T))); add("E9", f"shared part, own resting fluctuation against own response, 32 programs, own units, {ln}", summ(*t_)[0], *ci(summ(*t_, bi)[0]), n=fb.sum())
    return pd.DataFrame(rows), keep

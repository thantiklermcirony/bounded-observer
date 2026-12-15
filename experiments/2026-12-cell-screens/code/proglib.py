
import numpy as np
def program_spec(cJ, cH, J1, J2, H1, H2, centre, folds, BI, partH=None, partJ=None, mov=None, seed=None):
    """group-mean analysis on d programs: cJ, cH control coordinates (cells x d); J1..H2 split-half responses (knockdowns x d) in the same coordinates.
    Returns one row per carry-over rule and ruler, and the size exponent along the joint programs."""
    d = cJ.shape[1]; SJ, SH = np.cov(cJ.T), np.cov(cH.T); SJh, SJih, SHh, SHi = mpow(SJ, 0.5), mpow(SJ, -0.5), mpow(SH, 0.5), np.linalg.inv(SH)
    lam, U = np.linalg.eigh(SJih @ SH @ SJih); Vg = SJih @ U; Tg = lambda g_: SJh @ ((U * lam ** g_) @ U.T) @ SJih
    a1, a2, b1, b2 = (J1, J2, H1, H2) if not centre else (J1 - J1.mean(0), J2 - J2.mean(0), H1 - H1.mean(0), H2 - H2.mean(0)); JF, HF = (a1 + a2) / 2, (b1 + b2) / 2
    fixed = {"flat copy": np.eye(d), "own frame, as pasted": SHh @ SJih, "own frame, geodesic (exponent 1/2)": Tg(0.5), "fluctuation-response (exponent 1)": Tg(1.0)}
    Tfit = {"own frame, best rotation (fitted)": [], "best linear map (fitted)": []}
    for f in range(5):
        tr = folds != f; A_, B_ = JF[tr], HF[tr]; u_, s_, vt_ = np.linalg.svd((B_ @ mpow(SH, -0.5)).T @ (A_ @ SJih)); Tfit["own frame, best rotation (fitted)"].append(SHh @ (u_ @ vt_) @ SJih)
        Tfit["best linear map (fitted)"].append(np.linalg.solve(A_.T @ A_ + 1e-6 * np.trace(A_.T @ A_) / d * np.eye(d), A_.T @ B_).T)
    rows = []
    for tname in list(fixed) + list(Tfit):
        if tname in fixed: c1, c2 = a1 @ fixed[tname].T, a2 @ fixed[tname].T
        else:
            c1, c2 = np.empty_like(a1), np.empty_like(a2)
            for f in range(5): te = folds == f; c1[te], c2[te] = a1[te] @ Tfit[tname][f].T, a2[te] @ Tfit[tname][f].T
        for mname, Minv in (("flat", None), ("own units", SHi)):
            aJ, aH, cx = terms(c1, c2, b1, b2, Minv); r_ = summ(aJ, aH, cx); rb = summ(aJ, aH, cx, BI); row = dict(carry=tname, ruler=mname, shared=float(r_[0]), shared_lo=ci(rb[0])[0], shared_hi=ci(rb[0])[1], not_carried=float(r_[1]), not_carried_lo=ci(rb[1])[0], not_carried_hi=ci(rb[1])[1])
            if partH is not None: row["recognition_movers"] = auc_sim(-dist2((c1 + c2) / 2, HF, Minv), partH, partJ, seed, mov)[0]
            rows.append(row)
    gJ1, gJ2, gH1, gH2 = a1 @ Vg, a2 @ Vg, b1 @ Vg, b2 @ Vg; PJ_, PH_ = gJ1 * gJ2, gH1 * gH2
    def slope(A2J, A2H):
        ok = (A2J > 0) & (A2H > 0)
        if ok.sum() < 3: return np.nan, np.nan, int(ok.sum())
        cf = np.polyfit(np.log(lam[ok]), 0.5 * np.log(A2H[ok] / A2J[ok]), 1); return float(cf[0]), float(cf[1]), int(ok.sum())
    g0, i0, npts = slope(PJ_.mean(0), PH_.mean(0)); sb = np.array([slope(PJ_[i].mean(0), PH_[i].mean(0))[:2] for i in BI[:1000]])
    ex = dict(spread_ratio_min=float(lam.min()), spread_ratio_max=float(lam.max()), exponent=g0, exponent_lo=ci(sb[:, 0])[0], exponent_hi=ci(sb[:, 0])[1], offset=i0, offset_lo=ci(sb[:, 1])[0], offset_hi=ci(sb[:, 1])[1], points=npts)
    return rows, ex, dict(lam=lam, A2J=PJ_.mean(0), A2H=PH_.mean(0))

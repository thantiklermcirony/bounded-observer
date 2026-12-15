
XG = np.arange(-12.0, 12.0001, 0.005); QG = 1.0 / (1.0 + np.exp(-XG))
def chart(gb, ga):
    """chart whose slope is q**(-gb) * (1-q)**(-ga): gb weighs the bound behind the push (q=0), ga the bound ahead (q=1); tabulated on a log-odds grid"""
    f = QG ** (1 - gb) * (1 - QG) ** (1 - ga); return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(XG))])
def compose(g, q0, qa, qb):
    G = lambda q: np.interp(_lg(np.clip(q, 1e-5, 1 - 1e-5)), XG, g); return _ex(np.interp(np.clip(G(qa) + G(qb) - G(q0), g[0], g[-1]), g, XG))
def run_chart(D, grid, zmin=3.0, seed=0, ranges=None, own=False):
    """same-way entries only (direction called on the selection half); every push is turned to face upward, so 0 is the bound behind and 1 the bound ahead; scoring as in the frozen routine"""
    rng = np.random.default_rng([SEEDF, 31, seed]); nP = len(D["pidx"]); charts = [chart(gb, ga) for gb, ga in grid]; Dv = np.zeros((nP, len(grid) + 1)); cnt = np.zeros(nP); kD, nD = D["kD"], D["nD"]
    for f in (0, 1):
        e = 1 - f; zS = zscore(D["kSh"][:, f], D["nSh"][:, f][:, None], D["k0h"][f], D["n0h"][f]); p0e = pt(D["k0h"][e], D["n0h"][e]); pSe = pt(D["kSh"][:, e], D["nSh"][:, e][:, None]); big = D["nSh"][:, e] >= RANGE_MIN_CELLS / 2; pSs = pt(D["kSh"][:, f], D["nSh"][:, f][:, None]); p0s = pt(D["k0h"][f], D["n0h"][f])
        for i, (a, b) in enumerate(D["pidx"]):
            ua, ub = pSs[a] > p0s, pSs[b] > p0s; sel = np.flatnonzero((np.abs(zS[a]) >= zmin) & (np.abs(zS[b]) >= zmin) & (ua == ub))
            if len(sel) == 0: continue
            up = ua[sel]; d0 = draws(D["k0h"][e][sel], D["n0h"][e], rng); da = draws(D["kSh"][a, e][sel], D["nSh"][a, e], rng); db = draws(D["kSh"][b, e][sel], D["nSh"][b, e], rng)
            if own:
                if ranges is None:
                    lo = np.minimum(np.minimum(pSe[a], pSe[b]), p0e); hi = np.maximum(np.maximum(pSe[a], pSe[b]), p0e)
                    if big.any(): lo = np.minimum(lo, pSe[big].min(0)); hi = np.maximum(hi, pSe[big].max(0))
                else: lo, hi = ranges[i]
                lo, hi = lo[sel], hi[sel]; w = np.maximum(hi - lo, 1e-6); tr = lambda x: np.clip((x - lo) / w, MARG, 1 - MARG); back = lambda u: lo + u * w
            else: tr = lambda x: np.clip(x, EPS, 1 - EPS); back = lambda u: u
            fl = lambda q: np.where(up, q, 1 - q); q0, qa, qb = fl(tr(d0)), fl(tr(da)), fl(tr(db))
            for j, g in enumerate(charts): P = back(fl(compose(g, q0, qa, qb))); Dv[i, j] += (0.5 * (score(kD[i, 0][sel], nD[i, 0], P) + score(kD[i, 1][sel], nD[i, 1], P))).sum()
            Dv[i, -1] += (0.5 * (score(kD[i, 0][sel], nD[i, 0], draws(kD[i, 1][sel], nD[i, 1], rng)) + score(kD[i, 1][sel], nD[i, 1], draws(kD[i, 0][sel], nD[i, 0], rng)))).sum(); cnt[i] += len(sel)
    return Dv, cnt
def read_map(Dv, cnt, grid, nboot=2000, seed=0):
    G = np.array(grid); m = Dv.sum(0) / cnt.sum(); j = int(np.argmin(m[:-1])); nU = len(cnt); bi = np.random.default_rng([SEEDF, 32, seed]).integers(0, nU, (nboot, nU)); sb = Dv[bi].sum(1); jb = np.argmin(sb[:, :-1], 1); cb = np.maximum(cnt[bi].sum(1), 1)
    corner = lambda gb, ga: int(np.flatnonzero((G[:, 0] == gb) & (G[:, 1] == ga))[0]); out = dict(best_behind=G[j, 0], best_ahead=G[j, 1], misfit_best=m[j], floor=m[-1], behind_lo=np.percentile(G[jb, 0], 2.5), behind_hi=np.percentile(G[jb, 0], 97.5), ahead_lo=np.percentile(G[jb, 1], 2.5), ahead_hi=np.percentile(G[jb, 1], 97.5), entries=int(cnt.sum()), units=int((cnt > 0).sum()))
    for nm, (gb, ga) in {"flat addition (0,0)": (0, 0), "fold-changes multiply (1,0)": (1, 0), "remaining gap multiplies (0,1)": (0, 1), "log-odds addition (1,1)": (1, 1)}.items():
        c = corner(gb, ga); d = (sb[:, c] - sb[np.arange(nboot), jb]) / cb; out[nm] = m[c] - m[j]; out[nm + " lo"] = np.percentile((sb[:, c] - sb[:, j]) / cb, 2.5); out[nm + " hi"] = np.percentile((sb[:, c] - sb[:, j]) / cb, 97.5)
    return out, m

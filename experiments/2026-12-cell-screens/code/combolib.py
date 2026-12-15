
COMBO_PAIRS = {"D:Dacinostat|dasatinib": 1231, "D:Givinostat|SRT2104": 2357, "D:Givinostat|dasatinib": 2421, "D:SRT2104|Alvespimycin": 520, "D:panobinostat|Alvespimycin": 996, "D:panobinostat|SRT2104": 1974, "D:panobinostat|dasatinib": 1956}
LOW, HIGH = 0.2, 1.0
def combo_verdict(o):
    v, lo, hi = o["kappa"]; return "CONFIRMED" if lo > LOW and hi < HIGH else "REFUTED toward independent action or beyond" if lo >= HIGH else "REFUTED toward winner-takes-all" if hi <= LOW else "undecided"
def setup_combo(MV, sealed=False):
    """sealed=False: pairs are placeholders with the right cell numbers and no counts (for simulation only); sealed=True opens the sealed pair file"""
    zi = load_sums(MV / "combo_inputs.npz"); gi = list(zi["groups"]); sing = [g for g in gi if g.startswith("S:")]; sx = {g[2:]: i for i, g in enumerate(sing)}
    if sealed:
        zp = load_sums(MV / "combo_pairs_sealed.npz"); gp = list(zp["groups"]); z = dict(groups=np.array(gi + gp), genes=zi["genes"], S_det=np.concatenate([zi["S_det"], zp["S_det"]]), Nthin=np.concatenate([zi["Nthin"], zp["Nthin"]]))
    else:
        gp = list(COMBO_PAIRS); z = dict(groups=np.array(gi + gp), genes=zi["genes"], S_det=np.concatenate([zi["S_det"], np.zeros((2 * len(gp), zi["S_det"].shape[1]), np.float32)]), Nthin=np.concatenate([zi["Nthin"], np.array([[n // 2, n - n // 2] for n in COMBO_PAIRS.values()]).ravel()]))
    prs = [(g, sx[g[2:].split("|")[0]], sx[g[2:].split("|")[1]]) for g in gp]; return build_pairs(z, ["control"], [(g, set()) for g in sing], prs, set())
def sim_kappa(D, kap, rng):
    """pairs simulated with a planted second-push share: in the gap chart the pair moves by the larger single's change plus kap times the smaller one's (same-way entries; opposite-way entries get flat addition)"""
    p0 = pt(D["k0h"].sum(0), D["n0h"].sum()); pS = pt(D["kSh"].sum(1), D["nSh"].sum(1)[:, None]); S = dict(D); ptr = np.empty((len(D["pidx"]), len(p0)))
    for i, (a, b) in enumerate(D["pidx"]):
        up = pS[a] > p0; same = up == (pS[b] > p0); da = gapchart(pS[a], up) - gapchart(p0, up); db = gapchart(pS[b], up) - gapchart(p0, up); dD = np.maximum(da, db) + kap * np.minimum(da, db); pc = np.clip(p0, EPS, 1 - EPS)
        ptr[i] = np.clip(np.where(same, np.where(up, 1 - (1 - pc) * np.exp(-dD), pc * np.exp(-dD)), pS[a] + pS[b] - p0), EPS, 1 - EPS)
    S["k0h"] = rng.binomial(D["n0h"][:, None].astype(int), p0[None, :]).astype(float); S["kSh"] = rng.binomial(D["nSh"][:, :, None].astype(int), pS[:, None, :]).astype(float); S["kD"] = rng.binomial(D["nD"][:, :, None].astype(int), ptr[:, None, :]).astype(float); return S

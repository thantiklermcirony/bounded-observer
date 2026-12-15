# Cell 125 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
def sessions(P, tempos, T=90.0, dt=0.004, meas=0.03):
    """Lag-1 estimate of the return rate from phases sampled twice per cycle (measurement variance taken as known)."""
    n, K = tempos.shape; lam = np.full((n, K), np.nan); mu = np.full((n, K), np.nan); sd = np.full((n, K), np.nan); secs = np.zeros((n, K))
    for k in range(K):
        om = tempos[:, k]; ok_t = ~np.isnan(om); om_ = np.where(ok_t, om, 1.5)
        b = b_of(om_, P["law"], P["kap"], P["om0"])
        x0 = np.array([fixed_points(P["delta"][i], b[i])[0] for i in range(n)]); x0 = np.where(np.isnan(x0), 0.3, x0)
        x, lost_at, tr = run_sde(x0, P["delta"], lambda t: b, P["Q"], T, dt, rec=1)
        for i in range(n):
            if not ok_t[i]: continue
            tend = min(T, lost_at[i] - 2.0); secs[i, k] = max(tend, 0)
            if tend < 30.0: continue
            taps = np.arange(1.0, tend, 1.0/(2*om_[i])); idx = np.minimum((taps/dt).astype(int), tr.shape[0]-1)
            s = tr[idx, i] + meas*rng.standard_normal(len(idx)); z = s - s.mean()
            g0 = (z*z).mean() - meas**2; g1 = (z[1:]*z[:-1]).mean()
            if g1 <= 0 or g0 <= g1: continue
            lam[i, k] = -np.log(g1/g0)*2*om_[i]; mu[i, k] = s.mean(); sd[i, k] = np.sqrt(g0)
    return lam, mu, sd, secs

def overshoot_trials(P, person, om_i, om_e, te, dt=0.004, prep=3.0, post=5.0):
    """One path per entry. Returns switched (bool) and valid (pattern held up to the push)."""
    d = P["delta"][person]; Q = P["Q"][person]; law = P["law"][person]; kap = P["kap"][person]; om0 = P["om0"][person]
    b_i = b_of(om_i, law, kap, om0); b_e = b_of(om_e, law, kap, om0)
    ub, inv = np.unique(np.round(b_i, 6), return_inverse=True)
    xs_u = np.array([fixed_points(d[np.where(inv == j)[0][0]], ub[j])[0] for j in range(len(ub))]); x = np.where(np.isnan(xs_u[inv]), 0.2, xs_u[inv]).astype(float)
    sq = np.sqrt(Q*dt); n1 = int(prep/dt); valid = np.ones(len(x), bool)
    for k in range(n1):
        x = x + drift(x, d, b_i)*dt + sq*rng.standard_normal(x.shape); valid &= np.abs(x) < 2.2
    nmax = int(np.ceil(te.max()/dt)); n3 = int(post/dt); ke = np.round(te/dt).astype(int)
    for k in range(nmax + n3):
        b = np.where(k < ke, b_e, b_i)
        act = k < ke + n3
        x = np.where(act, x + drift(x, d, b)*dt + sq*rng.standard_normal(x.shape), x)
    return np.abs(x) > 1.9, valid

def t50_from(te, switched, valid):
    """Logistic fit of switching against log duration; returns the duration with half the trials switched."""
    ok = valid; t = np.log(te[ok]); y = switched[ok].astype(float)
    if ok.sum() < 20 or y.min() == y.max(): return np.nan
    X = np.c_[np.ones_like(t), t - t.mean()]; w = np.zeros(2)
    for _ in range(40):
        p = 1/(1+np.exp(-X@w)); g = X.T@(y-p) - 1e-3*w; H = (X*(p*(1-p))[:, None]).T@X + 1e-3*np.eye(2)
        step = np.linalg.solve(H, g); w += step
        if np.abs(step).max() < 1e-7: break
    if w[1] <= 0: return np.nan
    return float(np.exp(t.mean() - w[0]/w[1]))

def run_condition(law_id, Qlev, n=60, n_truth=300, n_exp=12, depths=(0.3, 0.5), prep_off=0.75):
    P = make_people(n, law_id, Qlev)
    omc_true = np.array([true_fold_tempo(P["delta"][i], P["kap"][i], P["om0"][i], law_id) if law_id != 1 else P["om0"][i] for i in range(n)])
    om_ramp, never = ramp(P)
    found = ~np.isnan(om_ramp)
    tempos = om_ramp[:, None] - np.array([0.9, 0.75, 0.6, 0.45, 0.3])[None, :]
    lam, mu, sd, secs = sessions(P, tempos)
    R = analyse(P, tempos, lam, mu, sd)
    R["found_loss_on_ramp"] = found; R["om_ramp"] = om_ramp; R["omc_true"] = omc_true
    R["usable"] = R["usable"].fillna(False) & found
    rows = []
    use = np.where(R["usable"].values)[0]
    if len(use) == 0: return P, R, pd.DataFrame()
    fac = np.array([0.25, 0.45, 0.65, 0.85, 1.05, 1.3, 1.7, 2.3])
    person, om_i, om_e, te, depth_id, is_exp = [], [], [], [], [], []
    plan = {}
    for i in use:
        omc = R.loc[i, "omc"]; s = R.loc[i, "slope"]
        omi = omc - prep_off; lam_i = np.sqrt(max(s*prep_off, 1e-6))
        for di, D in enumerate(depths):
            lam_m = np.sqrt(s*D); Tdet = (2/lam_m)*2*np.arctan(lam_i/lam_m)
            M = R.loc[i, "Mhat"]; eta = 8*R.loc[i, "Qhat"]*M**2/lam_m**3 if not np.isnan(M) else np.nan
            Tnoise = Tdet*noise_ratio((lam_i/lam_m)**2, eta) if not np.isnan(eta) else np.nan
            plan[(i, di)] = (Tdet, Tnoise, eta, lam_m, lam_i)
            for f in fac:
                m = n_truth + n_exp
                person += [i]*m; om_i += [omi]*m; om_e += [omc + D]*m; te += [f*Tdet]*m; depth_id += [di]*m; is_exp += [False]*n_truth + [True]*n_exp
    person, om_i, om_e, te, depth_id, is_exp = map(np.array, (person, om_i, om_e, te, depth_id, is_exp))
    sw, valid = overshoot_trials(P, person, om_i, om_e, te)
    for i in use:
        for di, D in enumerate(depths):
            sel = (person == i) & (depth_id == di)
            t_true = t50_from(te[sel & ~is_exp], sw[sel & ~is_exp], valid[sel & ~is_exp])
            t_exp = t50_from(te[sel & is_exp], sw[sel & is_exp], valid[sel & is_exp])
            Tdet, Tnoise, eta, lam_m, lam_i = plan[(i, di)]
            rows.append(dict(person=i, depth=D, T_det=Tdet, T_noise=Tnoise, eta_hat=eta, t50_true=t_true, t50_exp=t_exp,
                             lost_before_push=1 - valid[sel].mean(), switched_at_shortest=sw[sel & (te == te[sel].min()) & valid].mean(),
                             om_e_minus_true_fold=R.loc[i, "omc"] + D - omc_true[i]))
    return P, R, pd.DataFrame(rows)

t0 = time.time(); rng = np.random.default_rng(2026121505)
laws = {0: "fold (planted)", 1: "pitchfork (planted)", 2: "no tipping point below 3 Hz (planted)"}
ALL_R, ALL_T = [], []
for Qlev, qtag in [(0.35, "human-sized noise"), (0.035, "ten times quieter")]:
    for law_id, ltag in laws.items():
        P, R, Tt = run_condition(law_id, Qlev)
        R["law"] = ltag; R["noise"] = qtag; ALL_R.append(R)
        if len(Tt): Tt["law"] = ltag; Tt["noise"] = qtag; ALL_T.append(Tt)
        print(f"{qtag:18s} {ltag:38s} people {len(R)}, loss found on ramp {R['found_loss_on_ramp'].mean():.2f}, usable {R['usable'].mean():.2f}, {time.time()-t0:.0f} s")
RR = pd.concat(ALL_R, ignore_index=True); TT = pd.concat(ALL_T, ignore_index=True)
RR.to_csv("tapping_check_people.csv", index=False); TT.to_csv("tapping_check_forecasts.csv", index=False)

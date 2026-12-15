# Cell 128 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
t0 = time.time()
# ---- layer 2: noise, with the TRUE rates and the TRUE fold tempo ----
fac = np.array([0.2, 0.35, 0.5, 0.65, 0.8, 0.95, 1.1, 1.3, 1.6, 2.0, 2.6, 3.4]); ntr = 150
out = []
for Qlev, tag in [(0.035, "ten times quieter"), (0.35, "human-sized noise")]:
    Qp = Qlev*Qrel
    idx = np.repeat(np.arange(len(O)), len(fac)*ntr); f_ = np.tile(np.repeat(fac, ntr), len(O))
    te = f_*O.T_det.values[idx]; per = O.person.values[idx]
    sw, valid = c_trials(O.delta.values[idx], Qp[per], O.b_i.values[idx], O.b_e.values[idx], O.x0.values[idx], te, seed=20261215 + int(Qlev*1000))
    for r in range(len(O)):
        sel = idx == r
        t50 = t50_from(te[sel], sw[sel], valid[sel])
        eta = 16*(Qp[O.person[r]]/(2*O.lam_m[r]))/O.gap_m[r]**2
        Tn = O.T_det[r]*float(noise_ratio(np.array(O.m[r]), np.array(eta)))
        short = sel & (f_ == fac[0]) & valid
        out.append(dict(noise=tag, person=int(O.person[r]), depth=O.depth[r], T_det=O.T_det[r], T_noise=Tn, eta_true=eta, m=O.m[r], t50=t50,
                        t_crit_no_noise=O.t_crit_no_noise[r], lost_before_push=1-valid[sel].mean(), switched_at_shortest=sw[short].mean() if short.any() else np.nan))
    print(tag, "done,", round(time.time()-t0, 1), "s")
L2 = pd.DataFrame(out); L2["t50_over_det"] = L2.t50/L2.T_det; L2["t50_over_noise"] = L2.t50/L2.T_noise
band = lambda r: float(((r >= 0.75) & (r <= 1.33)).mean())
g = L2.groupby(["noise", "depth"], sort=False)
S = pd.DataFrame({"eta_true_med": g.eta_true.median().round(2), "prep_ratio_m_med": g.m.median().round(1),
                  "t50/T_det med": g.t50_over_det.median().round(2), "q25": g.t50_over_det.quantile(.25).round(2), "q75": g.t50_over_det.quantile(.75).round(2), "in band": g.t50_over_det.apply(band).round(2),
                  "t50/T_noise med": g.t50_over_noise.median().round(2), "q25 ": g.t50_over_noise.quantile(.25).round(2), "q75 ": g.t50_over_noise.quantile(.75).round(2), "in band ": g.t50_over_noise.apply(band).round(2),
                  "no t50": g.t50.apply(lambda s: float(s.isna().mean())).round(2), "lost before push": g.lost_before_push.median().round(3), "switched at shortest": g.switched_at_shortest.median().round(3)})
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print("layer 2, noise with true rates and true fold tempo (band is 0.75 to 1.33):"); print(S.to_string())

# ---- layer 3: no noise, perfect rate measurements, but the fold located by the straight line through rate squared ----
def line_fold(i, offs):
    om = omc[i] - np.array(offs); l2 = np.array([true_rate(base["delta"][i], bfun(o, i))**2 for o in om]); c = np.polyfit(om, l2, 1); return -c[1]/c[0], -c[0]
lay = {"as designed (0.9 to 0.3 Hz below)": [0.9, 0.75, 0.6, 0.45, 0.3], "closer (0.3 to 0.06 Hz below)": [0.3, 0.24, 0.18, 0.12, 0.06]}
rows3 = []
for name, offs in lay.items():
    est = np.array([line_fold(i, offs) for i in range(n)]); omh, sl = est[:, 0], est[:, 1]
    for D in [0.3, 0.5]:
        lam_m = np.sqrt(sl*D); lam_i = np.sqrt(sl*prep_off); That = (2/lam_m)*2*np.arctan(lam_i/lam_m)
        b_i = np.array([bfun(omh[i]-prep_off, i) for i in range(n)]); b_e = np.array([bfun(omh[i]+D, i) for i in range(n)])
        x0 = np.array([fixed_points(base["delta"][i], b_i[i])[0] for i in range(n)]); d = base["delta"]
        def sw_det(te, dt=0.002, post=10.0):
            x = x0.copy(); nmax = int(np.ceil(te.max()/dt)); ke = np.round(te/dt).astype(int); npost = int(post/dt)
            for k in range(nmax + npost):
                b = np.where(k < ke, b_e, b_i); x = np.where(k < ke + npost, x + drift(x, d, b)*dt, x)
            return np.abs(x) > 1.9
        lo = np.zeros(n); hi = 12*That; ever = sw_det(hi)
        for _ in range(20):
            mid = 0.5*(lo+hi); s_ = sw_det(mid); hi = np.where(s_, mid, hi); lo = np.where(s_, lo, mid)
        tc = np.where(ever, 0.5*(lo+hi), np.inf); ratio = tc/That
        rows3.append(dict(sessions=name, depth=D, fold_error_med_Hz=round(float(np.median(omh-omc)), 3), fold_error_min=round(float((omh-omc).min()), 3), fold_error_max=round(float((omh-omc).max()), 3),
                          push_past_true_fold=round(float((omh + D > omc).mean()), 2), ratio_med=round(float(np.median(ratio)), 2), ratio_q25=round(float(np.percentile(ratio, 25)), 2), ratio_q75=round(float(np.percentile(ratio, 75)), 2), in_band=round(band(ratio), 2)))
L3 = pd.DataFrame(rows3)
print(); print("layer 3, no noise and perfect rates; fold located by the line through rate squared; ratio = exact critical duration / forecast:"); print(L3.to_string(index=False))
O.to_csv("tapping_oracle_no_noise.csv", index=False); L2.to_csv("tapping_oracle_with_noise.csv", index=False); L3.to_csv("tapping_fold_location_check.csv", index=False)
print("seconds", round(time.time()-t0, 1))

# Cell 124 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
def make_people(n, law_id, Q_level):
    # delta = 0.25: with 0.7 the simulated person lost the off-beat pattern within about a minute even at slow tempo, unlike a human
    return dict(law=np.full(n, law_id), kap=3.2*np.exp(0.10*rng.standard_normal(n)), om0=2.5 + 0.12*rng.standard_normal(n),
                delta=(0.0 if law_id == 1 else 0.25)*np.exp(0.20*rng.standard_normal(n)), Q=Q_level*np.exp(0.25*rng.standard_normal(n)))
rng = np.random.default_rng(2026121504)
offs = np.array([0.9, 0.75, 0.6, 0.5, 0.4, 0.3])
for Qlev, tag in [(0.35, "human-sized noise"), (0.035, "ten times quieter")]:
    P = make_people(60, 0, Qlev); omc_true = np.array([true_fold_tempo(P["delta"][i], P["kap"][i], P["om0"][i], 0) for i in range(60)])
    tempos = omc_true[:, None] - offs[None, :]
    lam, mu, sd, secs = sessions(P, tempos)
    lam_true = np.array([[true_rate(P["delta"][i], b_of(np.array(tempos[i, k]), 0, P["kap"][i], P["om0"][i])) for k in range(6)] for i in range(60)])
    gap_true = np.array([[np.diff(fixed_points(P["delta"][i], b_of(np.array(tempos[i, k]), 0, P["kap"][i], P["om0"][i])))[0] for k in range(6)] for i in range(60)])
    with np.errstate(all="ignore"):
        print(f"--- {tag} (Q = {Qlev}); planted fold tempo median {np.median(omc_true):.2f} Hz")
        print("offset below fold (Hz):           ", offs)
        print("planted rate, median (1/s):       ", np.round(np.nanmedian(lam_true, 0), 2))
        print("recovered / planted, median:      ", np.round(np.nanmedian(lam/lam_true, 0), 2))
        print("IQR of recovered / planted:       ", np.round(np.nanpercentile(lam/lam_true, 75, 0) - np.nanpercentile(lam/lam_true, 25, 0), 2))
        print("sessions with a usable rate:      ", np.round((~np.isnan(lam)).mean(0), 2))
        print("clean seconds of 90, median:      ", np.round(np.median(secs, 0), 0))
        print("resting spread, median (degrees): ", np.round(np.degrees(np.nanmedian(sd, 0)), 1))
        print("distance to threshold (degrees):  ", np.round(np.degrees(np.nanmedian(gap_true, 0)), 1))
        print("eta = 16 (spread/distance)^2:     ", np.round(16*np.nanmedian((np.sqrt(P['Q'][:, None]/(2*lam_true))/gap_true)**2, 0), 2), "(from planted values)")

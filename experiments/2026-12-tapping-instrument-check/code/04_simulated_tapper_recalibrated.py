# Cell 123 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
A_ = 1.5      # with a = 6 the simulated person lost the pattern within seconds at every tempo: the basin was far narrower than a human's
rng = np.random.default_rng(2026121503)
t0 = time.time()
P = make_people(40, 0, 0.35); omc_true = np.array([true_fold_tempo(P["delta"][i], P["kap"][i], P["om0"][i], 0) for i in range(40)])
offs = np.array([0.75, 0.6, 0.45, 0.3, 0.2, 0.12])
tempos = omc_true[:, None] - offs[None, :]
lam, mu, sd, secs = sessions(P, tempos)
lam_true = np.array([[true_rate(P["delta"][i], b_of(np.array(tempos[i, k]), 0, P["kap"][i], P["om0"][i])) for k in range(6)] for i in range(40)])
gap_true = np.array([[np.diff(fixed_points(P["delta"][i], b_of(np.array(tempos[i, k]), 0, P["kap"][i], P["om0"][i])))[0] for k in range(6)] for i in range(40)])
with np.errstate(all="ignore"):
    print("planted fold tempo: median %.2f Hz (range %.2f to %.2f)" % (np.median(omc_true), omc_true.min(), omc_true.max()))
    print("offset below fold (Hz):           ", offs)
    print("planted rate, median (1/s):       ", np.round(np.nanmedian(lam_true, 0), 2))
    print("recovered rate, median (1/s):     ", np.round(np.nanmedian(lam, 0), 2))
    print("recovered / planted, median:      ", np.round(np.nanmedian(lam/lam_true, 0), 2))
    print("IQR of recovered / planted:       ", np.round(np.nanpercentile(lam/lam_true, 75, 0) - np.nanpercentile(lam/lam_true, 25, 0), 2))
    print("sessions with a usable rate:      ", np.round((~np.isnan(lam)).mean(0), 2))
    print("clean seconds of 90, median:      ", np.round(np.median(secs, 0), 0))
    print("resting spread, median (degrees): ", np.round(np.degrees(np.nanmedian(sd, 0)), 1))
    print("distance to threshold (degrees):  ", np.round(np.degrees(np.nanmedian(gap_true, 0)), 1))
    print("eta = 16 (spread/distance)^2:     ", np.round(16*np.nanmedian((sd/gap_true)**2, 0), 2))
print("seconds", round(time.time()-t0, 1))

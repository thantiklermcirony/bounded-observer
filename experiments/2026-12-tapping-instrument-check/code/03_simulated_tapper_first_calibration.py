# Cell 122 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
import numpy as np, pandas as pd, time
if "ratio_tab" not in globals():
    T_ = pd.read_csv("noise_clock_ratio_table.csv", index_col=0); ratio_tab = T_.values
    m_grid = np.array([0.5, 1.0, 2.0, 4.0, 9.0, 25.0, 100.0]); eta_grid = np.array([0.01, 0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5, 6.0])
rng = np.random.default_rng(2026121502)

# ---------- Part B. A simulated person tapping, with a planted law ----------
# x = relative phase minus the off-beat pattern (radians).  dx = [delta + a sin x - 2 b sin 2x] dt + sqrt(Q) dW
# b falls as tempo rises.  delta > 0: the pattern is lost at a fold.  delta = 0: at a (subcritical) pitchfork.
A_ = 6.0
def b_of(om, law, kap, om0):
    lam0 = np.where(law == 2, 4.0 - 0.8*(om - 1.25), kap*(om0 - om))      # law 2: no tipping point below 3 Hz
    return (A_ + lam0)/4.0
def drift(x, delta, b): return delta + A_*np.sin(x) - 2*b*np.sin(2*x)

def fixed_points(delta, b):
    xs = np.linspace(-0.6, 1.6, 4401); f = drift(xs, delta, b)
    i = np.where((f[:-1] > 0) & (f[1:] <= 0))[0]; j = np.where((f[:-1] < 0) & (f[1:] >= 0))[0]
    if len(i) == 0: return np.nan, np.nan
    s = xs[i[0]]; u = xs[j[j > i[0]][0]] if (j > i[0]).any() else np.nan
    return s, u
def true_rate(delta, b):
    s, u = fixed_points(delta, b)
    if np.isnan(s): return np.nan
    return -(A_*np.cos(s) - 4*b*np.cos(2*s))
def true_fold_tempo(delta, kap, om0, law):
    lo, hi = 1.0, 3.2
    if np.isnan(fixed_points(delta, b_of(np.array(lo), law, kap, om0))[0]): return np.nan
    if not np.isnan(fixed_points(delta, b_of(np.array(hi), law, kap, om0))[0]): return np.inf
    for _ in range(40):
        mid = 0.5*(lo+hi)
        if np.isnan(fixed_points(delta, b_of(np.array(mid), law, kap, om0))[0]): hi = mid
        else: lo = mid
    return 0.5*(lo+hi)

def run_sde(x, delta, bfun, Q, T, dt=0.004, rec=None):
    """bfun(t) -> b per path. rec: list of step indices at which to record x."""
    n = int(round(T/dt)); sq = np.sqrt(Q*dt); out = []
    lost_at = np.full(x.shape, np.inf)
    for k in range(n):
        x = x + drift(x, delta, bfun(k*dt))*dt + sq*rng.standard_normal(x.shape)
        newly = (np.abs(x) > 2.2) & np.isinf(lost_at); lost_at[newly] = (k+1)*dt
        if rec is not None and (k+1) % rec == 0: out.append(x.copy())
    return x, lost_at, (np.array(out) if rec is not None else None)

def make_people(n, law_id, Q_level):
    return dict(law=np.full(n, law_id), kap=3.2*np.exp(0.10*rng.standard_normal(n)), om0=2.5 + 0.12*rng.standard_normal(n),
                delta=(0.0 if law_id == 1 else 0.7)*np.exp(0.20*rng.standard_normal(n)), Q=Q_level*np.exp(0.25*rng.standard_normal(n)))

def ramp(P, reps=3, start=1.25, step=0.05, hold=4.0, top=3.0):
    n = len(P["Q"]); res = np.zeros((reps, n))
    for r in range(reps):
        x = np.zeros(n); lost = np.full(n, np.nan); om = start
        while om <= top + 1e-9:
            b = b_of(np.full(n, om), P["law"], P["kap"], P["om0"])
            x, lost_at, _ = run_sde(x, P["delta"], lambda t: b, P["Q"], hold)
            newly = np.isnan(lost) & np.isfinite(lost_at); lost[newly] = om
            x[np.isfinite(lost_at)] = 5.0     # parked: once lost, stays lost
            om += step
        res[r] = lost
    return np.nanmean(res, axis=0), np.isnan(res).mean(axis=0)

def sessions(P, tempos, T=90.0, dt=0.004, meas=0.03):
    """tempos: (n_people, K). Phase sampled twice per cycle. Returns rate, mean, sd per tempo, and seconds of clean data."""
    n, K = tempos.shape; lam = np.full((n, K), np.nan); mu = np.full((n, K), np.nan); sd = np.full((n, K), np.nan); secs = np.zeros((n, K))
    for k in range(K):
        om = tempos[:, k]; b = b_of(om, P["law"], P["kap"], P["om0"])
        x0 = np.array([fixed_points(P["delta"][i], b[i])[0] for i in range(n)]); x0 = np.where(np.isnan(x0), 0.3, x0)
        x, lost_at, tr = run_sde(x0, P["delta"], lambda t: b, P["Q"], T, dt, rec=1)
        tgrid = (np.arange(tr.shape[0])+1)*dt
        for i in range(n):
            tend = min(T, lost_at[i] - 2.0); secs[i, k] = max(tend, 0)
            if tend < 25.0: continue
            taps = np.arange(1.0, tend, 1.0/(2*om[i])); idx = np.minimum((taps/dt).astype(int), tr.shape[0]-1)
            s = tr[idx, i] + meas*rng.standard_normal(len(idx)); z = s - s.mean()
            g1 = (z[1:]*z[:-1]).mean(); g2 = (z[2:]*z[:-2]).mean()
            if g1 <= 0 or g2 <= 0 or g2 >= g1: continue
            rho = g2/g1; lam[i, k] = -np.log(rho)*2*om[i]; mu[i, k] = s.mean(); sd[i, k] = np.sqrt(g1/rho)
    return lam, mu, sd, secs

def fit_line(x, y):
    ok = ~np.isnan(x) & ~np.isnan(y)
    if ok.sum() < 3: return np.nan, np.nan, np.nan
    c = np.polyfit(x[ok], y[ok], 1); r = y[ok] - np.polyval(c, x[ok]); return c[0], c[1], (r**2).sum()

def analyse(P, tempos, lam, mu, sd):
    n = len(P["Q"]); out = []
    for i in range(n):
        om, l = tempos[i], lam[i]
        s2, i2, _ = fit_line(om, l**2); s1, i1, _ = fit_line(om, l)
        ok = ~np.isnan(l)
        if ok.sum() < 4 or np.isnan(s2) or s2 >= 0:
            out.append(dict(usable=False)); continue
        omc = -i2/s2; pred_f = np.sqrt(np.clip(s2*om + i2, 0, None)); pred_p = s1*om + i1
        rss_f = ((l - pred_f)[ok]**2).sum(); rss_p = ((l - pred_p)[ok]**2).sum()
        sl, ic, _ = fit_line(l, mu[i])                       # mean phase against rate: slope = -1/(2M), intercept = fold position
        Mhat = -1.0/(2*sl) if (not np.isnan(sl) and sl < 0) else np.nan
        Qhat = np.nanmedian(2*l*sd[i]**2)
        out.append(dict(usable=True, omc=omc, slope=-s2, rss_f=rss_f, rss_p=rss_p, says_fold=rss_f < rss_p, Mhat=Mhat, Qhat=Qhat,
                        phase_shift=np.nanmax(mu[i]) - np.nanmin(mu[i]), om0_lin=-i1/s1 if s1 < 0 else np.nan, n_rates=int(ok.sum())))
    return pd.DataFrame(out)

def noise_ratio(m, eta):
    m = np.clip(m, m_grid[0], m_grid[-1]); eta = np.clip(eta, eta_grid[0], eta_grid[-1])
    i = np.clip(np.searchsorted(np.log(m_grid), np.log(m)) - 1, 0, len(m_grid)-2); j = np.clip(np.searchsorted(eta_grid, eta) - 1, 0, len(eta_grid)-2)
    u = (np.log(m) - np.log(m_grid[i]))/(np.log(m_grid[i+1]) - np.log(m_grid[i])); v = (eta - eta_grid[j])/(eta_grid[j+1] - eta_grid[j])
    return (1-u)*(1-v)*ratio_tab[i, j] + u*(1-v)*ratio_tab[i+1, j] + (1-u)*v*ratio_tab[i, j+1] + u*v*ratio_tab[i+1, j+1]

# instrument check of the simulator itself: return rates recovered from simulated taps against the planted rates
t0 = time.time()
P = make_people(40, 0, 0.35); omc_true = np.array([true_fold_tempo(P["delta"][i], P["kap"][i], P["om0"][i], 0) for i in range(40)])
tempos = omc_true[:, None] - np.array([0.75, 0.6, 0.45, 0.3, 0.2, 0.12])[None, :]
lam, mu, sd, secs = sessions(P, tempos)
lam_true = np.array([[true_rate(P["delta"][i], b_of(np.array(tempos[i, k]), 0, P["kap"][i], P["om0"][i])) for k in range(6)] for i in range(40)])
print("planted fold tempo: median %.2f Hz (range %.2f to %.2f)" % (np.median(omc_true), omc_true.min(), omc_true.max()))
print("offset below fold (Hz):      ", [0.75, 0.6, 0.45, 0.3, 0.2, 0.12])
print("planted rate, median (1/s):  ", np.round(np.nanmedian(lam_true, 0), 2))
print("recovered rate, median (1/s):", np.round(np.nanmedian(lam, 0), 2))
print("recovered / planted, median: ", np.round(np.nanmedian(lam/lam_true, 0), 2))
print("spread of the ratio (IQR):   ", np.round(np.nanpercentile(lam/lam_true, 75, 0) - np.nanpercentile(lam/lam_true, 25, 0), 2))
print("sessions with a usable rate: ", np.round((~np.isnan(lam)).mean(0), 2), " clean seconds, median:", np.round(np.median(secs, 0), 0))
print("resting spread of phase, median (degrees):", np.round(np.degrees(np.nanmedian(sd, 0)), 1))
print("seconds", round(time.time()-t0, 1))

# Cell 120 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
import numpy as np, json, time, os
rng = np.random.default_rng(20261215)

# ---------- Part A. The tipping-point normal form with noise, in its own units ----------
# dy = (m - y^2) dtau + sqrt(eta) dW.  Safe side m > 0: stable state +sqrt(m), threshold -sqrt(m).
# Push: m = -1 for a time te.  Rescue: m = mR.  Deterministic rescue limit: te < arctan(sqrt(mi)) + arctan(sqrt(mR)).
# eta = Q / (M a^(3/2)) = 16 (sigma_m / d_m)^2, sigma_m = resting spread and d_m = distance to the threshold, both at the mirrored depth.

def rescue_prob(y, mR, eta, L=14.0, n=6000):
    """P(reach the rescued state +sqrt(mR) before running away), started at y. Exact for the 1-D diffusion (scale function)."""
    s = np.linspace(-L, np.sqrt(mR), n)
    U = -mR*s + s**3/3.0
    w = np.exp(2.0*(U - U.max())/eta)
    S = np.concatenate([[0.0], np.cumsum(0.5*(w[1:]+w[:-1])*np.diff(s))])
    return np.interp(y, s, S/S[-1], left=0.0, right=1.0)

def survival_curve(mi, mR, eta, tmax=4.2, dt=1e-3, n=40000, L=14.0, every=20):
    y = np.sqrt(mi) + np.sqrt(eta/(4*np.sqrt(mi)))*rng.standard_normal(n)   # resting spread at preparation
    y = np.maximum(y, -np.sqrt(mi)+1e-6)                                    # trials already lost before the push are not run
    alive = np.ones(n, bool); steps = int(round(tmax/dt)); sq = np.sqrt(eta*dt)
    ts, S = [0.0], [rescue_prob(y, mR, eta).mean()]
    for k in range(1, steps+1):
        y = y + (-(1.0 + y*y))*dt + sq*rng.standard_normal(n)
        gone = y < -L
        if gone.any():
            alive &= ~gone; y[gone] = -L
        if k % every == 0:
            ts.append(k*dt); S.append((rescue_prob(y, mR, eta)*alive).mean())
    return np.array(ts), np.array(S)

def crossing(ts, S, level):
    i = np.where(S < level)[0]
    if len(i) == 0 or i[0] == 0: return np.nan
    j = i[0]; return ts[j-1] + (S[j-1]-level)/(S[j-1]-S[j])*(ts[j]-ts[j-1])

t0 = time.time()
etas = [0.002, 0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0, 1.5, 2.0, 3.0]
configs = {"deep preparation and rescue (mi = mR = 25)": (25.0, 25.0),
           "moderate (mi = mR = 4)": (4.0, 4.0),
           "shallow (mi = mR = 1)": (1.0, 1.0)}
rows = []
for name, (mi, mR) in configs.items():
    Tdet = np.arctan(np.sqrt(mi)) + np.arctan(np.sqrt(mR))
    for eta in etas:
        ts, S = survival_curve(mi, mR, eta)
        t50, t90, t10 = crossing(ts, S, 0.5), crossing(ts, S, 0.9), crossing(ts, S, 0.1)
        rows.append(dict(config=name, mi=mi, mR=mR, eta=eta, T_det=Tdet, t50=t50, ratio=t50/Tdet,
                         t90=t90, t10=t10, S0=S[0]))
        print(f"{name[:8]:8s} eta={eta:5.3f}  T_det={Tdet:.3f}  t50={t50:.3f}  ratio={t50/Tdet:.3f}  10-90% width/T_det={(t10-t90)/Tdet:.2f}  S(0)={S[0]:.3f}")
print("seconds", round(time.time()-t0, 1))
import pandas as pd
A = pd.DataFrame(rows); A.to_csv("noise_clock_normal_form.csv", index=False)

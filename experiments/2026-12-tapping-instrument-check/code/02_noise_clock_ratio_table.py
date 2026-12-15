# Cell 121 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
import numpy as np, pandas as pd, time, json
rng = np.random.default_rng(15122026)
A = pd.read_csv("noise_clock_normal_form.csv")

# ---------- extend the noise table to a grid of preparation depths, for the noise-aware forecast ----------
def rescue_prob(y, mR, eta, L=14.0, n=6000):
    s = np.linspace(-L, np.sqrt(mR), n); U = -mR*s + s**3/3.0
    w = np.exp(2.0*(U - U.max())/eta)
    S = np.concatenate([[0.0], np.cumsum(0.5*(w[1:]+w[:-1])*np.diff(s))])
    return np.interp(y, s, S/S[-1], left=0.0, right=1.0)
def t50_normal_form(mi, mR, eta, tmax=4.0, dt=2e-3, n=12000, L=14.0, every=10):
    y = np.sqrt(mi) + np.sqrt(eta/(4*np.sqrt(mi)))*rng.standard_normal(n)
    y = np.maximum(y, -np.sqrt(mi)+1e-6); alive = np.ones(n, bool); sq = np.sqrt(eta*dt)
    ts, S = [0.0], [rescue_prob(y, mR, eta).mean()]
    for k in range(1, int(round(tmax/dt))+1):
        y = y - (1.0 + y*y)*dt + sq*rng.standard_normal(n)
        gone = y < -L
        if gone.any(): alive &= ~gone; y[gone] = -L
        if k % every == 0:
            ts.append(k*dt); S.append((rescue_prob(y, mR, eta)*alive).mean())
            if S[-1] < 0.45: break
    ts, S = np.array(ts), np.array(S); i = np.where(S < 0.5)[0]
    if len(i) == 0 or i[0] == 0: return np.nan
    j = i[0]; return ts[j-1] + (S[j-1]-0.5)/(S[j-1]-S[j])*(ts[j]-ts[j-1])
t0 = time.time()
m_grid = np.array([0.5, 1.0, 2.0, 4.0, 9.0, 25.0, 100.0]); eta_grid = np.array([0.01, 0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5, 6.0])
ratio_tab = np.zeros((len(m_grid), len(eta_grid)))
for i, m in enumerate(m_grid):
    Td = 2*np.arctan(np.sqrt(m))
    for j, eta in enumerate(eta_grid):
        ratio_tab[i, j] = t50_normal_form(m, m, eta)/Td
pd.DataFrame(ratio_tab, index=[f"m={m:g}" for m in m_grid], columns=[f"eta={e:g}" for e in eta_grid]).to_csv("noise_clock_ratio_table.csv")
print(pd.DataFrame(ratio_tab, index=m_grid, columns=eta_grid).round(3).to_string())
print("seconds", round(time.time()-t0, 1))
np.save(os.path.join(os.environ.get("CS_WORKDIR", "."), ".cache", "ratio_tab.npy") if os.path.isdir(os.path.join(os.environ.get("CS_WORKDIR", "."), ".cache")) else "ratio_tab.npy", ratio_tab)

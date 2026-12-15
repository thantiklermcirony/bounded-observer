# Cell 126 of the session notebook, as run on 15 December 2026. Cells share one Python session and run in this order.
import pandas as pd, numpy as np, os
os.chdir(os.environ.get("CS_WORKDIR", ".")) if False else None
ppl = pd.read_csv("tapping_check_people.csv") if os.path.exists("tapping_check_people.csv") else pd.read_csv("results/tapping_check_people.csv")
fc  = pd.read_csv("tapping_check_forecasts.csv") if os.path.exists("tapping_check_forecasts.csv") else pd.read_csv("results/tapping_check_forecasts.csv")
for c in ["omc_true"]:
    ppl[c] = pd.to_numeric(ppl[c], errors="coerce")
fc["om_e_minus_true_fold"] = pd.to_numeric(fc["om_e_minus_true_fold"], errors="coerce")
for c in ["usable","says_fold","found_loss_on_ramp"]:
    ppl[c] = ppl[c].map(lambda v: {"True":True,"False":False,True:True,False:False}.get(v, np.nan))
print("columns people:", list(ppl.columns)); print("columns forecasts:", list(fc.columns))
def q(s, p): 
    s = pd.to_numeric(s, errors="coerce").dropna()
    return np.nan if len(s)==0 else float(np.percentile(s, p))
rows = []
for (noise, law), g in ppl.groupby(["noise","law"], sort=False):
    u = g[g.usable==True]
    rows.append(dict(noise=noise, law=law, people=len(g),
        ramp_found=round(float((g.found_loss_on_ramp==True).mean()),2),
        usable=round(float((g.usable==True).mean()),2),
        called_fold=round(float((u.says_fold==True).mean()),2) if len(u) else np.nan,
        n_rates_med=q(u.n_rates,50),
        omc_err_med=round(q(u.omc-u.omc_true,50),3), omc_err_q25=round(q(u.omc-u.omc_true,25),3), omc_err_q75=round(q(u.omc-u.omc_true,75),3),
        ramp_err_med=round(q(g.om_ramp-g.omc_true,50),3),
        Mhat_med=round(q(u.Mhat,50),2), Mhat_q25=round(q(u.Mhat,25),2), Mhat_q75=round(q(u.Mhat,75),2),
        Qhat_med=round(q(u.Qhat,50),3), phase_shift_med=round(q(u.phase_shift,50),3)))
S1 = pd.DataFrame(rows); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print(S1.to_string(index=False))
rows = []
for (noise, law, depth), g in fc.groupby(["noise","law","depth"], sort=False):
    r_det = g.t50_true/g.T_det; r_noi = g.t50_true/g.T_noise; r_exp_det = g.t50_exp/g.T_det; r_exp_noi = g.t50_exp/g.T_noise
    inb = lambda r: round(float(((r>=0.75)&(r<=1.33)).mean()),2)
    rows.append(dict(noise=noise, law=law, depth=depth, n=len(g),
        push_minus_true_fold_med=round(q(g.om_e_minus_true_fold,50),3), frac_push_not_past_fold=round(float((g.om_e_minus_true_fold<=0).mean()),2) if g.om_e_minus_true_fold.notna().any() else np.nan,
        eta_hat_med=round(q(g.eta_hat,50),2),
        true_over_det_med=round(q(r_det,50),2), true_over_det_q25=round(q(r_det,25),2), true_over_det_q75=round(q(r_det,75),2), in_band_det=inb(r_det),
        true_over_noise_med=round(q(r_noi,50),2), true_over_noise_q25=round(q(r_noi,25),2), true_over_noise_q75=round(q(r_noi,75),2), in_band_noise=inb(r_noi),
        exp12_over_det_inband=inb(r_exp_det), exp12_over_noise_inband=inb(r_exp_noi),
        lost_before_push_med=round(q(g.lost_before_push,50),3), switched_at_shortest_med=round(q(g.switched_at_shortest,50),3)))
S2 = pd.DataFrame(rows); print(); print(S2.to_string(index=False))

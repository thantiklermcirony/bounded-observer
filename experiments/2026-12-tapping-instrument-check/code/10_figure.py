# Cells 130 (set-up) and 131 (final drawing) of the session notebook, as run on 15 December 2026.
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
from PIL import Image
apply_figure_style()
O_ = pd.read_csv("tapping_oracle_no_noise.csv"); L2_ = pd.read_csv("tapping_oracle_with_noise.csv"); L3_ = pd.read_csv("tapping_fold_location_check.csv")
fc_ = pd.read_csv("tapping_check_forecasts.csv"); fc_ = fc_[fc_.law == "fold (planted)"].copy(); fc_["r"] = fc_.t50_true/fc_.T_det
GREY, BLUE, RED, INK = "#6B6B6B", "#2F6DB5", "#C2452D", "#1A1A1A"
def mq(s): s = s.dropna(); return np.median(s), np.percentile(s, 25), np.percentile(s, 75)
def pt(ax, x, m, lo, hi, color, marker, filled=True, label=None):
    ax.errorbar([x], [m], yerr=[[m-lo], [hi-m]], color=color, lw=0.9, capsize=0, zorder=2)
    ax.plot([x], [m], marker=marker, ms=5.5, mfc=color if filled else "white", mec=color, mew=1.1, ls="none", zorder=3, label=label)

apply_figure_style()
# Methods:
# 1. Thirty simulated people tap an off-beat pattern that is lost at a fold as tempo rises; each is pushed past the fold for a set time and brought back.
# 2. Panel a: the three-rate forecast is fed each person's true rates and true fold tempo; the true duration is the exact critical push with no noise, or the push at which half of 150 noisy trials lose the pattern.
# 3. Panel b: no noise and perfect rates, but the fold tempo is found from a straight line through rate squared at five tempos; true duration is the exact critical push.
# 4. Panel c: the whole protocol as designed (ramp, five 90-second sessions, line fit, forecast), for 60 simulated people per noise level; people whose sessions gave too few rates are left out.
# 5. Points are medians across people and bars span the middle half; the y axis is logarithmic; the shaded band is 0.75 to 1.33.
fig, axs = plt.subplots(1, 3, figsize=(7.2, 3.0), sharey=True, gridspec_kw=dict(wspace=0.06, width_ratios=[1.3, 1, 1]))
for ax in axs:
    ax.axhspan(0.75, 1.33, color="#E4E4E4", zorder=0, lw=0); ax.axhline(1.0, color="#9A9A9A", lw=0.6, zorder=1)
    ax.set_yscale("log"); ax.set_ylim(0.3, 9); ax.yaxis.set_major_locator(FixedLocator([0.5, 1, 2, 4, 8])); ax.yaxis.set_major_formatter(FixedFormatter(["0.5", "1", "2", "4", "8"])); ax.yaxis.set_minor_locator(NullLocator())
ax = axs[0]
for D in [0.1, 0.3, 0.5]:
    pt(ax, D-0.045, *mq(O_[O_.depth == D].crit_over_det), GREY, "o", label="no noise" if D == 0.1 else None)
    q_ = L2_[(L2_.noise == "ten times quieter") & (L2_.depth == D)]; h_ = L2_[(L2_.noise == "human-sized noise") & (L2_.depth == D)]
    pt(ax, D-0.015, *mq(q_.t50_over_det), BLUE, "s", label="a tenth of a person's noise" if D == 0.1 else None)
    pt(ax, D+0.015, *mq(h_.t50_over_det), RED, "^", label="a person's noise" if D == 0.1 else None)
    pt(ax, D+0.045, *mq(h_.t50_over_noise), RED, "^", filled=False, label="same, corrected for noise" if D == 0.1 else None)
ax.set_xlim(0.0, 0.6); ax.set_xticks([0.1, 0.3, 0.5]); ax.set_title("Fed the true rates", x=0.09); ax.set_ylabel("true duration ÷ forecast")
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.0), handletextpad=0.3, borderaxespad=0.2, labelspacing=0.35)
ax = axs[1]
for D in [0.3, 0.5]:
    a_ = L3_[(L3_.sessions.str.startswith("as designed")) & (L3_.depth == D)].iloc[0]; c_ = L3_[(L3_.sessions.str.startswith("closer")) & (L3_.depth == D)].iloc[0]
    pt(ax, D-0.02, a_.ratio_med, a_.ratio_q25, a_.ratio_q75, INK, "D", label="rates taken far below" if D == 0.3 else None)
    pt(ax, D+0.02, c_.ratio_med, c_.ratio_q25, c_.ratio_q75, INK, "D", filled=False, label="rates taken close below" if D == 0.3 else None)
ax.set_xlim(0.2, 0.6); ax.set_xticks([0.3, 0.5]); ax.set_title("Fold placed by a line", x=0.11); ax.set_xlabel("how far past the fold the push goes (Hz)")
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 1.0), handletextpad=0.3, borderaxespad=0.2, labelspacing=0.35)
ax = axs[2]
for D in [0.3, 0.5]:
    pt(ax, D-0.02, *mq(fc_[(fc_.noise == "ten times quieter") & (fc_.depth == D)].r), BLUE, "s")
    pt(ax, D+0.02, *mq(fc_[(fc_.noise == "human-sized noise") & (fc_.depth == D)].r), RED, "^")
ax.set_xlim(0.2, 0.6); ax.set_xticks([0.3, 0.5]); ax.set_title("Whole protocol", x=0.11)
ax.text(0.59, 0.86, "pass band", ha="right", va="center", fontsize=7, color="#6B6B6B")
for ax, L in zip(axs, "abc"): panel_letter(ax, L, dx=0.0)
fig.savefig("tapping_instrument_check.png")
found = render_check(fig, final_width_in=final_w, min_pt=min_pt); findings = {k: v for k, v in found.items() if v}
saved_dpi = round(Image.open("tapping_instrument_check.png").info.get("dpi", (0,))[0], 1) or 400
saved_w = round(Image.open("tapping_instrument_check.png").size[0] / saved_dpi, 2)
print(f"layout check: {saved_w} in wide (target {final_w} in);", f"found {findings}" if findings else "not checked" if () in found.values() else "nothing found")
for stale in (*scratch.glob("whole.png"), *scratch.glob("crop_*.png")): stale.unlink(missing_ok=True)
im = Image.open("tapping_instrument_check.png"); w = round(final_w * 100)
im.resize((w, round(im.height * w / im.width))).save(scratch / "whole.png")
for letter, box in panel_crops(fig, dpi=saved_dpi).items(): Image.open("tapping_instrument_check.png").crop(box).save(scratch / f"crop_{letter}.png")
print(f"saved in {scratch}: whole.png", *sorted(p.name for p in scratch.glob("crop_*.png")))
plt.close(fig)

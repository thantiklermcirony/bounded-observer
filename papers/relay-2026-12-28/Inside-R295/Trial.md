# Four delays, one detector

Daniel John Murray · Bounded Observer · R295 · 27 December 2026 UTC

[Guide](README.md) · [Return law](Return.md) · [Outside weight](Mass.md) · [Arithmetic](trial.py) · [Cutoffs](trial.txt)

This is a proposed experiment. It needs no complete list of internal states and no uniform preparation. Choose a single fixed preparation supported in the return subspace. Fix one static generator and one return measurement. The narrower model says the occupied energies fit in some interval of width $2\pi\hbar/T$. Its center can be unknown.

## Procedure

On each independent fresh run, choose exactly one delay by an independent draw. Make no intervening measurement. Count one success if the detector sees the preparation subspace at the chosen time. Preserve each draw, its result and any missing event. Use the same state, preparation route and detector throughout.

| Delay | Draw probability |
|---|---:|
| $T$ | 27% |
| $3T/2$ | 42% |
| $2T$ | 25% |
| $3T$ | 6% |

This rounded design lets all rejection arithmetic use rational bounds. Fix the sample size and rule before collection. The calculation assumes all selected runs are counted. Unrecorded loss, delay-dependent control and drift can invalidate the inference.

## Why so few returns matter

Let $f$ be the pooled probability of a return. The [majorant](Return.md) at tangent point $v=0$ gives

$$
 \frac{\sqrt2-1}{4}\le \sum_i a_i\sqrt{p_i},\qquad
 a=\left(\frac38+\frac{3\sqrt2}{16},\ 1,\ \frac{1+\sqrt2}{4},\ \frac{3\sqrt2}{16}-\frac18\right).
$$

By weighted Cauchy–Schwarz the right side is at most $\sqrt{f\sum_i a_i^2/w_i}$ for the draw probabilities $w_i$. Bounding $\sqrt2$ by rational numbers gives $f>0.001886$. The exact optimal schedule guarantees about 0.00190134. No approximation to the optimal schedule is needed for the stated test.

**Primary ideal design.** In 5,000 fresh trials, reject the combined narrow model at 1% if there are at most **two** returns. The exact binomial tail at the rounded lower bound is about 0.00438175. Three returns would give 0.01555859. At a preselected 2,500 trials, zero returns suffice. These are alternative designs. Do not test repeatedly and select the first threshold crossed.

**Separate tolerance design.** If each time differs by at most $0.001T$ from its assigned value, centering the occupied spectrum bounds the change in the projected state amplitude by $\pi/1000$ on each prepared input. This follows by integrating the unitary derivative. The same bound applies to the square root of the pooled return probability by the reverse triangle inequality on the weighted list. If other errors together can reduce pooled probability by at most $10^{-4}$, the floor remains above $(0.0434-22/7000)^2-10^{-4}$ rounded down to 0.00152. For 5,000 trials use at most **one** return. Its tail is below 0.00429. These tolerances require independent calibration. Confidence errors in the calibration need their own budget.

## How much spectral weight is missing?

Keep the exact delay and observation assumptions but remove the width restriction. Let $\eta$ be the prepared spectral weight outside any chosen interval of width $2\pi\hbar/T$. Apply Cauchy–Schwarz with the same draw probabilities to the [mass certificate](Mass.md). Its [exact calculation](mass.py) bounds the coefficient by 1.27, giving

$$
 \eta\ge0.054983-1.27\sqrt f.
$$

With **no returns in a preselected 5,000 trials**, $\sqrt f<0.03035$ is a conservative one-sided 99% confidence statement, since $(1-0.03035^2)^{5000}<0.01$. Thus at least **1.64%** of the prepared spectral probability lies outside every such interval with that confidence, under the remaining assumptions. The *same* event controls all interval centers. No scan over centers or multiple comparison is needed. The exact population claim of at least 5.4983% requires four true zeros.

The [five-energy example](Threshold.md) is an explicit alternative that would always give zero in the ideal test. A failure of the narrower model alone cannot decide whether the underlying cause is excess spectral width, a preparation error, or a change of dynamics. No outcome here would establish a universal theory.

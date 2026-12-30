# Finite rescue windows in NRF2-active cancer: an exact relation between recovery and commitment

**Daniel John Murray · Hypothesis article · Accepted for publication in *Advances in Redox Research* on 29 December 2026**

[Illustrated overview](https://thantiklermcirony.github.io/bounded-observer/rescue-window.html) · [Mathematical proof file](../formal/RescueWindow.lean) · [Earlier corrected preprint](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7427059) · [Programme overview](programme-overview.md)

**Can the speed of recovery from a small disturbance tell us how long rescue remains possible under greater stress?** This is the programme's flagship biological hypothesis. It asks whether the time left before an irreversible change can be inferred from measurements made while a system can still recover.

In the paper, rescue means a specified intervention restores durable cell growth under a defined experimental endpoint. Commitment is the loss of that possibility. The timing is specific to the system, the intervention and the endpoint.

## What the mathematics says

Imagine a system that takes progressively longer to return to its stable state. In a fold model, that state meets an unstable one and disappears. Beyond the threshold, passage through the same region can still be slow. With a shared kinetic scale, the two times carry information about each other.

Let $\lambda$ be the recovery rate at a matched distance on the stable side. Let $t$ be the model's deterministic passage time between specified sections on the other side. For the common quadratic model with positive, finite entry and exit distances,

$$
0<\lambda t<2\pi .
$$

A single recovery rate therefore puts a [sharp upper bound](../formal/RescueWindow.lean#L130) on the passage time. Many different passage times fit the same recovery rate. The [product tends to 2π](../formal/RescueWindow.lean#L494) in the threshold limit with fixed positive sections. Replacing the finite relation with that limit can overstate the available time.

For a more specific forecast, suppose preparation is at equilibrium, the rescue changes only the stability margin, its effect is immediate and persistent, and the same dynamics with constant mobility apply throughout. Denote the recovery rates at preparation, the mirrored condition and rescue by $\lambda_i,\lambda_m,\lambda_R$. The [three-rate theorem](../formal/RescueWindow.lean#L269) gives

$$
t=\frac{2}{\lambda_m}
\left[
\arctan\left(\frac{\lambda_i}{\lambda_m}\right)
+\arctan\left(\frac{\lambda_R}{\lambda_m}\right)
\right].
$$

This route predicts a model boundary. Using it to forecast durable recovery requires an additional link between that boundary and the cell outcome. Where the entry and exit are unknown, finite forecasts need independent calibration or a declared training set.

## What could overturn the hypothesis?

A convincing test would fix the model and its calibration before scoring new outcomes. The key question is whether it predicts the timing of durable rescue in held-out data better than alternatives. The article specifies how to distinguish support, failure and inconclusive evidence. It also separates deterministic passage from an observed 50%-of-control rescue endpoint.

If the kinetics differ across the transition, the relationship can change. The [unequal mobility calculation](../formal/RescueWindow.lean#L1144) makes that dependence explicit. A successful fit to the recovery side alone cannot certify what happens across the threshold.

## Evidence and article status

Lean checks deterministic mathematical statements under their hypotheses. The paper also uses simulations and published source data. Those analyses do not establish the paired forecast in living cells. The biological prediction remains open. This work supplies no clinical treatment window.

The journal accepted the hypothesis article. The linked SSRN manuscript is an earlier version with a different title. The journal version of record has not been confirmed here. The public [claims register](claims.md) keeps the mathematical and biological questions separate.

# A test that could distinguish the two assignments

[Overview](README.md) · [Derivation](Twin/README.md) · [Computed targets](Twin/results.txt)

**Status.** Proposed test for an independent solver. The supplied symbolic and numerical calculations use known solutions. They are development checks. There are no blind measurements, measured error bars or real-world detections in this edition.

## The question

Can an observer using only longitudinal clock records separate a change in scalar coupling from energy carried by gravitational polarization? First match all passive records. Then probe the response while keeping the polarization data fixed. Use a separate preparation with a correlated polarization as a negative control.

## Freeze the design before collecting data

1. Use a ring of length $2\pi$ in the area coordinates of [Wave](Wave/README.md). Prepare either a nonzero even pulse, a standing odd wave, or a mixture with compatible total momentum. Include smooth cases that were never used in fitting. Record the preparation independently of the readout.
2. Construct paired baseline solutions with $r=1/4096$. In the first set $\kappa=r^2,B=0$. In the second set $\kappa=r^2/2,B=r\theta/2$. Keep the longitudinal normalization the same. Compute the metric by an independent evolution or constraint solver. Verify that the scalar, lapse and signed acceleration match in the baselines before proceeding.
3. For each background, prepare the scalar velocity offsets $0,+3,-3$ at area time one. Keep the initial transverse polarization and its velocity fixed within the triplet. In a separate control triplet shift the polarization velocity with the scalar in the second model. Solve all constraints afresh.
4. Conceal the model label and offsets from the recorder until the measured clock histories and uncertainty estimates are saved. Use the same stations and orientation. For each run compare the local proper-clock rate to the material clock at $6-\pi$ and $6+\pi$. Subtract the known clock background as in [Clock](Clock/README.md).
5. Unmask the offsets and compute $S=D_{+3}+D_{-3}-2D_0$. A bound $e$ on each corrected log reading gives a worst-case uncertainty $4e$ on $S$. Include preparation, timing, reference drift and numerical error. Do not discard a run after inspecting $S$.

| Predicted second difference | Approximate value |
|---|---:|
| Unpolarized baseline with scalar-only offset | $6.23651159\times10^{-7}$ |
| Equal-share twin with scalar-only offset | $3.11825580\times10^{-7}$ |
| Equal-share twin with deliberately correlated offset | $6.23651159\times10^{-7}$ |

Use the exact formula $\kappa k^2\log(b/a)$ for the independent runs and the combined coefficient $r^2$ for the correlated run. If the error intervals overlap, report the result as inconclusive. If a result is inconsistent with its known preparation and total error, investigate constraint drift, control leakage and the wave law. A passing solver test supports the calculation only. A physical experiment would need a system realizing the stated dynamics and controls.

## A second check without fitting

Choose a new center time, offset magnitude and signal after the decoder is fixed. Predict the rescaled second difference and the signed acceleration response. Against a separately retained spatial slice, check the derivative reconstruction in the energy norm. A nonzero mismatch exceeding the propagated error falsifies the conjunction of the implementation and model assumptions. A discrepancy in the passive records invalidates the matching premise before it tests the intervention.

## Use one world for the coupling measurement

The [local construction](Twin/README.md) assigns three disjoint patches of one initial slice. Freeze the stations at $-1,0,1$, their scalar velocity offsets at $-3,0,3$ and the end time at $1.3$. The patches have flat cores of radius $0.35$ and supports of radius $0.45$. Confirm zero change in initial momentum and the required change in initial metric time derivative. Mask the scalar share. Use the three corrected clock readings to compute $S$ as before. Unmask the labels after recording the numerical errors.

The predicted values are $1.40743159\times10^{-7}$ and $7.03715795\times10^{-8}$. Require per-site log errors below $8.79\times10^{-9}$ for worst-case separation. The [supplied simulation](Twin/results.txt) is a disclosed development calculation. A new test could use evolution in physical space with grid refinement independent of the Bessel expansion. As a negative control shift the transverse mode along with the scalar in the second model and predict restoration of the larger value.

The hardest premise is independent control. The short local protocol avoids a global reset but still assumes matched patches, a prepared initial slice and later comparison of records. It does not supply three long histories for reconstructing an arbitrary unknown wave.

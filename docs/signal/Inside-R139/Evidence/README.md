[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Evidence/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# How much of the qubit's phase survives a readable record?

**A measurement on one pulse shape predicts the loss of phase coherence on a second shape to about 2.1 percentage points RMS.** The receiver can still distinguish the qubit's two energy states after most of the phase contrast between them has disappeared. This is a measured cost of obtaining a record in one device. Its units are fractional coherence. No heat or work was measured in this comparison.

[Offline calculation](../../../../papers/signal-2026-12-25/Inside-R139/Evidence/check.py) · [All 12 comparisons](../../../../papers/signal-2026-12-25/Inside-R139/Evidence/check.txt)

## A calibration that can fail

Bultink and colleagues sent a microwave pulse into a resonator coupled to a superconducting qubit. In one set of trials they prepared either energy state and recorded the output voltage. In another set they applied the pulse to a superposition and measured the amplitude of the resulting Ramsey fringe, letting its phase shift in the fit. These are distinct measurements of the same readout process. [Bultink et al., Applied Physics Letters 112, 092601 (2018)](https://doi.org/10.1063/1.5015954), [Fig. 1 and experimental procedure](https://arxiv.org/pdf/1711.05336#page=2).

Let $S$ be the separation of the two main voltage peaks divided by their average standard deviation. Let $C$ be the measured magnitude of the off-diagonal density matrix element divided by its zero-drive value for the same measurement window. This normalization removes a common baseline loss. In the authors' convention for phase-preserving amplification,

$$
S^2=4\eta\beta_m,\qquad \beta_m=-\log C,\qquad
C_{\rm pred}(S)=\exp[-S^2/(4\eta)].
$$

The model assumes linear dispersive response, optimal integration of both voltage quadratures and a resonator emptied at the end of the pulse. The amplifier's unavoidable additional noise is included in the convention for unit efficiency. [Equation 2](https://arxiv.org/pdf/1711.05336#page=2), [note 17](https://arxiv.org/pdf/1711.05336#page=5), [derivation](https://arxiv.org/pdf/1711.05336#page=6).

Using both measured quantities to estimate $\eta$ and checking this equation on the same pair would be circular. Instead, fix **$\eta=0.165\pm0.002$** from the first pulse in Fig. 1. Keep that value for the same apparatus driven with the irregular envelope in [supplementary Fig. S2, bottom panel](https://arxiv.org/pdf/1711.05336#page=9). Use the black square at each drive to predict the corresponding green circle, with only the zero-drive circle setting the reference. The authors also report a second fitted efficiency of $0.167\pm0.005$. It is unused here. They already tested the stability of efficiency under pulse changes. This is a retrospective numerical check of their result.

| Second pulse drive | Measured $S$ | Measured $C$ | Predicted $C$ |
|---|---:|---:|---:|
| 0.100 V | 0.479 | 0.663 | 0.707 |
| 0.167 V | 0.896 | 0.297 | 0.297 |
| 0.200 V | 1.095 | 0.189 | 0.163 |
| 0.267 V | 1.445 | 0.060 | 0.042 |
| 0.400 V | 2.128 | 0.008 | 0.001 |

Across all 12 nonzero drives, the unweighted RMS difference in normalized coherence is **0.0210**. Halving or doubling the calibrated efficiency raises it to 0.1330 or 0.1475. The largest absolute miss is 0.0440. **Eleven of twelve measured coherences exceed the prediction.** This directional residual deserves attention even though the average error is small. The points share calibration and normalization. The highest drives approach the floor for estimating a nonnegative fringe magnitude. We cannot distinguish fitting bias, drift or imperfect dynamics using this figure.

A second comparison drops the efficiency and the entire voltage axis. If $S$ scales linearly with pulse amplitude $a$, doubling amplitude gives $C(2a)=C(a)^4$. The six available doublings have RMS discrepancy **0.0411**, compared with **0.1662** for $C(2a)=C(a)^2$ as would follow from dephasing proportional to amplitude. Several pairs reuse points. Doubling amplitude and repeating a pulse are different interventions.

## Can many gentler readings escape the cost?

Suppose each pulse sees the same stable binary state in the energy basis, returns the resonator to vacuum, and adds independent equal-variance Gaussian noise. Assume equal prior probabilities, fixed efficiency, multiplicative unconditioned phase losses and no feedback. For a pulse with separation $S_i$, the standardized voltage has means $\pm S_i/2$ and unit variance. The optimal sum weights voltage $i$ by $S_i$. Its squared separation is therefore $S_{\rm tot}^2=\sum_i S_i^2$. Writing $\Phi$ for the standard normal distribution function gives

$$
P_{\rm correct}=\Phi(S_{\rm tot}/2),\qquad
C_{\rm tot}=\prod_i C_i=\exp[-S_{\rm tot}^2/(4\eta)].
$$

Under these conditions splitting the signal into weaker readings buys no extra phase contrast at fixed accuracy. With the measured calibration, **75% correct permits at most 6.35% of baseline coherence**. Keeping half the coherence permits at most **63.24% correct**. These are conditional consequences. The experiment reports ensemble fringe amplitudes and fitted peak separations, without testing this repeated protocol or directly counting these success rates.

**A next test.** Randomly interleave a pulse of amplitude $a$ with four reset-separated pulses of amplitude $a/2$. Include matched zero-drive controls for both sequence durations. Compare joint voltage covariance, empirical state assignment errors and baseline-normalized Ramsey contrast. Equality of the two predicted contrasts follows from independent accumulation. Residual resonator fields, correlated receiver noise, transitions of the qubit or measurement-conditioned correction could break the assumptions.

## What the replay establishes

Run `python check.py` with Python 3.8 or later. Optionally pass a local copy of the [source PDF](https://arxiv.org/pdf/1711.05336) to verify the marker centres and axis ticks in the pinned PDF image. The script reads solid marker interiors separately from dashed fit lines. Moving each marker and axis tick by up to one pixel and varying the calibration by its reported width gives an RMS upper envelope of 0.0459. This is a graphical sensitivity calculation, with no statistical coverage claim.

The voltage peaks themselves come from two-Gaussian fits that set aside spurious components linked to preparation errors and transitions. The Ramsey magnitudes also come from fits. [Analysis and exclusions](https://arxiv.org/pdf/1711.05336#page=3). Raw voltages, fit covariance and an independent device replication are absent from this replay. The comparison tests conventional dispersive readout. It gives a target for an autonomous clock model that must explain both the retained record and the damage to the next phase measurement. It supplies no identification of this qubit with a proposed field oscillator.

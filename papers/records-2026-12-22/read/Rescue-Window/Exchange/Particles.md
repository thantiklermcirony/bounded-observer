[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Exchange/Particles.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which bit of the past should a particle observer keep?

**Bounded Observer · Secondary analysis · 21 December 2026**  
[Guide](README.md) · [Saved plan](Particle-plan.md) · [Main results](../../../collection/Rescue-Window/Exchange/particle-results.txt) · [Exploratory checks](../../../collection/Rescue-Window/Exchange/onebit-results.txt) · [Lean identities](../../../collection/Rescue-Window/Exchange/ReturnMemory.lean)

**The result in one sentence.** An observer that sees a particle now predicts its position one second later more accurately if it remembers the previous position. A single bit indicating which side of its expected previous position it came from retains **65.2% of the gain** in this analysis.

[Lokesh Muruga, Felix Ginot, Sarah A. M. Loos and Clemens Bechinger](https://www.nature.com/articles/s41567-026-03442-w) demonstrated that delayed observations of a trapped particle in a viscoelastic fluid reveal useful information about hidden degrees of freedom. They also extracted work. Their [public experimental archive](https://doi.org/10.5281/zenodo.19881972) makes a separate forecasting question possible. All reported measurements belong to that group. This study tests position prediction. It does not re-estimate their work extraction or claim priority for the memory effect.

## 1 · What was fixed before opening the positions

The [local plan](Particle-plan.md) was saved after seeing the publication, file list and authors' programs. It is a dated working record, without outside registration or blinding. Nine consecutive one-hour files under Raw_Data_Fig_1-3 contain 3,240,000 frames in total. As in the authors' Data_Analyzer.m, use the first position column, subtract each file's mean, convert at 16 nm per pixel and use a 0.01 second frame interval. The MATLAB files store the transposed array on disk. This centring uses the full recording including later times, a retrospective calibration also checked below with earlier data only.

Use the same 3,399 target times per file at one-second intervals, after reserving 200 seconds of prehistory and one second of future. Predict position one second ahead. Train ordinary least squares on eight files, evaluate on the ninth and rotate through all files. Report $`100(1-\mathrm{SSE}_{\rm added}/\mathrm{SSE}_{\rm baseline})`$ after pooling squared errors, with positive values indicating improvement.

| Present baseline | Added record | Error reduction | Files improving |
|---|---|---:|---:|
| Linear | Position 1 second before | **10.612%** | 9/9 |
| Linear | Position 200 seconds before | −0.014% | 5/9 |
| Cubic | Position 1 second before | 10.635% | 9/9 |
| Cubic | Earlier position above 70 nm | 2.701% | 9/9 |
| Cubic | Position 200 seconds before | −0.015% | 5/9 |

Root mean squared error fell from 43.20 to 40.84 nm in the main comparison. Individual improvements ranged from 7.86% to 12.77%. Consecutive files can share calibration and bath conditions. Neighbouring forecasts share observations. These are nine held-out blocks within one experiment. No independent-frame significance test was used.

**A direct comparison with little modelling.** Stratify by file and by 1 nm intervals of the current measured position. Within each interval subtract the mean outcome for earlier position at most 70 nm from the mean for earlier position above 70 nm. Weight by the smaller count, omitting intervals missing either group. At one second of history the weighted difference now is **0.00215 nm**, yet one second later it is **25.02472 nm**. The later difference was positive in all nine files. At 200 seconds of history the corresponding differences were 0.00519 and 1.26417 nm. The tiny present mismatch is an average over bins, not a statement of instrument precision or exact matching of physical states. Weight totals were 2,711 and 3,099. They cover only the regions with overlap.

## 2 · What the determinant predicts

Let $U,X,Y$ be standardized past, present and future samples from a stationary scalar process with equal time gaps. Write $r=\mathrm{corr}(U,X)=\mathrm{corr}(X,Y)$ and $s=\mathrm{corr}(U,Y)$. Subtract the best linear prediction from the present at both ends. The residuals $A=U-rX$ and $B=Y-rX$ have variance $V=1-r^2$ and covariance $C=s-r^2$. When $V>0$ set $\rho=C/V$.

Linear prediction with the extra past reading leaves variance $V-C^2/V$. The fractional gain is $\rho^2$. The normalized residual covariance is $`K=\begin{pmatrix}1&\rho\\ \rho&1\end{pmatrix}`$. For $|\rho|<1$ define $`\eta=\mathrm{artanh}\,\rho`$. Then

$$\boxed{\quad\frac{\mathrm{new\ error\ variance}}{\mathrm{old\ error\ variance}}=\det K=1-\rho^2=\mathrm{sech}^2\eta.\quad}$$

This is exactly the function of rapidity in [the matched reversal calculation](../Commands/Undo.md). Here it follows from least squares. If the three variables are jointly Gaussian, the conditional mutual information in nats is $-\frac12\log\det K=\log\cosh\eta$. The [return polynomial](Return.md) evaluated on $K/2$ gives the same determinant after scaling. A real covariance matrix can be represented by a positive two-by-two matrix. This algebra alone supplies no evidence of a quantum bath or curved laboratory space.

For Gaussian residuals keep only the sign of $A$. The residual is independent of $X$, and $E[B\mid A]=CA/V$. Since $E|A|=\sqrt{2V/\pi}$, the binary predictor removes $(2/\pi)C^2/V$ of the variance. It retains **$`2/\pi=63.662\%`$** of the full linear gain. This is a conditional prediction from a familiar Gaussian calculation. [Lean](../../../collection/Rescue-Window/Exchange/ReturnMemory.lean) checks the linear optimum, variance identities and the implication of the stated sign moment. Gaussian integration and physical modelling remain separate.

## 3 · Exploratory comparisons selected after the main result

The following choices were made after examining the first output. Fit past on present using **training files only**. At the time of the current observation keep one bit saying whether the earlier measurement exceeded that fitted value. The observer must have had access to the earlier measurement until this comparison could be made. This is a one-bit summary for the forecast, not a device that stored one bit from the instant of the earlier reading.

| Earlier information available alongside the present | Linear-baseline squared-error reduction |
|---|---:|
| Earlier value above 70 nm | 2.605% |
| Earlier value above the file centre | 5.748% |
| Earlier value above the present | 6.360% |
| Earlier value above the prediction from the present | **6.921%** |
| Full earlier value | **10.612%** |

The gain ratio is 0.65215 versus 0.63662 in the Gaussian model. All nine blocks improve under the residual sign rule, although the rule is not best among the binary candidates in every file. With the first four files for training and the last five for evaluation, residual statistics of the training set predict 11.20% and 7.13% for the full value and sign. The later measurements give 10.12% and 6.61%. This is a cross-check within an already explored archive. It is not an independent prospective validation.

Shifting the sampling grid by 0.1 to 0.9 seconds gives 10.03–10.59% for the full past and 6.12–6.85% for its residual sign. Replacing whole-file centring by the mean of the initial 200 seconds per recording gives 13.24% and 8.25%. With that early calibration and a forward split training only on the first four records the gains are 11.93% and 7.62%. Calibration affects the magnitude materially, while all these tests preserve the direction.

## 4 · Is there only a noisy instrument behind the gain?

A single exponential sampled with independent white measurement noise can already produce a positive gain. For positive integer lags let $r_k=u a^k$. Then $r_2-r_1^2=u(1-u)a^2$. A second determinant uses no zero-lag entry and must vanish in that population model.

$$H=r_1r_3-r_2^2.$$

For two positive exponential modes it becomes $uvab(a-b)^2$ where $r_k=ua^k+vb^k$. For gaps of 0.1, 0.25 and 0.5 seconds, the estimates of H are positive in all nine recordings, averaging 0.01395, 0.00973 and 0.00796. At one second the mean is 0.00576 with eight positive. At five seconds the mean is −0.00051 with only three positive. These exploratory estimates include finite-sample bias and correlated sampling. They motivate testing beyond the one-mode plus white-noise explanation. They cannot distinguish bath modes, correlated detector error, drift or nonlinear dynamics by themselves.

## 5 · What carries to the other chat's redox question?

* [Aburto et al.](https://doi.org/10.1111/bph.70246) report a near-steady NADPH concentration under changed turnover. A visible stock can conceal flow. The control itself can affect endogenous kinetics.
* [Taye](https://www.sciencedirect.com/science/article/pii/S0378437126009891) obtains a reconstruction in a specified reciprocal motor. The symmetry and calibration are substantive premises.
* [Muruga et al.](https://www.nature.com/articles/s41567-026-03442-w) supply the experimental archive analysed here.
* The [Kovacs preprint](https://arxiv.org/abs/2612.20886) studies how the matched observable changes the later signal. The [Mpemba preprint](https://arxiv.org/abs/2612.19028) gives nonlinear alternatives to simple modal interpretations. Neither is a validation of a cellular law.

A mathematical discriminator follows from the proposed matched-state holding-effort difference $d(t)=A e^{-\gamma t}$. Equally spaced differences must obey $d_k d_{k+2}-d_{k+1}^2=0$. For a common rate, the rows from different histories must also be proportional, so every two-by-two minor of the history-by-time array vanishes. A nonzero minor beyond correlated measurement and matching uncertainty rejects that separable description. A vanishing minor alone is insufficient. The rate also needs to agree with an independent estimate and the measurement must not change the dynamics in a history-dependent way. No such matched biological series was tested here.

# R597 · A spatial record and its limits

**Bounded Observer research programme · 2 January 2027 UTC · Local mathematical review**

[Overview](../Where-we-stand-R597.md) · [Try the five-site design](../R597-five.html) · [Replay](../R597-replay.txt) · [Previous result](../Draft-R596/README.md)

A room moving as a whole can hide a local loss. We added spatial fluctuations in one direction to the R596 reader and found a way to reduce their effect. The protected record occupies five sites. Its response to a uniform signal is one. Its response to the selected wave is zero. The same pattern amplifies some other waves.

## Four findings

| Question | Result | Where to check |
|---|---|---|
| How much does the original homogeneous reader need to hear? | A fair **single bit** is enough to outperform every isolated one-cell decision in the stated finite range. This sharpens the sufficient four-bit message in R596. | [Decision proof](Local.md) · [Rational bounds](localenv.txt) |
| Can a spatially varying reader imitate the signed gas? | For the calibrated launch family, two optical tidal readings and one rate of change separate reader stress and gas bias. Recovering the reader coefficient also needs density above cutoff. | [Local inverse](Witness.md) · [324 examples](witness.txt) |
| Do spatial fluctuations change the decision problem? | In the selected band, even the complete level record of all other cells can leave a positive error for one retained cell. | [Coupled equations](Spatial.md) · [Reverse calculation](Reverse.md) · [Lower bound](Band.md) |
| Can the same level alphabet protect a record? | Five sites suffice to cancel the target wave exactly, with a proved shortest span on this grid. A separate theorem limits perfect suppression over a fixed open band. | [Construction](Five.md) · [Finite-alphabet obstruction](Gap.md) |

## Compare like with like

The original one-bit result assumes only homogeneous dynamics or an extra weak independent Gaussian channel. The [sound calculation](Sound.md) is a separate check on a prescribed metric and a different band. In [Band](Band.md) the geometry, gas, axial light and reader all respond. The spatial part is a *quadratic* model of those perturbations. The homogeneous part may retain its full R596 nonlinear evolution. We have no bound on the mixed and higher spatial orders. The construction gives conditional comparisons, without deriving the Einstein equations or a quantization prescription from observer assumptions.

For the same spatial model and one million cells, the worst of the six errors for a single active cell exceeds 441 parts per million. A coherent five-site preparation with joint recovery has worst error below 25 parts per million. These are bounds for different resource budgets. The experimental cost of the preparation and joint recovery is open. A comparison with arbitrary five-site codes or a measurement on the entire environment would be a different task.

## Reproducibility

Keep Draft-R595 and Draft-R596 alongside this folder. Use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, assertions enabled and a matching Mathlib environment under Lean 4.37.0-rc2. Run by absolute path in that environment if necessary.

    python -B verify.py
    python -B verify.py --strict --lean

Allow several minutes for the interval integrations and Lean checks. The first command checks the file list, nine pinned dependencies and eight changed or new scripts. Strict mode compares every transcript exactly, including the last printed digits of floating calculations. The Lean option compares the axiom reports with warnings treated as errors.

| Replay | What it tests |
|---|---|
| [adjoint.py](adjoint.py) · [output](adjoint.txt) | Outward interval bounds for all six central trajectories and the continuous band |
| [waves.py](waves.py) · [output](waves.txt) | Forward constraint, symplectic and tidal consistency at finite wave numbers |
| [cross.py](cross.py) · [output](cross.txt) | Six homogeneous and 24 spatial comparisons of the independent methods |
| [witness.py](witness.py) · [output](witness.txt) | Rational launch and inversion calculations |
| [band.py](band.py) · [output](band.txt) | Single-site error and common covariance obstruction |
| [protect.py](protect.py) · [output](protect.txt) | Encoded error, position budget, second cancellation and predictor constants |
| [sound.py](sound.py) · [output](sound.txt) | Prescribed-background mechanical control |
| [localenv.py](localenv.py) · [output](localenv.txt) | Single-bit upper bound, decision lower bound and leakage thresholds |

The 32 supporting Lean statements cover [the optical equations](Optics.lean), [the five-site filter and minimum span](FilterFive.lean), [periodicity and net signal](Period.lean) and [selected numerical inequalities](WaveBounds.lean). The spatial dynamics, kernel estimates, Fourier prediction argument and statistical bounds remain paper proofs with computational support. No physical measurement or external validation has occurred.

## Next decisive test

The five-site pattern cancels a known band. Local material disturbances can populate many bands at once. Derive the spectral support from the material and dynamics, allow mode interactions consistent with the constraints, and test whether a physically preparable code can still deliver the same advantage. The optical derivative offers an independent route if its finite-time measurement cost can be controlled.

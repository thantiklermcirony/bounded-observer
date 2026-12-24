[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R123/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R123 verification guide

[Research overview](README.md) · [Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R123/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R123/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R123/SHA256SUMS.txt)

Unzip into a clean directory. From **Inside-R123**, with assertions enabled, choose one run.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The standard-library run checks file digests, local Markdown targets, the theorem inventory and saved reports. The default adds all nine Python transcripts. The third recompiles the six Lean files with warnings treated as errors. The last also checks the offline page at widths 320, 390, 768 and 1200 with Python Playwright and an installed Chromium-family browser. No network connection or earlier research folders are needed during the replay.

Reference environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Lean 4.37.0-rc2 and precompiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. Differences in numerical libraries or printing can affect final digits. Check any difference before accepting a replay.

## Formal checks

| Source | Saved dependencies | Scope |
|---|---|---|
| [Transit](../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit.lean) | [29](../../../papers/records-2026-12-25/Inside-R123/Crossing/Transit-log.txt) | Integral reflection and strict separation by magnitude, narrowing with momentum, exact polynomial moment, design geometry and spin error from band edges. |
| [Memory](../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean) | [17](../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory-log.txt) | Weighted binary inequality, optimizing probabilities, endpoint cases and scalar overlap steps. |
| [Storage](../../../papers/records-2026-12-25/Inside-R123/Crossing/Storage.lean) | [21](../../../papers/records-2026-12-25/Inside-R123/Crossing/Storage-log.txt) | Inverse-root bounds, plateau integration, ramp and pressure, variation and the 5,733-bin lower bound conditional on the contrast estimate. |
| [Control](../../../papers/records-2026-12-25/Inside-R123/Control/Control.lean) | [13](../../../papers/records-2026-12-25/Inside-R123/Control/Control-log.txt) | Scalar steps in the short-interval extremum and comparison. |
| [Deposit](../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit.lean) | [12](../../../papers/records-2026-12-25/Inside-R123/Deposit/Deposit-log.txt) | Selected energy, matching, rotation and force identities. |
| [Recoil](../../../papers/records-2026-12-25/Inside-R123/Recoil/Recoil.lean) | [13](../../../papers/records-2026-12-25/Inside-R123/Recoil/Recoil-log.txt) | Selected energy, reaction, displacement and support estimates. |

These 105 statements use at most the standard axioms recorded in the logs. The verifier rejects unlisted theorems, placeholder proofs and additional reported axioms. The continuum matter theory, quantization choice, transfer inverse, storage instrument theorem, four-phase argument, many-spin estimate, integration by parts, sharp equal-bin argument, physical interpretations and complete chains of reasoning remain written mathematics. The finite checks have narrower claims.

## Reproducible calculations

| Computation | Output | What to check |
|---|---|---|
| [Histories](../../../papers/records-2026-12-25/Inside-R123/Crossing/history.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/history.txt) | Rational Bernstein bounds for both stress branches and the whole witness range. Binomial series with tails, band-edge spin errors and a union bound. The 50,000-spin calculation uses symmetry and second moments. |
| [Clock as storage](../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/storage.txt) | Pressure, phase rotation and recovery simulations at two resolutions. |
| [Exact threshold](../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/threshold.txt) | Rational series and trigonometric bounds separating 28,166 and 28,167 equal intervals. |
| [Unknown wait](../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.txt) | Asymmetric objectives, direct instruments for a six-level channel with transient leakage, qubit examples, and conserving dilations with a reference. |
| [Gate design](../../../papers/records-2026-12-25/Inside-R123/Crossing/modes.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/modes.txt) | Conservative characteristic mesh, determinant, one-mode profiles, matched pair and inverse convergence. |
| [Clock packet](../../../papers/records-2026-12-25/Inside-R123/Crossing/check.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Crossing/check.txt) | Integer horizon enclosures, rational margins, Fourier packet and partial receiver at two numerical resolutions. |
| [Density controls](../../../papers/records-2026-12-25/Inside-R123/Control/check.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Control/check.txt) | Pulse estimates, state-vector comparisons, local answer tables and short-interval limits. |
| [Absorbers](../../../papers/records-2026-12-25/Inside-R123/Deposit/check.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Deposit/check.txt) | Switch points, energy accounts, gravitational inversion and probe reactions. |
| [Moving receiver](../../../papers/records-2026-12-25/Inside-R123/Recoil/check.py) | [Report](../../../papers/records-2026-12-25/Inside-R123/Recoil/check.txt) | Error estimates, recoil, stress, pressure and tidal response. |

All inputs are theoretical or synthetic. The interactive history graph uses 400 midpoint steps for the difference of the reference centers. Its reported probability guarantees use the analytic bounds. The storage example sets the initial sign contrast to 0.96 for illustration.

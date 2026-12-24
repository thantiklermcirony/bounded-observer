[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R126/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R126 verification guide

[Research overview](README.md) · [Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R126/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R126/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R126/SHA256SUMS.txt)

Unzip into a clean directory. From **Inside-R126**, with assertions enabled, choose one run.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The standard-library run checks file digests, local Markdown targets, the theorem inventory and saved reports. The default adds all seven Python transcripts. The third recompiles the four Lean files with warnings treated as errors. The last also checks the offline page at widths 320, 390, 768 and 1200 with Python Playwright and an installed Chromium-family browser. No network connection or earlier research folders are needed during the replay.

Reference environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, Lean 4.37.0-rc2 and precompiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. Differences in numerical libraries or printing can affect final digits. Check any difference before accepting a replay.

## Formal checks

Each of the 140 theorem declarations has an individual dependency report. The verifier checks names, order, absence of placeholder proofs in these sources and the allowed Lean dependencies propext, Classical.choice and Quot.sound or subsets. The parts below are conditional on the inputs stated in the sources.

| File | Count | Formal scope |
|---|---:|---|
| [Travel](../../../papers/records-2026-12-25/Inside-R126/Packet/Travel.lean) · [log](../../../papers/records-2026-12-25/Inside-R126/Packet/Travel-log.txt) | 34 | Derivatives of the moving packet, residual cancellation, transport of mass across intervals, composition, interaction-picture bound, event bounds, scalar continuity and integrated flux identity. |
| [Scatter](../../../papers/records-2026-12-25/Inside-R126/Scattering/Scatter.lean) · [log](../../../papers/records-2026-12-25/Inside-R126/Scattering/Scatter-log.txt) | 32 | One-channel differential equation to rotating amplitudes, flux, integral estimates and scattering endpoints for an existing solution. |
| [Window](../../../papers/records-2026-12-25/Inside-R126/Finite/Window.lean) · [log](../../../papers/records-2026-12-25/Inside-R126/Finite/Window-log.txt) | 43 | Stationary weights, strip packing, Fourier cancellation for a finite clock, spectral dimension obstruction and two-energy window. |
| [Rank](../../../papers/records-2026-12-25/Inside-R126/Device/Rank.lean) · [log](../../../papers/records-2026-12-25/Inside-R126/Device/Rank-log.txt) | 31 | Two matching projections, overlap bounds, product expansions and Schmidt number inequalities for finite mixtures. |

Self-adjointness, domain and band estimates, continuum boundary integration, the multichannel transfer series, identifying the programmed observables with the abstract operators and the response classification include written arguments. The theorem list does not constitute a formal proof of the entire model.

## Calculation inventory

* [Packet bounds](../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Packet/bounds.txt). Rational estimates for both clocks, stress, errors and phase.
* [Readout matrices](../../../papers/records-2026-12-25/Inside-R126/Device/check.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Device/check.txt). Selected forward evolution matrices, high-precision phases, controlled addition and drift.
* [Three schedules](../../../papers/records-2026-12-25/Inside-R126/Device/switches.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Device/switches.txt). Positive-volume error bounds and simulated entanglement scores.
* [Finite clocks](../../../papers/records-2026-12-25/Inside-R126/Finite/check.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Finite/check.txt). Exact strip inequalities, numerical phase frames and time windows.
* [Two-channel transfer](../../../papers/records-2026-12-25/Inside-R126/Scattering/test.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Scattering/test.txt). Direct integration at smaller carrier values, including large reflections.
* [Timing](../../../papers/records-2026-12-25/Inside-R126/Time/check.py) · [output](../../../papers/records-2026-12-25/Inside-R126/Time/check.txt). Rational arrival estimates and postselection counterexamples.
* [Alternative clocks](../../../papers/records-2026-12-25/Inside-R126/rivals.py) · [output](../../../papers/records-2026-12-25/Inside-R126/rivals.txt). Forward phases, group delays and an order-of-magnitude sensitivity check.

All arithmetic is in model units. Software replay checks consistency. A physical discrimination would need independently established coupling and calibration uncertainties.

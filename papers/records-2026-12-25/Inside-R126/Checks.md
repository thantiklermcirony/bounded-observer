# R126 verification guide

[Research overview](README.md) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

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
| [Travel](Packet/Travel.lean) · [log](Packet/Travel-log.txt) | 34 | Derivatives of the moving packet, residual cancellation, transport of mass across intervals, composition, interaction-picture bound, event bounds, scalar continuity and integrated flux identity. |
| [Scatter](Scattering/Scatter.lean) · [log](Scattering/Scatter-log.txt) | 32 | One-channel differential equation to rotating amplitudes, flux, integral estimates and scattering endpoints for an existing solution. |
| [Window](Finite/Window.lean) · [log](Finite/Window-log.txt) | 43 | Stationary weights, strip packing, Fourier cancellation for a finite clock, spectral dimension obstruction and two-energy window. |
| [Rank](Device/Rank.lean) · [log](Device/Rank-log.txt) | 31 | Two matching projections, overlap bounds, product expansions and Schmidt number inequalities for finite mixtures. |

Self-adjointness, domain and band estimates, continuum boundary integration, the multichannel transfer series, identifying the programmed observables with the abstract operators and the response classification include written arguments. The theorem list does not constitute a formal proof of the entire model.

## Calculation inventory

* [Packet bounds](Packet/bounds.py) · [output](Packet/bounds.txt). Rational estimates for both clocks, stress, errors and phase.
* [Readout matrices](Device/check.py) · [output](Device/check.txt). Selected forward evolution matrices, high-precision phases, controlled addition and drift.
* [Three schedules](Device/switches.py) · [output](Device/switches.txt). Positive-volume error bounds and simulated entanglement scores.
* [Finite clocks](Finite/check.py) · [output](Finite/check.txt). Exact strip inequalities, numerical phase frames and time windows.
* [Two-channel transfer](Scattering/test.py) · [output](Scattering/test.txt). Direct integration at smaller carrier values, including large reflections.
* [Timing](Time/check.py) · [output](Time/check.txt). Rational arrival estimates and postselection counterexamples.
* [Alternative clocks](rivals.py) · [output](rivals.txt). Forward phases, group delays and an order-of-magnitude sensitivity check.

All arithmetic is in model units. Software replay checks consistency. A physical discrimination would need independently established coupling and calibration uncertainties.

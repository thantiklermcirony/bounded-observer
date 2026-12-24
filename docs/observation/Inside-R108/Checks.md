[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R108/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R108

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R108/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R108/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R108/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R108/Bridge-log.txt)

Extract the archive, enter Inside-R108 and run with assertions enabled. No network access or earlier edition is needed once dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses standard Python only and checks the file manifest, local Markdown targets and math delimiters, theorem names and saved dependency reports.
* Default mode also compares all seven computational transcripts. The reference environment uses Python 3.12 and NumPy 2.3.5. Library changes may affect printed last digits. Inspect the computations if transcripts differ.
* Lean mode recompiles the source with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode uses Playwright and a local Chromium-family executable. It independently recomputes the three readings, score, error factor, critical ratio and classifications across 480 settings at four widths and checks all presets, resets and local links. Lean and browser options may be combined.

## Scope of proof

The 28 Lean results check finite products and cancellation, signs and conjugation in a ring, equal-prior guessing, gain cancellation, decision margins, scalar pressure and work identities, the light-tail arithmetic, inequalities in the uniqueness estimate, the ratio endpoint and exact three-value fit in log coordinates, a critical ratio and three order inequalities. The code uses the ordinary Lean foundations reported in the log. It does not formalize the entire list construction, the waveform, the field limits, existence, the spacetime solution or the operator dynamics. These are written mathematical arguments and remain open to review.

## Computations

| Script | Transcript | Role |
|---|---|---|
| [Echo](../../../papers/observation-2026-12-24/Inside-R108/Field/check.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Field/results.txt) | Force, vacuum, projection, response signs and a small register |
| [Transmission](../../../papers/observation-2026-12-24/Inside-R108/Return/check.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Return/results.txt) | Separate 72-bit design, energy, cutoff and standing modes |
| [Joint](../../../papers/observation-2026-12-24/Inside-R108/Joint/check.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Joint/results.txt) | Exact combined allowances and two small matrix controls with overlapping noncommuting operations |
| [Order](../../../papers/observation-2026-12-24/Inside-R108/Joint/order.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Joint/order.txt) | Enumerated ordered records, sharp ratios, alternative clock constructions |
| [Journey](../../../papers/observation-2026-12-24/Inside-R108/Journey/check.py) | [Bounds](../../../papers/observation-2026-12-24/Inside-R108/Journey/results.txt) | Integer sites, decoder controls, scale and probability bounds |
| [Return loop](../../../papers/observation-2026-12-24/Inside-R108/Journey/mirror.py) | [Output](../../../papers/observation-2026-12-24/Inside-R108/Journey/mirror.txt) | Direct Hamiltonian evolution compared with the fold, tree controls and a variable-gate diagnostic |
| [Gravity](../../../papers/observation-2026-12-24/Inside-R108/Gravity/check.py) | [Output](../../../papers/observation-2026-12-24/Inside-R108/Gravity/results.txt) | Ricci tensor, interface, outgoing signs, stress, redshift and geodesic calculations |

The quantum toy for polarity is a finite oscillator and two two-level systems under prescribed scale histories. It tests the algebra even during overlapping interactions. It has no spatial front. The moving-gate diagnostic uses midpoint evolution, sampled at two resolutions with a rotating phase. It is a check on a small analogue. The continuum and enormous finite parameter choices are bounded on paper. No observation of the physical universe or independent human review is represented by a passing script.

[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R119/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# Replaying R119

[Overview](README.md) · [Offline demonstration](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R119/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R119/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R119/SHA256SUMS.txt)

Extract into a new directory. Run from inside **Inside-R119** with Python assertions enabled. Keep notes and generated files outside the extracted directory. The manifest covers every distributed file except itself.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The first command checks integrity, local Markdown targets and saved Lean dependency reports with the standard library. The second also reruns the nine Python calculations. The third adds proof compilation with warnings as errors. The fourth includes all of these checks and exercises the controls and links at widths 320, 390, 768 and 1200. The browser is optional for reading the papers. The local page has no network dependencies.

Reference environment for the replay uses Python 3.12.14 and NumPy 2.3.5. The browser test requires Playwright for Python and a Chromium-family executable. Put the compiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and dependencies on LEAN_PATH with Lean 4.37.0-rc2. Changing platform, versions or floating libraries may change a printed last digit. The verifier compares transcripts exactly after trimming boundary whitespace. Inspect the differences before accepting a different build.

## What Lean checks

| Statements | Source and dependency report | Boundary |
|---:|---|---|
| 9 | [Displaced](../../../papers/records-2026-12-25/Inside-R119/Offset/Displaced.lean) · [Report](../../../papers/records-2026-12-25/Inside-R119/Offset/Displaced-log.txt) | Sector estimates, inequalities and equality algebra for the three-level example. |
| 6 | [Shear](../../../papers/records-2026-12-25/Inside-R119/Action/Shear.lean) · [Report](../../../papers/records-2026-12-25/Inside-R119/Action/Shear-log.txt) | Matter rearrangement, removal of a common contribution, two-point identification and the withheld and missed-source identities. |
| 3 | [Entropy](../../../papers/records-2026-12-25/Inside-R119/Field/Entropy.lean) · [Report](../../../papers/records-2026-12-25/Inside-R119/Field/Entropy-log.txt) | Carry, tangent and finite mixture inequalities. |
| 9 | [Scale](../../../papers/records-2026-12-25/Inside-R119/Scale/Scale.lean) · [Report](../../../papers/records-2026-12-25/Inside-R119/Scale/Scale-log.txt) | Inversion, strict ordering, finite visibility identities, comparison of pairs, and scale algebra. |

All 27 declarations have individual dependency reports. The verifier rejects additional theorem declarations without corresponding reports and checks the reported axioms against the usual Lean set. The reduction of the physical models, optimization arguments, spectral results, recurrence theorem, analytic entropy bounds and continuum field equations remain written mathematics. Passing the scripts checks examples and certificates within their scope. It cannot establish that nature implements the assumptions.

## Calculations and transcripts

| Program | Results | What to inspect |
|---|---|---|
| [Displacement](../../../papers/records-2026-12-25/Inside-R119/Offset/check.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Offset/check.txt) | Full matrices for both shifts, random competitors, returned states and finite-width examples. |
| [Copies](../../../papers/records-2026-12-25/Inside-R119/Offset/many.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Offset/many.txt) | Fixed-response identities and examples at several widths. |
| [Pulses](../../../papers/records-2026-12-25/Inside-R119/Offset/pulse.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Offset/pulse.txt) | Fifty placements, finite interpolation and noncommuting pulse example. |
| [Widths](../../../papers/records-2026-12-25/Inside-R119/Anchor/check.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Anchor/check.txt) | 3,025 pairs, five isometries, rational bounds and conserving readers. |
| [Phase menu](../../../papers/records-2026-12-25/Inside-R119/Field/check.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Field/check.txt) | First entropy bound, clock constructions, randomized test, cyclic laws, coarse graining and translated-clock checks. |
| [One more digit](../../../papers/records-2026-12-25/Inside-R119/Field/extra.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Field/extra.txt) | Exact integer comparisons strengthening the level counts in the preceding row. |
| [Equations](../../../papers/records-2026-12-25/Inside-R119/Action/check.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Action/check.txt) | Noiseless gravitational histories and their scale twins, probe response and coupling reconstruction. |
| [Four records](../../../papers/records-2026-12-25/Inside-R119/Action/shear.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Action/shear.txt) | Twelve simulations with four windows, variable fluid and extra directional source. Imports the adjacent forward equations. |
| [Quantum scale](../../../papers/records-2026-12-25/Inside-R119/Scale/check.py) | [Output](../../../papers/records-2026-12-25/Inside-R119/Scale/check.txt) | Two contacts, sharp and distributed momentum, inverse examples and visibility inequalities. |

Synthetic data only. No empirical confidence is assigned to the full framework. The finite test probabilities in the field paper refer to prespecified trials under the stated null hypotheses.

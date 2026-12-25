[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R138/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R138

[Paper](README.md) · [Interactive results](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/index.html) · [IDA example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/Choice/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R138/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R138/SHA256SUMS.txt)

Extract the archive to a clean directory. From Inside-R138 with Python assertions enabled choose a command.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

Portable checks file hashes, local Markdown links, formula delimiters and saved Lean reports with standard Python. The default also runs ten scripts. Two scripts require NumPy. Lean mode adds recompilation of both files with warnings treated as errors. Browser mode needs Python Playwright and a Chromium executable. Everything runs offline once tools and dependencies are installed. Reference environment uses Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2 with mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e compiled and on LEAN_PATH. Floating point transcripts can depend on the numerical environment.

## Formal scope

| File | Named statements | Checked |
|---|---:|---|
| [Resonance](../../../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean) | 8 | Incidence solution and converse, monic interpolation, compatibility and factorization, determinant expansion, symmetric matrix rigidity and the joined implication from both records |
| [Motion](../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion.lean) | 13 | Local continuity and moment algebra, transformed wave operator and centre, oscillator residual after differentiation, phase contrast, scalar quartic tests, gradient discrepancy and identification of a restoring coefficient |

The 21 statements include intermediate steps. [Resonance dependencies](../../../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance-log.txt) and [Motion dependencies](../../../papers/signal-2026-12-25/Inside-R138/Motion/Motion-log.txt) are restricted to subsets of propext, Classical.choice and Quot.sound. The variational derivations, continuum calculus, empirical inputs, numerical findings and multi-field rank calculation have their own arguments and checks outside Lean.

## Replays

| Script | What is checked |
|---|---|
| [Resonance](../../../papers/signal-2026-12-25/Inside-R138/Resonance/check.py) | Exact row system, interpolation, counterexamples and sensitivity constants |
| [Spectrum](../../../papers/signal-2026-12-25/Inside-R138/Spectrum/check.py) | All positive-frequency cubic channels for the eleven input modes and Fourier projections |
| [Clock](../../../papers/signal-2026-12-25/Inside-R138/Clock/check.py) | Quadrature, moving profile, signed probe, grid refinement, energy and quartic comparison. Requires NumPy |
| [Motion](../../../papers/signal-2026-12-25/Inside-R138/Motion/check.py) | 72 by 66 integer matrix, modular elimination, rational left inverse and error bound |
| [Time](../../../papers/signal-2026-12-25/Inside-R138/Time/check.py) | Long pulse and transverse sensitivity tests at three resolutions. Requires NumPy |
| [Model](../../../papers/signal-2026-12-25/Inside-R138/Model/check.py) | Bound pair, phase, scattering, rational bounds and numerical packets |
| [Moment](../../../papers/signal-2026-12-25/Inside-R138/Moment/check.py) | Density ambiguity and resolution thresholds |
| [Evidence](../../../papers/signal-2026-12-25/Inside-R138/Evidence/check.py) | Ring lifetime, motion, ion data and alternative dispersion |
| [Middle](../../../papers/signal-2026-12-25/Inside-R138/Evidence/middle.py) | Flight-time contrast from a transcribed plot and sensitivity bounds |
| [Choice](../../../papers/signal-2026-12-25/Inside-R138/Choice/check.py) | Independent IDA exercise with artificial counts and 461 small tables |

Every script has a saved text transcript next to it. The default replay compares these exactly after line-ending normalization and outer whitespace trimming. Plot digitization in Middle has a separate optional PDF check. Consult the linked papers for original measurements. Automatic replay does not establish those experiments' premises.

The browser tests both local pages at widths 320, 390, 768 and 1200. They check motion controls, resonance alternatives, paired late differences against the numerical transcript, the independent IDA comparison including unresolved outcomes, local links, browser errors and horizontal overflow.

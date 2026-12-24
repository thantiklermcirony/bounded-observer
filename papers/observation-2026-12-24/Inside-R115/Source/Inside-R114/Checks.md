# Reproduce R114

[Paper](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean](Bridge.lean) · [Dependency report](Bridge-log.txt)

Extract the archive, enter Inside-R114 and run with assertions enabled. All eight R114 calculations use standard Python. No network connection is required once the optional tools are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser /path/to/chromium
~~~

* Portable mode verifies the file manifest, local Markdown links, mathematics delimiters, theorem list and reported dependencies.
* Default mode runs the eight scripts and compares their printed results with the stored transcripts. The reference run uses Python 3.12.
* Lean mode uses Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e with dependencies on LEAN_PATH. It treats warnings as errors.
* Browser mode also needs Playwright and a Chromium-family browser. It tests the five reading choices and the three lists of possible waves at four display widths.

| Calculation | Purpose |
|---|---|
| [Replay](Replay/check.py) · [output](Replay/results.txt) | Exact forward expansion, reconstruction and failures |
| [Moments](Moments/check.py) · [output](Moments/results.txt) | Independent series, matched spectra and moment recovery |
| [History](History/check.py) · [output](History/results.txt) | Stress bounds, phase tails, interpolation and derivative errors |
| [Finite](Finite/check.py) · [output](Finite/results.txt) | Pivot, moment reduction, interpolation and leading matrices |
| [Menu](Menu/check.py) · [output](Menu/check.txt) | Sign counts on 247 small supports and the three displayed examples |
| [Alias](Alias/check.py) · [output](Alias/results.txt) | Interval enclosure of a root, fifth gap and ladder bounds |
| [Relative](Relative/check.py) · [output](Relative/check.txt) | Charge-conserving readout using the Alias intervals |
| [Precision](Precision/check.py) · [output](Precision/results.txt) | Exact propagation of phase-estimation error through the decoder |

The 17 Lean statements cover reconstruction algebra, the nonzero pivot, spectral cancellation, a recursive Rolle argument and its two-term bound, and three identities or inequalities about charge and phase. The zero count uses explicit hypotheses on each differentiated quotient and the final term. The field reduction, analytic expansions, bounds on those functions, fixed point construction, measurement model and correspondence of code to the equations remain written or computer-assisted arguments. No claim of an end-to-end Lean verification is made.

The [R113 source](Source/Inside-R113/README.md) includes the preceding derivations and its own verification instructions. Earlier calculations are covered by the file manifest and have their own replays. The current verifier reruns only R114.

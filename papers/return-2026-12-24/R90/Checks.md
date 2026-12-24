# Reproduce R90

[Overview](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [R89 instructions](../R89/Checks.md)

Extract to a short path with long-path support. From this directory run one of the following levels of verification with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

The portable mode checks hashes, the pinned R89 tree of 1,447 files, local links, coverage of new Lean and Python files and the 17 saved reports. The default also runs eleven calculations. The Lean option compiles three new files in a temporary directory, with warnings as errors, and compares the printed axiom reports. The allowed set consists of propext, Classical.choice and Quot.sound. The display flag checks the interactive model and the browser path adds Playwright tests. Earlier results are included with their own verifiers. Their complete numerical and Lean builds are outside the current replay.

| Evidence | Checked scope |
|---|---|
| [Recovery](Recovery/Recovery.lean) · [5 reports](Recovery/Lean-log.txt) | From a normalized finite Gram representation, known energy orthogonality in the overlap formulas and return probabilities to constant Kraus products. |
| [Blind](Blind/Blind.lean) · [6 reports](Blind/Lean-log.txt) | Root product, binomial coefficient bound and Fourier-grid lower bound given the real gap expansion. |
| [Reference](Reference/Reference.lean) · [6 reports](Reference/Lean-log.txt) | Scalar acceptance bound, conditional construction algebra, dual certificate lemma, weighted projection and elementary span bound. |
| [Recovery](Recovery/results.txt) and [Blind](Blind/results.txt) | Exact cyclotomic cancellation, channel simulations, 289 matrix units and two-grid extrema. |
| [Robust](Robust/results.txt) | Rational sharpness examples and finite complex matrix examples. |
| [Reference](Reference/results.txt) and [Shared](Shared/results.txt) | Rational enclosing bounds on product and correlated references, all 16 possible nonzero integer gaps, exact edge flows. |
| [Precision](Precision/results.txt) | Moment inequalities and polynomial extrema for the 6,069-factor result, plus a bounded-span construction. |
| [Contrast](Contrast/results.txt) | Finite tangent certificates and the prospective calibrated event comparison. |
| [Interval](Interval/results.txt) · [Certificate](Interval/certificate.json) | Contraction, dual inequalities and the continuum certificate for both count-only variants. |
| [Coherent](Coherent/results.txt) and [Orbit](Orbit/results.txt) | Integer certificates for two explicit contractions, then numerical checks of energy-preserving embeddings and finite windows. |
| [Inside](Inside/results.txt) | Sector operations, copy mechanism, finite progress and repetition costs. |
| [Display](Demo/results.txt) and [browser](Demo/layout.txt) | Interactive behavior, 396 JavaScript comparisons and four screen widths. |

The proof assistant does not yet cover the full channel-to-array reduction, the decoder, the asymptotic results or the integer certificate checkers. The checks use written analytic proofs with explicit hypotheses. The numerical checks use model states. No laboratory data were acquired. The timing of additional control operations and the creation of the apparatus are outside the scope of the estimates.

Replayed with Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2, mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH, Playwright and Chromium-based Edge. Runtimes are external. The verifier compares console output as text. Differences on another numerical stack should be reviewed, including last-place rounding.

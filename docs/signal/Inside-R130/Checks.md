[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R130/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Verification and proof map

[Guide](README.md) · [Offline page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R130/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R130/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R130/SHA256SUMS.txt)

Extract a clean copy. Run one command from Inside-R130 with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable check compares file digests, local Markdown links and 69 saved theorem reports. The default adds seven standard-library Python transcript replays including the IDA audit. The third also compiles six Lean files with warnings treated as errors. The fourth adds the interactive page at four screen widths via Python Playwright and an installed Chromium-family browser. The check needs no network or earlier research folders.

The reference run uses Python 3.12.14, Lean 4.37.0-rc2 and precompiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Set LEAN_PATH to include mathlib and its compiled dependencies. Logs compare as text. Each printed result is checked for names and dependencies restricted to the standard propext, Classical.choice and Quot.sound or subsets.

| Source | Reports | Scope |
|---|---:|---|
| [Probe](../../../papers/signal-2026-12-25/Inside-R130/Probe/Turn.lean) | 9 | Flux rotation, calibration, gap signs, error cancellation, spectral folding and divided differences |
| [Count](../../../papers/signal-2026-12-25/Inside-R130/Probe/Count.lean) | 7 | Both lower counts from moment equality, polynomial rigidity and exceptional zero-node obstruction |
| [Interior](../../../papers/signal-2026-12-25/Inside-R130/Interior/Interior.lean) | 24 | Folded kernel, coefficients, weighted squares, alternating corners at fixed energies, determinant update |
| [Point](../../../papers/signal-2026-12-25/Inside-R130/Point/Point.lean) | 12 | Width, form, point-response and material inequalities |
| [Ports](../../../papers/signal-2026-12-25/Inside-R130/Ports/Ports.lean) | 10 | Residual identity, equality, conditional recovery and rival algebra |
| [Receipt](../../../papers/signal-2026-12-25/Inside-R130/Receipt/Receipt.lean) | 7 | Value of the advance forecast, the strict improvement region and the peak |

The [probe](Probe/README.md) and [error estimates](Probe/Errors.md) rely on analytic reasoning about the differential equation and spectral projections. The [sample counts](Probe/Example.md) use positive moments, infinite support and quadrature. Lean verifies the lower-bound implications from the stated moment hypotheses. It does not certify quadrature existence or an apparatus. The detailed scope of each further result appears in its own paper.

The Python programs check rational identities and bounds, the independent training table and its withheld row, constructed counterexamples and synthetic decision tables. The displayed intervals in the forward prediction use outward rounding. The IDA trial intervals use floating point. The browser displays precomputed counts and brackets and calculates the backup decision locally. There is no network request, human recording, stimulation or clinical inference. The verifier checks local files. External literature links are for review.

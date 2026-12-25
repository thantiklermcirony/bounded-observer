[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R128/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R128 · Reproducibility and limits

[Research guide](README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R128/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R128/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R128/SHA256SUMS.txt)

From a fresh extraction inside **Inside-R128**, choose one command with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The first checks digests, internal Markdown links, the theorem inventory and saved dependency reports. The second adds eight standard-library Python replays. The third adds six Lean compilations with warnings treated as errors. The fourth also tests the offline page with Python Playwright and an installed Chromium-family browser at widths 320, 390, 768 and 1200. No research data, network access or earlier editions are required. As usual use a trusted copy of the verifier and compare the archive digest separately.

Reference environment is Python 3.12.14 and Lean 4.37.0-rc2 with the project's precompiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. The stored reports contain only subsets of propext, Classical.choice and Quot.sound. Counts include reused proof steps, in particular the two Bessel steps from R127.

| Source | Theorems | What the formal work covers |
|---|---:|---|
| [Stationary](../../../papers/signal-2026-12-25/Inside-R128/Cell/Stationary.lean) | 12 | Boundary selection, echo and reversal algebra, Bessel sum, conditional averaging and probability budget |
| [Ladder](../../../papers/signal-2026-12-25/Inside-R128/Ladder/Ladder.lean) | 17 | Harmonic recurrence, necessary constraints, cancellation and error inequalities |
| [Scale](../../../papers/signal-2026-12-25/Inside-R128/Scale/Scale.lean) | 14 | Exponent monotonicity, conditional uniqueness, affine interval and triple tests |
| [Triangle](../../../papers/signal-2026-12-25/Inside-R128/Test/Triangle.lean) | 5 | Gain cancellation, logarithm, constant versus varying ratio, exact fit and counterfeit |
| [Recall](../../../papers/signal-2026-12-25/Inside-R128/Recall/Recall.lean) | 9 | Equal-error joint table, guaranteed decision value and cost criterion |
| [Choice](../../../papers/signal-2026-12-25/Inside-R128/Offer/Choice.lean) | 9 | Direction bias, binary information loss, mean and missing score identities |

The 66 reports check selected steps. Differential equations, stationary spectral analysis, full sufficiency of the cofactor test, the connection to physical power laws, unequal-cue minimax argument and statistical coverage include written proofs. Scripts check numerical statements and constructed examples. The behavioural calculators have distinct formats and are analysis tools for prespecified designs only. There are no human results in this edition.

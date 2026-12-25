[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R129/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Verification and proof map

[Guide](README.md) · [Offline page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R129/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R129/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R129/SHA256SUMS.txt)

Extract a clean copy. Run one command from Inside-R129 with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable check compares file digests, local Markdown links and 96 saved theorem reports. The default adds seven standard-library Python transcript replays including the estimator. The third also compiles seven Lean files with warnings treated as errors. The fourth adds the interactive page at four screen widths via Python Playwright and an installed Chromium-family browser. The check needs no network or earlier research folders.

The reference run uses Python 3.12.14, Lean 4.37.0-rc2 and precompiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Set LEAN_PATH to include mathlib and its compiled dependencies. Logs compare as text. Each printed result is checked for names and dependencies restricted to the standard propext, Classical.choice and Quot.sound or subsets.

| Source | Reports | Scope |
|---|---:|---|
| [Edge](../../../papers/signal-2026-12-25/Inside-R129/Edge/Edge.lean) | 21 | Positive certificates, interpolation, gain and mass uniqueness from the scalar equations against arbitrary finite rivals, change of coordinates for the interior gap |
| [Rival](../../../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean) | 21 | Spectral separation inequalities, small example, divided differences and low-order rank tests |
| [Meter](../../../papers/signal-2026-12-25/Inside-R129/Meter/Meter.lean) | 10 | Boundary selector, Bessel bound and conditional probability aggregation |
| [Readout](../../../papers/signal-2026-12-25/Inside-R129/Readout/Readout.lean) | 11 | Moment inversion, common loss, uniqueness among positive powers |
| [Clock](../../../papers/signal-2026-12-25/Inside-R129/Clock/Clock.lean) | 6 | Ratio cancellation and uncertainty inequalities |
| [Cube](../../../papers/signal-2026-12-25/Inside-R129/Cube/Cube.lean) | 18 | Exact six-reading identifiability including unequal-exponent exclusion |
| [Intent](../../../papers/signal-2026-12-25/Inside-R129/Intent/Intent.lean) | 9 | Hidden tables, tight bound and attainment, refinement and assignment algebra |

Some results are reused, including boundary and Bessel arguments and a secant inequality. Counts are checked declarations. There is no single formal proof of all papers. Spectral theory, the general measure extension, chain reconstruction and necessity of the sample counts, the partial differential and integral estimates, probability coverage and empirical interpretation include written arguments. Synthetic examples test deductions under supplied assumptions. The theorem counts do not measure physical confirmation.

The largest numerical examples in Readout use rational probabilities and rounded integer counts. They do not require simulating billions of trials. The external JSON interface is described in the [readout section](Readout/README.md). Keep error budgets for model, numerical and sampling uncertainty separate. No clinical data or equipment are involved.

[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R132/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R132

[Overview](README.md) · [Interactive lab](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R132/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R132/verify.py) · [File digests](../../../papers/signal-2026-12-25/Inside-R132/SHA256SUMS.txt)

Unzip into a clean folder and run from Inside-R132. Use Python with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
python -B verify.py --archive "path to R127/apps/ida-lab" "path to checked cache"
~~~

The portable mode checks the manifest, local Markdown links and saved dependency reports. The default adds six standard-library Python calculations and compares the output to saved transcripts. The Lean flag recompiles with warnings treated as errors. The browser check uses Python Playwright with an installed Chromium-family browser. It exercises all 32 lead selections including none, all four ranking rules and all 16 ring sites at four widths.

The last option additionally reprocesses the archived EEG recordings and compares both aggregate transcripts. It needs NumPy, the [pinned lab](https://github.com/thantiklermcirony/bounded-observer/tree/4cad3da5a9f86e8d3dda772ef48224c64de0f5b1/apps/ida-lab) and the [verified cache](Reach/README.md#reproduction). It can be combined with the Lean and browser checks. The archive contains no raw EEG. The default run reuses saved aggregate counts. The reference environment used Python 3.12.14, NumPy 2.3.5 for signal analysis, Lean 4.37.0-rc2 and compiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH.

| Component | Printed reports | Scope |
|---|---:|---|
| [Reach](../../../papers/signal-2026-12-25/Inside-R132/Reach/Reach.lean) | 9 | Scalar inequalities, integer bounds and arithmetic of the supplied groups |
| [Record](../../../papers/signal-2026-12-25/Inside-R132/Record/Record.lean) | 14 | Discrete concavity, nonnegativity, exact quadratic response and bounded case |
| [Mixture](../../../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean) | 18 | Finite witnesses, error estimates and interpolation certificates |
| [Radiation](../../../papers/signal-2026-12-25/Inside-R132/Radiation/Radiation.lean) | 12 | Clock identities, finite sums, integration and elimination steps |
| [Dispersion](../../../papers/signal-2026-12-25/Inside-R132/Dispersion/Dispersion.lean) | 17 | Algebra, scalar bounds, probability and index comparisons |
| **Total** | **70** | Report count across five files |

All reported dependencies must be subsets of propext, Classical.choice and Quot.sound. The calculated counts, the experimental interpretation, finite quantitative extension, mixed-direction and differential-operator arguments, spectral comparison and other prose proofs require separate review. A successful run does not establish the physical premises or test a mental health intervention.

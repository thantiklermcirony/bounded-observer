[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R127/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R127 verification guide

[Research overview](README.md) · [Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R127/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R127/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R127/SHA256SUMS.txt)

Unzip into a clean directory. From **Inside-R127**, with assertions enabled, choose one run.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The standard-library run checks file digests, local Markdown targets, the theorem inventory and saved reports. The default adds all six Python transcripts. The third recompiles the four Lean files with warnings treated as errors. The last also checks the offline page at widths 320, 390, 768 and 1200 with Python Playwright and an installed Chromium-family browser. No network connection or earlier research folders are needed during the replay.

Reference environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, Lean 4.37.0-rc2 and precompiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. Differences in numerical libraries or printing can affect final digits. Check any difference before accepting a replay.

## Formal checks

Each of the 88 theorem declarations has an individual dependency report. The verifier checks names, order, absence of placeholder proofs in these sources and the allowed Lean dependencies propext, Classical.choice and Quot.sound or subsets. The parts below are conditional on the inputs stated in the sources.

| File | Count | Formal scope |
|---|---:|---|
| [Tag](../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag.lean) · [log](../../../papers/records-2026-12-25/Inside-R127/Plateau/Tag-log.txt) | 16 | Selector, Bessel bound, sampling cost and composition of the residence inequalities. |
| [Mirror](../../../papers/records-2026-12-25/Inside-R127/Mirror/Mirror.lean) · [log](../../../papers/records-2026-12-25/Inside-R127/Mirror/Mirror-log.txt) | 13 | Polar identities, scalar integrals and splitting estimates. |
| [Return](../../../papers/records-2026-12-25/Inside-R127/Return/Return.lean) · [log](../../../papers/records-2026-12-25/Inside-R127/Return/Return-log.txt) | 26 | Wall extension, reversal, memory recursion and propagation bounds. |
| [Visits](../../../papers/records-2026-12-25/Inside-R127/Visits/Visits.lean) · [log](../../../papers/records-2026-12-25/Inside-R127/Visits/Visits-log.txt) | 33 | Orthogonality, storage construction and channel budget inequalities. |

The physical models, spectral and differential analysis, reduction of channels to their scalar budgets and experimental interpretations include written steps beyond Lean. Read the hypotheses in each source.

## Calculations

* [Residence bounds](../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Plateau/bounds.txt). Rational constant checks.
* [Gate action](../../../papers/records-2026-12-25/Inside-R127/Plateau/gates.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Plateau/gates.txt). Fourier matrix, memory columns and sampled high-precision phases.
* [Finite lattice](../../../papers/records-2026-12-25/Inside-R127/Bench/chain.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Bench/chain.txt). Six diagonalizations and finite averages.
* [Spectral pairing](../../../papers/records-2026-12-25/Inside-R127/Mirror/check.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Mirror/check.txt). Rational estimates and small-carrier modes.
* [Returning packet](../../../papers/records-2026-12-25/Inside-R127/Return/check.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Return/check.txt). Rational packet bounds and small-memory tests.
* [Storage limits](../../../papers/records-2026-12-25/Inside-R127/Visits/check.py) · [transcript](../../../papers/records-2026-12-25/Inside-R127/Visits/check.txt). Exact words, channel maps and a finite flag example.

All numbers concern specified mathematical models. The web page calculates the residence interval and dimension and displays selected precomputed lattice results.

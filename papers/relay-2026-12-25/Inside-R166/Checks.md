# R166 verification and scope

[Overview](README.md) · [Replay script](verify.py) · [Checksums](SHA256SUMS.txt)

All matrices and counts in the numerical runs are constructed. The predictions have not been measured on hardware. No result here certifies that the One Law holds in nature.

## What Lean checks

The six files have 46 named theorems with dependency reports. This counts supporting lemmas as well as conclusions. The checker rejects admissions, checks the name lists and accepts only the standard dependencies propext, Classical.choice and Quot.sound. The printed reports are outputs of Lean, separate from the source files.

| File | Count | What is established | Output |
| --- | ---: | --- | --- |
| [Parts](Parts.lean) | 8 | Squared trace table, paired representation, idempotent count and divisibility | [Report](Parts-log.txt) |
| [Turns](Turns.lean) | 8 | Scalar midpoint test, skew axes and the two dark-word sign implications | [Report](Turns-log.txt) |
| [Cuts](Cuts.lean) | 8 | Arbitrary unitary flip and preservation tests, commuting cuts, recursive trace halving | [Report](Cuts-log.txt) |
| [FromReturns](FromReturns.lean) | 4 | Starts from the published Law. Capacity, binary count, joint pattern and triangular dimension theorem | [Report](FromReturns-log.txt) |
| [Source](Source.lean) | 8 | Swap algebra, signed update, partial trace and two-arm return identities with denominators cleared | [Report](Source-log.txt) |
| [Orientation](Orientation.lean) | 10 | Population ordering, mixed probe, relative-sign identity and thermal arithmetic | [Report](Orientation-log.txt) |

The factor classification, finite-depth construction, Newton reconstruction, stability bounds continuous inverse results and general energy-selection theorem are written proofs. The operational meaning of each instrument is an assumption. The formal result for the triangular table cannot be applied to the shorter-access experiment by identifying their readings.

## Numerical experiments

| Study | Script | Transcript |
| --- | --- | --- |
| [Exact returns](README.md) | [turns.py](turns.py) | [Endpoint words, mixed bases and triangular splits](turns.txt) |
| [Faithful joint comparison](Bright.md) | [bright.py](bright.py) | [Failure with uniform marginals](bright.txt) |
| [Finite depth](Depth.md) | [depth.py](depth.py) | [Exact delayed failure](depth.txt) |
| [Unknown source](Source.md) | [source.py](source.py) | [Signed projections and support](source.txt) |
| [Noisy axes](Accuracy.md) | [noise.py](noise.py) | [Dilation checks and 4,001-level exception](noise.txt) |
| [Visible algebra](Visible.md) | [visible.py](visible.py) | [Minimum size and countermodels](visible.txt) |
| [Switch calibration](Calibration.md) | [calibration.py](calibration.py) | [Moments and hidden covariance](calibration.txt) |
| [Hidden interactions](Leakage.md) | [leakage.py](leakage.py) | [Curvature and echo](leakage.txt) |
| [Joint motion](Exchange.md) | [exchange.py](exchange.py) | [Exchange signs and graph enumeration](exchange.txt) |
| [Equilibrium and signs](Orientation.md) | [passive.py](passive.py) | [Gibbs predictions and a passive counterexample](passive.txt) |

## How to reproduce

Use the extracted directory with byte-preserved files and assertions enabled. Run the first command with Python alone. The second adds all ten numerical replays. The third adds the offline [interactive example](turns.html) at four screen widths using a local Chromium-family browser and the Python Playwright package.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

For actual recompilation use the [pinned One Law Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal). The upstream sources and Mathlib are external dependencies. From that project's formal directory with its dependencies available, run

```text
lake build InsideKernel.Law
lake env python -B "/absolute/path/to/Inside-R166/verify.py" --lean
```

Ensure the Lean binary on PATH and the compiled dependencies on LEAN_PATH match the pinned project. If a local build exports relative paths, resolve them against that formal directory before running the script. The verifier compiles into a temporary directory, checks output against the saved dependency reports and uses warnings as errors. The browser option can be combined with the Lean option.

The reference environment used Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The 29 Lean sources in the local InsideKernel dependency matched the pinned project as text. Matrix calculations use floating point unless the study specifies integer or rational arithmetic. Compare tolerances and transcript formatting before interpreting any discrepancy on a different system.

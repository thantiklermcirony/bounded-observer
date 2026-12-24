[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R125/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R125 verification guide

[Research overview](README.md) · [Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R125/index.html) · [Verifier](../../../papers/records-2026-12-25/Inside-R125/verify.py) · [Manifest](../../../papers/records-2026-12-25/Inside-R125/SHA256SUMS.txt)

Unzip into a clean directory. From **Inside-R125**, with assertions enabled, choose one run.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The standard-library run checks file digests, local Markdown targets, the theorem inventory and saved reports. The default adds all thirteen Python transcripts. The third recompiles the seven Lean files with warnings treated as errors. The last also checks the offline page at widths 320, 390, 768 and 1200 with Python Playwright and an installed Chromium-family browser. No network connection or earlier research folders are needed during the replay.

Reference environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0, Lean 4.37.0-rc2 and precompiled mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include mathlib and the compiled library paths of its dependencies in LEAN_PATH. Logs compare as text. Differences in numerical libraries or printing can affect final digits. Check any difference before accepting a replay.

## Formal checks

The 164 declarations below have individual dependency reports. The verifier compares names and order and accepts only the standard Lean dependencies propext, Classical.choice and Quot.sound or subsets. These are selected mathematical steps. The papers state the hypotheses that connect them to each physical model.

| Source | Theorems | Scope |
|---|---:|---|
| [Vote](../../../papers/records-2026-12-25/Inside-R125/Copies/Vote.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Copies/Vote-log.txt) | 10 | Moment inequalities, majority bounds and extremal witnesses after reduction to moments |
| [Disk](../../../papers/records-2026-12-25/Inside-R125/Copies/Disk.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Copies/Disk-log.txt) | 33 | Polynomial translation, coefficient identities, strictness and spread bound used in the large-population proof |
| [Joint](../../../papers/records-2026-12-25/Inside-R125/Copies/Joint.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Copies/Joint-log.txt) | 21 | Finite Cauchy bounds, orbit algebra and consequences for shared errors |
| [Selection](../../../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Selection/Selection-log.txt) | 19 | Geometry and inequalities for common axes |
| [Transit](../../../papers/records-2026-12-25/Inside-R125/Transit/Transit.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Transit/Transit-log.txt) | 32 | Steps for transport, error and integrated force |
| [Root](../../../papers/records-2026-12-25/Inside-R125/Root/Root.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Root/Root-log.txt) | 21 | Scalar relations and bounds in the reduced cell |
| [Echo](../../../papers/records-2026-12-25/Inside-R125/Root/Echo.lean) · [log](../../../papers/records-2026-12-25/Inside-R125/Root/Echo-log.txt) | 28 | Phase cancellation, exact Fourier orthogonality, calibrated error below 10⁻¹⁸ conditional on the remainder, separable witness bound |

## Independent calculations to replay

* [Small integer cases](../../../papers/records-2026-12-25/Inside-R125/Copies/edge.py), [cost](../../../papers/records-2026-12-25/Inside-R125/Copies/exact.py), [16 readers](../../../papers/records-2026-12-25/Inside-R125/Copies/frontier.py), [large construction](../../../papers/records-2026-12-25/Inside-R125/Copies/hidden.py), [joint measurements](../../../papers/records-2026-12-25/Inside-R125/Copies/joint.py), [matrix comparisons](../../../papers/records-2026-12-25/Inside-R125/Copies/matrix.py).
* [Axis tests](../../../papers/records-2026-12-25/Inside-R125/Selection/check.py), [transfer](../../../papers/records-2026-12-25/Inside-R125/Transit/check.py), [reduced cell](../../../papers/records-2026-12-25/Inside-R125/Root/check.py), [correlated records](../../../papers/records-2026-12-25/Inside-R125/Root/correlated.py).
* [Count meter and rational bounds](../../../papers/records-2026-12-25/Inside-R125/Root/echo.py), [symbolic response](../../../papers/records-2026-12-25/Inside-R125/Root/inverse.py), [two-level probe](../../../papers/records-2026-12-25/Inside-R125/Root/probe.py).

Each transcript has the same basename and a .txt extension. The exact counting and rational bounds, floating-point matrix tests and simulations have different evidentiary force. The whole asymptotic argument, derivation of the reduced matter model and inverse response classification include written proofs. A passing replay is evidence of reproducibility. It cannot validate the physical assumptions or establish priority.

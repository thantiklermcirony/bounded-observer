# R125 verification guide

[Research overview](README.md) · [Interactive experiment](index.html) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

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
| [Vote](Copies/Vote.lean) · [log](Copies/Vote-log.txt) | 10 | Moment inequalities, majority bounds and extremal witnesses after reduction to moments |
| [Disk](Copies/Disk.lean) · [log](Copies/Disk-log.txt) | 33 | Polynomial translation, coefficient identities, strictness and spread bound used in the large-population proof |
| [Joint](Copies/Joint.lean) · [log](Copies/Joint-log.txt) | 21 | Finite Cauchy bounds, orbit algebra and consequences for shared errors |
| [Selection](Selection/Selection.lean) · [log](Selection/Selection-log.txt) | 19 | Geometry and inequalities for common axes |
| [Transit](Transit/Transit.lean) · [log](Transit/Transit-log.txt) | 32 | Steps for transport, error and integrated force |
| [Root](Root/Root.lean) · [log](Root/Root-log.txt) | 21 | Scalar relations and bounds in the reduced cell |
| [Echo](Root/Echo.lean) · [log](Root/Echo-log.txt) | 28 | Phase cancellation, exact Fourier orthogonality, calibrated error below 10⁻¹⁸ conditional on the remainder, separable witness bound |

## Independent calculations to replay

* [Small integer cases](Copies/edge.py), [cost](Copies/exact.py), [16 readers](Copies/frontier.py), [large construction](Copies/hidden.py), [joint measurements](Copies/joint.py), [matrix comparisons](Copies/matrix.py).
* [Axis tests](Selection/check.py), [transfer](Transit/check.py), [reduced cell](Root/check.py), [correlated records](Root/correlated.py).
* [Count meter and rational bounds](Root/echo.py), [symbolic response](Root/inverse.py), [two-level probe](Root/probe.py).

Each transcript has the same basename and a .txt extension. The exact counting and rational bounds, floating-point matrix tests and simulations have different evidentiary force. The whole asymptotic argument, derivation of the reduced matter model and inverse response classification include written proofs. A passing replay is evidence of reproducibility. It cannot validate the physical assumptions or establish priority.

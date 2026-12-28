# Reproducing R358

[Guide](README.md) · [Paper](Compass.pdf) · [Source](Compass.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the full study archive. Keep the twenty-three reference directories beside Inside-R358. Use assertions. The verifier checks the manifest, archive references, local links, formal declarations, logged dependencies and selected executions. The recorded environment is Python 3.11.9 with NumPy 2.3.3 and SciPy 1.16.2. Numerical text is compared directly after stripping outer whitespace. Library differences may change last digits.

| Command from Inside-R358 unless specified | What it runs |
|---|---|
| **python -B verify.py --portable** | Five standard-library calculations. |
| **python -B verify.py** | All eleven calculation reports, including the six using NumPy. |
| **python -B verify.py --browser PATH** | Also use Playwright with a Chromium executable at PATH. BROWSER_PYTHON can point to an interpreter containing Playwright. [Viewer test](check_view.py) · [Output](view.txt) |
| **lake env python -B PATH/verify.py --lean** | From the [reference Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal), replace PATH with the absolute Inside-R358 directory. Recompile the seven study files in dependency order with warnings treated as errors. |

The reference project uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The formal reference, its dependencies, Python libraries and browser are external to the archive. For an offline replay install those first. The portable check requires only Python. It inspects saved Lean reports without recompiling them.

## What is formal

Seven modules give 47 named results including supporting lemmas. The verifier checks every logged declaration for reliance on at most propext, Classical.choice and Quot.sound. The Lean mode rebuilds each source independently.

| Source and log | Count | Scope |
|---|---:|---|
| [Loop](Loop.lean) · [Log](Loop-log.txt) | 10 | Three-axis bound, signed scalar tests, endpoint attenuation, all-links completion by a cube root and sign multiplication. |
| [Corner](Corner.lean) · [Log](Corner-log.txt) | 2 | Lean kernel reduction of the integer conditions at all 4,096 corners. |
| [Sector](Sector.lean) · [Log](Sector-log.txt) | 10 | Scalar occupancy and mixture inequalities after the channel and spectral reduction. |
| [Price](Price.lean) · [Log](Price-log.txt) | 5 | On arbitrary graphs, consistent endpoint signs are equivalent to absence of a negative closed walk. Exact two-price budget decision. |
| [Quarter](Quarter.lean) · [Log](Quarter-log.txt) | 11 | Sharp scalar bound for one-dimensional final outcomes and the noisy threshold. |
| [Reference](Reference.lean) · [Log](Reference-log.txt) | 5 | Single and paired reference inequalities and scalar cuts. |
| [After](After.lean) · [Log](After-log.txt) | 4 | Event separation after selecting a small site. |

The identification of physical instruments, matrix decompositions, singular-value and entropy arguments, statistical reasoning, finite horizon proof and autonomous clock construction include written proofs outside Lean. The automated checks do not establish that a real apparatus meets the premises. No laboratory data are used.

## Calculations

| Study | Code and replay text |
|---|---|
| Scalar limits and binomial arithmetic | [quarter.py](quarter.py) · [Output](quarter.txt) |
| Calibration and example counts | [reference.py](reference.py) · [Output](reference.txt) |
| Correlated controls | [context.py](context.py) · [Output](context.txt) |
| Vertex certificates, signed networks and trial rule | [loop.py](loop.py) · [Output](loop.txt) |
| Three cost algorithms | [prices.py](prices.py) · [Output](prices.txt) |
| Physical qubit filters and four-link fits | [filter.py](filter.py) · [Output](filter.txt) |
| Mixed orientations and entropy | [sector.py](sector.py) · [Output](sector.txt) |
| Order and real transports | [orientation.py](orientation.py) · [Output](orientation.txt) |
| Finite clock and reference cleanup | [movement.py](movement.py) · [Output](movement.txt) |
| Phase-control memory costs | [access.py](access.py) · [Output](access.txt) |
| Final sign questions | [delay.py](delay.py) · [Output](delay.txt) |

The last six use NumPy. Run the scripts in this folder, preserving the companion files. The browser check covers ten widths, all 256 sign and threshold patterns, 512 entropy comparisons, and the calibration count scorer. The example counts are synthetic.

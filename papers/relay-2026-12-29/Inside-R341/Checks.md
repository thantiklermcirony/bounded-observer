# How to check R341

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Data provenance](Sources.md)

Use a fresh extraction and leave assertions enabled. The replay never contacts a server. The studies use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 in the reference environment. Differences in linear programming libraries may change fitted axes and printed decimals. The arithmetic check on the archived axes is independent of the optimizer.

1. **python -B verify.py --portable** verifies the manifest, local links, math delimiters and recorded theorem names and axiom sets. It also runs the [full decimal interval certificate](cert.py) with just the Python standard library. Running python -B cert.py alone checks only the eight minimum-use claims, without checking the archive.
2. **python -B verify.py** adds numerical fit, matrix, inequality, speed and geometry checks. It runs ten reports with one BLAS and OpenMP thread. It requires NumPy and SciPy.
3. **python -B verify.py --browser PATH** adds both offline browser replays. PATH is a Chromium executable. Playwright for Python must be installed. The BROWSER_PYTHON environment variable can select another Python for the browser checks.
4. **python -B sources.py PATH1 PATH2** compares the extracts to the [original downloads](Sources.md), source.zip and fig1.mat respectively. This optional test is separate from the offline verifier. [Source check output](sources.txt).
5. For Lean use the [published InsideKernel project at the pinned commit](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal). Follow its build instructions or build InsideKernel.Law with Lake. The reference uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. From that built project run **lake env python -B PATH/verify.py --lean** with the absolute study path. The verifier uses warnings as errors. To run a single file directly use **lake env lean -DwarningAsError=true PATH/Reach.lean**. The upstream dependency is separate from the archive.

## Formal scope

| Source and axiom reports | Statements | What the statements check |
|---|---:|---|
| [Reach](Reach.lean) · [report](Reach-log.txt) | 14 | Includes law_path and law_forbidden using InsideKernel.Law to deduce the missing-path rule from original monoid weights. Also covers spectral blocks, scores, tail criteria and commuting transport. |
| [Watch](Watch.lean) · [report](Watch-log.txt) | 5 | Given perfect transfer, a projected component contributes the layer probability times a common phase. Orthogonal marks give the sum of squares. The binomial midpoint identity uses Vandermonde. |
| [Share](Share.lean) · [report](Share-log.txt) | 9 | Given nonnegative size counts with the stated exponential cap and sparse lower bound, proves the finite occupancy inequality. |

These are 28 declarations including lemmas. The reported dependencies are drawn from propositional extensionality, classical choice and quotient soundness. The derivation of the speed equality and layer distribution, measurement implementation, capacity interpretation, interpolation estimates, query degree rule and the geometry of the web examples are arguments on paper. The data certificates are checked by a separate arithmetic program. Lean does not certify physical assumptions or experimental conclusions.

## What to replay

| Method | Report | Scope |
|---|---|---|
| [cert.py](cert.py) | [cert.txt](cert.txt) | Directed interval arithmetic on the supplied [gates](gates.csv), [witnesses](witness.csv) and all 273 printed measurements. No floating optimizer. |
| [routes.py](routes.py) | [routes.txt](routes.txt) | Direct one-qubit replay and lower witnesses. Its export function regenerates schedules from the fitting programs in a fresh target folder. |
| [phase.py](phase.py) | [phase.txt](phase.txt) | Weighted minimax fits, periodicity control and extra uniform deviations at two and three bars. |
| [passes.py](passes.py) | [passes.txt](passes.txt) | Spectral factors, recovered gates and fitted comparisons on the original and additional angles. |
| [order.py](order.py) | [order.txt](order.txt) | Pair-order bounds and a random choice of commuting sequences. |
| [reach.py](reach.py) | [reach.txt](reach.txt) | Binary changed-set distributions, toggles, approximate capacity and a path cancellation. |
| [waits.py](waits.py) | [waits.txt](waits.txt) | Finite differentiation on controls and 240 random matrices, with errors and aliases. |
| [speed.py](speed.py) | [speed.txt](speed.txt) | Spectral equality, coherent blanks, finite writers and a reduced clock calculation. |
| [watch.py](watch.py) | [watch.txt](watch.txt) | Independent evolutions before and after recording, including degenerate labels and partial records. |
| [webs.py](webs.py) | [webs.txt](webs.txt) | Small sphere constructions, local links and selected counting inequalities. |

The [phase browser check](test_phase.py) has [112 cases](test_phase.txt), and the [transfer browser check](test_writer.py) has [336 cases](test_writer.txt). Their subject is the presentation. Only the first five numerical reports use published phase data. The other five are synthetic. None is a prospective laboratory trial.

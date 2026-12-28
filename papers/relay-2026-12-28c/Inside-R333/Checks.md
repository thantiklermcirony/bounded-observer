# Reproducing R333

[Guide](README.md) · [File hashes](SHA256SUMS.txt) · [Verifier](verify.py)

Run **python -B verify.py --portable** in this directory to check hashes, links, theorem names and saved axiom lists. Run **python -B verify.py** to recompute four model reports with the standard library. The numerical reference environment is Python 3.11.9. An output rounding difference on another platform should be examined. Use **--browser PATH_TO_CHROMIUM** with Playwright installed for a further check of the [interactive](index.html). Set BROWSER_PYTHON if Playwright lives in a second environment.

| Calculation | Report | Scope |
|---|---|---|
| [Orders](orders.py) | [Enumeration](orders.txt) | Four grid sizes, six local degrees |
| [Calibration](calibrate.py) | [Exact comparisons](calibrate.txt) | Polynomial identities through degree 42 and four-site Gram tests |
| [Inverse](inverse.py) | [Results](inverse.txt) | Algebra, reconstruction and synthetic trials |
| [Rival](overlap.py) | [Results](overlap.txt) | Loop certificate and subdivision |
| [Browser](browser.py) | [Results](browser.txt) | Five widths, both ranking laws |

## Formal scope

Use the [pinned One Law project](https://github.com/thantiklermcirony/bounded-observer/tree/dc9726d12532a99372050cae0b67f54ad4112e5e/papers/one-law-2026-12-17/formal) and Lean 4.37.0-rc2. Build **lake build InsideKernel.Law** there, then run **lake env lean -j3 -DwarningAsError=true FULL_PATH_TO_FILE** for each file. Compare standard output to its log. With dependencies already on Lean's environment paths, **python -B verify.py --lean** also compares these reports.

| Source | Statements | What is covered |
|---|---|---|
| [Kernel](Kernel.lean) | [29](Kernel-log.txt) | Founding Law, arbitrary programmed displays, recurrence obstruction |
| [Median](Median.lean) | [14](Median-log.txt) | Rank bounds and the three-site expectation |
| [Rigid](Rigid.lean) | [10](Rigid-log.txt) | Supporting algebra for reciprocal pair lengths |
| [Sharp](Sharp.lean) | [17](Sharp-log.txt) | Mode bounds under explicit hypotheses and finite sums |

The harmonic expansion, geometric and calculus arguments, applications and infinite-family counting proofs are written mathematics. The [circle family](Intersection.md) is related to [Guo on inversive distance packing](https://arxiv.org/abs/0903.1401). The [index](Orders.md) and [calibration](Calibration.md) notes link related work. No priority or experimental claim is made.

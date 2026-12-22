[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the local continuation

[First reading](../00-FIRST.md) · [Chapter](README.md) · [Verifier](../../collection/Selection-Clock/verify.py) · [Checksums](../../collection/Selection-Clock/SHA256SUMS.txt) · [Complete Lean log](../../collection/Selection-Clock/audit.txt)

Extract the entire archive, keeping sibling directories together. The interactive pages are stand-alone HTML. Open the papers in a Markdown viewer with mathematical notation. From the Selection-Clock folder use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and python-flint 0.9.0, with assertions enabled. Lean is 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH. The earlier archive parsers also use the dependencies in [their instructions](../Adaptation/Checks.md).

    python -B verify.py
    python -B verify.py --lean --previous
    python -B verify.py --audit
    python -B verify.py --delft "2015/data.zip" "2016/data.zip"

The first command checks the manifest, new guide and chapter links, saved Lean evidence, all local Lean file hashes and six chapter calculations. The second additionally recompiles Selection.lean and runs the previous chapter's default suite. The third recompiles all 96 local Lean files with four workers. The last checks the [2015 archive](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) and [2016 archive](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829) using their original ZIP files at the supplied paths. Do not unzip or repack the data files. The data are excluded. [Author credits and reuse terms](../Adaptation/Replay.md#3-provenance-and-reuse) apply. These flags can be combined. Transcript matching is strict. Optimizers, quadrature and floating arithmetic can vary across platforms.

## Scope of checking

| Source | Result |
|---|---|
| [Selection.lean](../../collection/Selection-Clock/Selection.lean) and [log](../../collection/Selection-Clock/Selection-log.txt) | 12 finite steps. Integer map and inverse, ordering exchange, relative-entropy comparison with the specified tilt, permutation invariance, reserve drift, balance, stationarity and bounds from flows. |
| [audit.py](../../collection/Selection-Clock/audit.py) and [log](../../collection/Selection-Clock/audit.txt) | 96 independently compiled local sources. The second and third numbers are theorem declaration lines and emitted axiom records. Matter.lean is supplied with 24 additional print commands in memory. Warnings are errors. The script rejects proof placeholders, checks each reported dependency list against propext, Classical.choice and Quot.sound and reports distinct printed names. This is a compilation audit. It does not merge modules or prove the correspondence between each essay and its formal fragments. |
| [packing.py](../../collection/Selection-Clock/packing.py) and [exact arithmetic](../../collection/Selection-Clock/packing.txt) | Small conditional permutations and fair inputs, paths counted by runs through 256 letters and 81,200 energy exchange states. |
| [work.py](../../collection/Selection-Clock/work.py) and [output](../../collection/Selection-Clock/work.txt) | Short enumerated bath paths, finite sampling cost and one-gap signs. Evaluated numerically. |
| [selection.py](../../collection/Selection-Clock/selection.py) and [output](../../collection/Selection-Clock/selection.txt) | Finite comparison scores, quartic integrals, stationary and transient occupations, expected exit times. Finite numerical optima here are candidates. |
| [coarse.py](../../collection/Selection-Clock/coarse.py) and [output](../../collection/Selection-Clock/coarse.txt) | Real ball enclosures for binary memory and upper bounds for three and four labels. Also finite constructions. |
| [delay.py](../../collection/Selection-Clock/delay.py) and [output](../../collection/Selection-Clock/delay.txt) | Numerical lag table and separate bounds for 2,048 ticks or the specified Poisson mean. |
| [growth.py](../../collection/Selection-Clock/growth.py) and [output](../../collection/Selection-Clock/growth.txt) | Calculated selection under multiplicative allocation and a reversal under altered payoff assumptions. |
| [delft.py](../../collection/Selection-Clock/delft.py) and [output](../../collection/Selection-Clock/delft.txt) | Hash-checked archives, exact conditional permutation counting, rounded printed results. The [analysis plan](Design.md) is local and retrospective. |

The general ergodic and thermal limits, asymptotic peak, memory and delay arguments are in the papers. Their entire proofs have not been formalized. The current checks do not rerun every historical numerical experiment and do not certify a unique physical law. The root guide and chapter checksums supplement the older chapter-specific manifests.

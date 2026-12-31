# R461 · How far can a finite observer trust repeated observations?

**Daniel John Murray · The Bounded Observer · 30 December 2026 · Local research draft**

[Plain-language guide](../Where-we-stand-R461.md) · [Ten studies](../R452-R461.md) · [Assumptions and proof](Main.md) · [Scope of formal checks](Formal.md)

![The width of a comparison and the chance of meeting an exceptional track](Chance.svg)

A finite supply can have common history. What can an observer establish without assuming independent launches? For the randomized comparison in this study, divide one by the guaranteed lower bound on the signal. **Round down for the carrier dimension bound and up for the smallest sufficient maximum width of each probe.** This is a worst-case theorem about a family of exact inequalities. A single positive swap reading does not supply that guarantee.

## Reading order

1. [The finite model](Main.md) derives a mixture of bounded matrix models for the whole supply. It permits entanglement and a shared past. [The sharp resource bound](Width.md) proves the rounding rule in both directions and bounds the weight of a sign tested with finite tolerance.
2. [The weaker signed cutoff](Rare.md) has an exact worst-case error for correlated models. [A marked population](Marked.md) attains it and defeats any universal exact dimension claim based only on that cutoff.
3. [Keep one earlier result](Past.md) for a six-bit counterexample, the exact binary criterion and a three-symbol obstruction. [A test with 300 boxes](Test.md) compares two protocols and states the calibration and sampling assumptions.
4. [Unlimited extension](Infinite.md) identifies the extra condition under which independent-copy mixtures follow. It includes a finite list of covariance checks given the ceiling and that extension.
5. [Prior results](Context.md) and [the Lean boundary](Formal.md) distinguish imported mathematics, written arguments and checked statements. The quantitative two-position independent-copy bound uses a 2026 preprint.

## Reproduce

| Input | Saved output | Purpose |
|---|---|---|
| [filter.py](filter.py) | [filter.txt](filter.txt) | Explicit compressed swap matrices and a single-use success |
| [width.py](width.py) | [width.txt](width.txt) | Sharp counterexample thresholds and permutation traces |
| [cost.py](cost.py) | [cost.txt](cost.txt) | Tableau counts and exceptional-slot bounds |
| [marked.py](marked.py) | [marked.txt](marked.txt) | Marked words and polynomial effects |
| [past.py](past.py) | [past.txt](past.txt) | Exact weights and positive moment matrices through length nine |
| [trials.py](trials.py) | [trials.txt](trials.txt) | Sampling risks and exact integer convolutions |

Keep all ten study directories and adjacent guides together. Tested with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. From this study directory use the prepared formal project described in [R452](../Draft-R452/README.md). This proof file imports only Mathlib. The verifier checks the project pin for consistency with the earlier studies.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Lean source](Shared.lean) · [Reports](Shared-log.txt)

All six calculations use synthetic systems. The operational assumptions include complex positive comparisons, commuting copies, coherent routing, classical randomization, relabelling symmetry and access to arbitrary bounded filters. The rules of motion, the geometry of physical access and the origin of those controls remain open.

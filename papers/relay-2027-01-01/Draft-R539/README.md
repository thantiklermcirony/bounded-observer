# What the reader has to carry

**Daniel John Murray · Bounded Observer R539 · Local research edition · 1 January 2027**

Can a fully specified finite source hand a record to a reader that acts on it? Can a different observer infer the reader's limits from its answers? These are separate claims. This edition ties them together in explicit models.

| Read in order | What follows | Checks |
|---|---|---|
| [1. The source and the switch](Device.md) | Two histories agree on every pair. An optimal three-record measurement can operate a switch with conditional probability 1/2 or 5/8. The finite cycle pays for readiness. | [Matrix construction](device.py) · [Receipt](device.txt) |
| [2. Which record first?](Order.md) | For the same source, the memory spectrum and the order jointly determine the achievable distinction. | [384 implementations](order.py) · [Receipt](order.txt) |
| [3. A sequential reader](Stream.md) | A charge difference has to survive every intermediate step. Sometimes a routing decision carrying no information about the answer is still valuable. | [Circuits](stream.py) · [Receipt](stream.txt) |
| [4. What the answers reveal](Rank.md) | The sharp success curve for uniform two-level arrivals can be derived from the rank of the observable table. A finite-data bound does not require an exact numerical rank. | [Path search and noisy tables](rank.py) · [Receipt](rank.txt) |
| [5. Repeating the experiment](Repeat.md) | Exact gain under conditional independence. The same individual states can give no gain or perfect information when the history changes. | [Product and correlated inputs](repeat.py) · [Receipt](repeat.txt) |
| [6. Timing history costs](Sectors.md) | Seven, nine or nineteen classical phase histories suffice and are necessary under three different kinds of access to four three-level records. | [Ensembles and witnesses](sectors.py) · [Receipt](sectors.txt) |

The first two papers concern the same three-record model. The third through fifth address a different family with complementary paths. The sixth counts histories in a restricted preparation class. Their resource counts are not interchangeable.

## What the machine proofs establish

* [Cut](Cut.lean) connects the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) to the unit coefficient bound. It also proves cancellation, a diagonal dominance test and an aggregate inequality.
* [Center](Center.lean) proves the weighted count bound and propagation from the stated incidence inequalities. The reduction from arbitrary symmetric sets and the sharp construction are paper arguments.
* [Gap](Gap.lean) verifies mode transfer, a missing-difference obstruction, equality of spent charges, orthogonality implications for readable marks, a repeated-trial inequality and algebra of the split middle level.
* [Sectors](Sectors.lean) proves four scalar implications in the lower bound for arbitrary triple access. The Gram decomposition and attainment are on paper.

The [24 targets](Questions.in) cover components of the proofs. The general physics and the full end-to-end theorems have paper derivations and computational checks. No laboratory validation, external peer review or novelty claim is implied. This research includes AI-assisted derivations, writing, code and checking.

## Replay

Use a trusted extracted copy with Python 3.11, NumPy 2.3.3 and SciPy 1.16.2. Platform differences can affect numerical transcripts.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command uses a built copy of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) with Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. It recompiles the four solutions with warnings as errors and checks the exported proofs against the [frozen questions](Questions.in). Both checks must reject changing the bound in Cut.signed from 1 to 9/10. The questions were extracted from the same sources, so agreement does not independently validate the choice of statements. Placeholder proofs are generated only for the questions and the altered control, never for the answers.

[Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Comparison driver](compare.py)

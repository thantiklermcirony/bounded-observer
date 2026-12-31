# Can readers discover the parts of a system?

**Daniel John Murray · Bounded Observer R544 · 1 January 2027 · Ongoing research**

Imagine two devices, each with 27 internal levels. In one, three operations on separate parts can all work together. In the other, only two parts work at a time. Ask the first fifteen questions in our earlier test. The two devices can give **identical complex answers to every one**. Four additional comparisons distinguish them.

This edition asks what a reader has to measure to claim that several parts coexist, keep their identities and move independently. Those are three different inferences. The strongest conclusion below relates measured errors in the preparation of records to an interval for the strength of physical interactions. No experimental measurements or independent peer review are claimed.

## The results in order

| Question | Written argument | Check |
|---|---|---|
| Can the order of six operations reveal a division into parts? | [1. The exact threshold and its assumptions](Before.md) | [227 block types](parts.py) |
| Could the parts live in different sectors? | [2. Four returns and the parity example](Threshold.md) | [Independent envelope calculation](threshold.py) |
| Can the reader start with a state they do not know? | [3. Random sequences and the uniform state](Phase.md) | [531,441 word settings](phase.py) |
| Can one identification fit imperfect readings? | [4. A preparation table with a gap](Frame.md) | [Mixed sources](frame.py) |
| Can a hidden part tie the visible ones together? | [5. One wait under a bandwidth bound](Spectator.md) | [Hidden couplings and aliases](spectator.py) |
| Are we testing motion in the very parts we found? | [6. A common identification and error bound](Join.md) | [Joint calculation](join.py) |

## Two routes through the argument

**Exact returns.** The [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) supplies finite matrices with dimension equal to the identity weight. Choose six journeys whose reversals are actual inverses. Suppose the graph of exact noncommutations consists of three disjoint edges. If the dimension is at most 27, a nonzero joint imaginary product in section 2 of [Threshold](Threshold.md) forces exactly three full three-level factors. No upper bound is needed to witness at least one such common sector with dimensions each at least three. With the stronger ideal cube-root phases on the individual edges, [Before](Before.md) gives a corrected 27-level algebra with possible residual multiplicity. Neither a choice of spatial axes nor a prior assignment of the six operations to the three internal parts is required.

The new observation is a product **before averaging**. Independence of the three algebraic factors holds within each irreducible block. Averaging separately discards which block supplied each reading. A zero product can also arise by cancellation. This is a sufficient witness and a reason to retain the joint observation. The earlier fifteen-return threshold remains valid. The indistinguishable examples fall below it.

Under the additional assumption of access to ordinary clock and shift operators on the inferred factors, the one-wait rule in [Spectator](Spectator.md) excludes coupling if no local information leaks and the total energy range times the wait is less than $\pi$ in the stated units. An independent input condition is full tracial weighting. The [random order test](Phase.md) can supply it at exact saturation in dimension 27. It also exhibits failure when the preparation knows the upcoming questions.

**Imperfect returns.** A second route starts with a proposed operation table and coherent comparisons against freshly prepared records. The reader can test it before trusting the parts it names. At a sufficiently small failure rate, with a capacity bound of 27, [Frame](Frame.md) finds one unitary identification of the whole device, bounds the errors of its six actions and controls the replacement of subsequent randomized inputs by a tracial state. [Join](Join.md) uses that same identification for the evolution and bounds the non-additive generator. A proposed table, trusted comparison control and a repeatable finite device remain inputs. When an exact common identification exists, no continuous spatial background is needed to name these matrix factors.

## What would count as an experiment?

Each row below is a different prospective decision. Counts exclude calibration and model fitting. The first four are zero-failure designs with a false positive probability below 5 percent under their indicated nulls and ideal measurement assumptions.

| Fresh trials | What would be rejected | What the comparison spends |
|---|---|---|
| 5 | No block has all three factors of size at least three | Exact cross commutation, full trace, three successive three-path measurements on the same target |
| 161 | Target dimension at most 26 | Calibrated order control on random words, independent unknown source, no label leakage |
| 598 | Interaction norm at least one fifth of the stipulated total energy diameter bound | Identified factors, full trace, frozen product fit, coherent paths and timed evolution |
| 1,290 | Dimension at most 26 in the six-action preparation test | One fixed unknown source, coherent comparisons of preparation paths, stable table |
| 8 with at least 7 positives | Same null as the five-trial design | Same structural assumptions plus a justified two-percentage-point allowance on whole-trial probabilities |

None of these tests separates the Bounded Observer programme from ordinary quantum mechanics. They distinguish implementations and identify which conclusions are licensed by the observed records within the chosen model.

## What this changes for the storage proof

The preceding storage argument in R543 assumed a division into three registers. In the exact case R544 gives ways to certify such a division, and to check independence of its evolution under further constraints. To infer common energy gaps one must still show that **those registers** meet the capacity, hiding, stable reading, local resolution and maximal storage conditions. The noisy result here stops at interaction strength. No theorem here selects a cosmic dynamics, three spatial dimensions, numerical energy gaps or maximal storage in nature.

## Verification

[Archive.lean](Archive.lean) contains 26 formal statements. The array arguments include a weighted overlap bound, rank from a supplied gap, the word dimension inequality from row budgets, the four-return identity for block variables, common-block inference, finite risk arithmetic and the combination of leakage bounds into the final interaction interval. The [axiom reports](Archive-log.txt) identify their dependencies.

The proofs connecting actual matrices to those arrays, the block decomposition, statistical assumptions, spectral and singular value arguments, measurement protocols and physical interpretation remain written mathematics. Machine checks of the stated implications do not establish these inputs. The [target list](Questions.in) was derived from the implementation. Two kernel tools compare the targets and reject a negative control raising the minimum sector size from 27 to 28. The Python calculations combine exact arithmetic, matrix examples and finite enumeration. This is AI-assisted research.

Use Python 3.11 with NumPy 2.3.3 and assertions enabled in a trusted extracted copy.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The second command also requires the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal), Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, leanexport, con-leche and con-ron. Placeholder proofs occur in isolated target export only.

[Verifier](verify.py) · [Comparison](compare.py) · [Manifest](SHA256SUMS.txt)

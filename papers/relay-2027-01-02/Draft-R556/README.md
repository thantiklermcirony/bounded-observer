# R556 · Can two neighbours measure the size of their world?

**Daniel John Murray · 1 January 2027 · Local research edition · AI-assisted**

The model starts with two neighbouring particles. They can move, and a meeting can change how many places their ring contains. The first 32 energy moments are identical for initial sizes 35 and 36. Yet the same model lets an observer distinguish those two preparations using a clock and one bit per trial. That difference between what a given record hides and what a different record reveals is the central result.

## Reading order

1. [The first difference](Horizon.md) proves the order and magnitude of the first unequal energy moment, recovers part of the interaction from exact records, and separates seeing size from causing growth.
2. [Two observation protocols](Reading.md) gives the quantitative decision rules, including calibration and timing costs. [Precision](Precision.md) derives the best bounded polynomial at the first unequal order and explains why that restriction is expensive.
3. [A moving bound pair](Bound-pair.md) gives a paper proof that at zero size price, for three specified binding interactions, a positive share can stay together while circumference grows at least linearly. [An internal mathematical check](Review.md) gives a uniform threshold and bounds the mean. [Finite evolution](Pair.md) keeps the numerical evidence separate.
4. [Contact spectra](Transfer.md) predicts how a regular part of the graph responds when one changes the relative phase of two paths. A modified tail gives a counterexample to an overly broad transfer rule.

The transport theorem uses an unbounded size coordinate, positive couplings and an isolated band. The worked readout instead uses zero potential and also works in a finite room. A finite room has recurrences. No observation in these files establishes an expanding physical universe. No external scientific review or experiment has occurred.

## Verification

[Lean source](Horizon.lean) · [13 reports](Horizon-log.txt) · [Targets](Questions.in) · [Comparator](compare.py) · [Configuration](comparator.json) · [Checksums](SHA256SUMS.txt) · [Replay](verify.py)

Only the weighted-walk identities and first difference are formalised. Proof placeholders are confined to the separate comparison targets. Both comparison tools were also challenged with the claimed first difference shifted by one unit. The toolchain is Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e, as in the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/ed516a7d74aa1bb938a6b74c397c61a6c1f41e22/papers/one-law-2026-12-17/formal). No earlier project theorem is imported in Horizon.

Run in a trusted working copy. The first command uses the Python standard library. The second checks the additional model transcripts in the reference environment. The third requires a Lean project with the indicated toolchain and Mathlib built, plus leanexport, con-leche and con-ron in its toolchain bin directory.

~~~text
python -B verify.py --numeric
python -B verify.py --models
python -B verify.py --lean PATH_TO_FORMAL --compare
~~~

Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 were used for the original run. The floating point and simulation transcripts can differ across environments. Run the individual scripts to inspect the underlying tolerances and values.

| Question | Code | Recorded result |
|---|---|---|
| Walks, inverse and boundary controls | [boundary.py](boundary.py) | [Exact](boundary.txt) |
| First bounded contrast | [precision.py](precision.py) | [Exact contrasts](precision.txt) |
| Later bounded contrast | [later.py](later.py) | [Bernstein enclosure](later.txt) |
| Direct coefficient check | [interval.py](interval.py) | [Derivative bounds](interval.txt) |
| Symmetric matrix comparison | [crosscheck.py](crosscheck.py) | [Numerical](crosscheck.txt) |
| Classification of synthetic records | [pilot.py](pilot.py) | [Seeded simulation](pilot.txt) |
| Neighbour probability | [contact.py](contact.py) | [Taylor enclosure](contact.txt) |
| Time evolution under attraction | [pair.py](pair.py) | [Numerical](pair.txt) |
| Fixed tail and rival | [witness.py](witness.py) | [Numerical](witness.txt) |

The unmarked smooth-time graph, the potential choices and the proposal to inspect dispersion come from the project's parallel study *Does pull hold it?*. All definitions needed here are reproduced in this package. The checks in this directory were generated within the same research programme.

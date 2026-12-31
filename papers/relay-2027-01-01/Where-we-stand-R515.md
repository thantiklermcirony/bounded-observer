# When are two records really the same?

**Bounded Observer R515 · 31 December 2026 · Local review edition**

[Move the two sources](R515-signs.html) · [Main argument](Draft-R515/Letters.md) · [Trial design](Draft-R515/Trial.md) · [Proof ledger](Draft-R515/Kernels.md) · [Replay](R515-replay.txt)

An outside reader asked what makes a fact shareable in the first place. Imagine two records whose labels have been rubbed off. If you cannot tell them apart now, could some future experiment tell them apart? What matters is which comparisons you have made, what survives a comparison and which experiments you can perform later.

## What we can now say

**First, a rule for sameness.** Suppose the comparator can be used again, independent preparations are stable, and the grouping and reuse checks hold exactly. If two normalized records agree against *every reachable reference* in one further comparison, replacing one with the other cannot change the probabilities in any finite continuation built from those comparisons. The argument works without assuming a finite-dimensional state space. The catch is that making a reference might itself require a long experiment. [Derivation](Draft-R515/Histories.md)

**Second, a boundary between two kinds of finite description.** A handful of numbers can describe a quantum state. That leaves open whether a machine could instead send one label from a finite list every time it returns a record. Under the further positivity and rank conditions in the paper, a comparison of four records decides the mathematical question. It must agree for every pair of preparations in both arrangements below for such a machine to exist.

| First comparisons | Final comparison | Chance of positive sign product in the ideal example |
|---|---|---:|
| A with A and B with B | Compare survivors | 75% |
| A with B twice | Compare survivors | 68.75% |

This is an ordinary quantum calculation. A two-label classical example also changes with the pairing when an earlier requirement fails. The [proposed five-label experiment](Draft-R515/Trial.md) uses a separate direct bound. Neither trial has been run on hardware.

**Third, a limit on how much agreement proves.** A single classical source, a binary answer and a reusable record can produce infinitely many independent distinctions. In the constructed example an alternative with five labels gives identical probabilities in every experiment using ten fresh source inputs or fewer. The best one-trial advantage at eleven inputs is less than one part in a quadrillion. [Exact calculation](Draft-R515/Horizon.md)

## What the reader was right to press

The programme can now define an experimentally meaningful identity for a record without first assigning it a position in space. The proof still relies on reproducible procedures, independence, a shared comparison rule and an order of reuse. None of those comes free from calling the observer bounded. Agreement can also conceal a shared calibration error. These results neither derive a physical clock nor choose the dynamics that could keep an apparatus reliable.

The highest-value follow-up is to let the observer, source and comparator share an evolving environment. Establish what kind of drift still permits a common standard and give a test for the rest. The key distinction is between a change of convention that leaves all accessible probabilities invariant and a genuine failure of prediction.

The full finite-alphabet equivalence and the optimal first distinguishing experiment are written arguments for external review. Two proof checkers accepted the 33 Lean targets for specified steps, including the unrestricted-depth path result. No claims of experimental confirmation or a completed theory of nature are made.

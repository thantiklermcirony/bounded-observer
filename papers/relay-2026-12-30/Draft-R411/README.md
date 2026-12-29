# How many travellers does the law really need?

**Daniel John Murray · R411 · 30 December 2026 · Mathematical draft for independent review**

The [original law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) asks about every number of identical travellers. Suppose the weight of staying put is a known positive integer N. The written result here reduces that requirement to **one order, ceiling(N/2) + 1**. For a count of four, three travellers suffice. Two can still miss a pair of unequal weights 1 and 3 in a single two-dimensional block. For a count of 100 the sharp answer is 51.

At that order every finite complex mixture of every allowed journey must still pass. This is a theorem about the logical strength of a premise. It gives no finite experimental certificate for an unknown world.

| Step | What to check |
|---|---|
| [Two travellers](Pair.md) | The dimension ceiling comes from reversing journeys in a finite list. No starting space of states is needed. |
| [Fourth moment and precedents](Context.md) | A second proof reduces the exchange to a scalar inequality on all mixtures, with links to established operator theory. |
| [Every fixed order](Weights.md) | Exactly which weights survive each test, using the specified starting point of each cycle. |
| [When to stop](Cutoff.md) | Sharp cutoffs, an alternative using phase returns and conditional error bounds. |
| [Code](swap.py) · [Transcript](swap.txt) | Matrix and permutation checks, through six travellers for the factorization. |
| [Lean](Pair.lean) · [Report](Pair-log.txt) | The diagonal comparison for a single monoid element follows directly from LawOfTwo. Also checked are the reversal budget from scalar hypotheses, a sign inequality and half-count arithmetic. |

The full classification, extension to complex linear combinations and sharp cutoff are written mathematics pending review. [Programme](../Where-we-stand-R411.md) · [Replay](../R411-replay.txt) · [Manifest](SHA256SUMS.txt). Run `python -B verify.py --numeric` with Python 3.11 and NumPy 2.3.3. Add `--lean PATH` for the prepared One Law formal directory.

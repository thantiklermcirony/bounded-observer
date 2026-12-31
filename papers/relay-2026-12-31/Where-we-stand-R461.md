# The number of levels and the cost of knowing it

**Daniel John Murray · Bounded Observer · R461 · 30 December 2026 · Research draft**

[Review guide](Draft-R461/README.md) · [Previous result](Where-we-stand-R460.md) · [Ten studies](R452-R461.md)

Imagine a box of objects prepared yesterday. Nobody today knows how they were made. Taking a second object from the box might bring a second copy of the same thing, its partner, or the only object in the whole box carrying a different record. Calling each draw a fresh start could change the physics inferred from it.

R460 asked what an observer could reconstruct with an unlimited supply of independent copies. **R461 removes both promises for the dimension argument.** The observer may take two equally sized groups and run the same procedure on both, making separate random choices. The observer then compares one output of each group by exchanging them. The rule involves the lowest signal across all successful procedures, including rare ones.

![Two thresholds in a finite experiment](Draft-R461/Chance.svg)

**A concrete result.** Suppose every allowed comparison returns an average signal of at least a quarter. Two groups of four suffice to establish a description with at most four levels per carrier in each component. If the guarantee falls to 0.249, four levels still suffice, but now the comparisons must include two groups of five. There is a specific example that fools every smaller comparison. [Read the proof and counterexample](Draft-R461/Width.md).

**Why earlier records matter.** A second box contains six bits. Every ordinary pair comparison passes the proposed floor. Keep the first bit and repeat the comparison only when that bit was one. Now the model predicts a match rate of 48.125 percent where any mixture of independent identical preparations requires at least 50 percent. The discrepancy is mathematical. [The six-bit example](Draft-R461/Past.md) and [a more economical count test](Draft-R461/Test.md) are ready to check. No experimental result is being reported.

**What remains.** The level count limits the size of a matrix model inside each component. It does not count the information needed to specify which component is present. It does not pick the law of motion. A central question for the programme is whether an observer subject to that same motion can actually implement the comparisons. The [account of prior results](Draft-R461/Context.md) gives the established mathematics behind the argument. [Twenty-six selected Lean statements](Draft-R461/Formal.md) check parts of the reasoning. The full theorems still need independent review.

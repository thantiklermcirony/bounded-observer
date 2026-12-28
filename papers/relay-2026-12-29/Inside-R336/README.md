# What a network reveals about itself

**Daniel John Murray · Bounded Observer · R336 · Local research draft · 28 December 2026**

[Programme overview](Overview.md) · [Interactive demonstration](index.html) · [Reproduce the results](Checks.md)

Imagine living on a network of instruments with no map of their positions. You can send a pulse across one link and look for interference when two paths meet. What could you learn about a wave that travels farther than any one observer can see?

In the model studied here, enough to decide whether arbitrarily slow oscillations exist, recover the frequency pattern up to its origin, and, in the gapless case, compare the speeds of two wave families. There is a price. The network is a triangular surface with two periodic directions. We supply its connectivity, an exact cancellation rule, a common clock and a specific form of reversible motion. Reading the answer requires gathering records across the network.

## Read in this order

1. **[What one step fixes](Bands.md).** Compare the two strengths on each link. Multiply the resulting amplitude ratios around two independent loops. If either product differs from one, there is a gap in the periodic spectrum. If both equal one, there is a common zero at a phase fixed by loop measurements. An exact example brackets a positive gap between 1/7 and 1/6 in generator units.
2. **[What comes back](Return.md).** At the calibrated zero, the pulse data give three lengths per triangle. Add the triangle areas and the result is a speed ratio. The proof uses the topology and an established embedding theorem. Thirty-three designed examples give agreement with independently evaluated wave slopes to relative error below one part per million. Equal speeds require a further condition.
3. **[The clock](Walk.md) and [integer example](Finite.md).** Four 18-term coherent averages on a nine-vertex example give an interval from 0.407250020139 to 0.408780908923 in 136 walk steps per longest branch. The answer is $1/\sqrt6$. The estimate needs the correct stationary ranks. A hidden phase can defeat that premise.
4. **[When every triangle agrees](Records.md).** A shared list of scores can copy every individual face distribution in [these examples](Gaussian.md). Measure the simultaneous imbalance around a vertex instead. A sharp bound separates the mechanisms. With a shared direction specified, [count the unavoidable disagreements](Seam.md) or [move the cuts yourself](index.html).

## What this changes for the larger project

We can now ask one model to account for a set of comparisons and a wave measurement together. Several assumptions have become testable. The most consequential open question is what physical process selects the cancellation, the loop products and a common speed, while also supporting a clock and a memory inside the same world.

The package contains written proofs, simulations and [50 supporting Lean statements](Checks.md). It gives no physical confirmation of the model. The [public edition through R333](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc) is the baseline.

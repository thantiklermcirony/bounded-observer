# The missing reference can be inside the test

**Daniel John Murray · Bounded Observer · R546 · 1 January 2027 · Local review edition**

[The main theorem](Draft-R546/Relative.md) · [Lean source](Draft-R546/Archive.lean) · [Proof and calculation checks](R546-replay.txt) · [Reproduce](Draft-R546/README.md)

Imagine two instruments whose scales can slide together. They tell you a difference, but you have no fixed zero. How could differences ever give everything you get from an absolute test?

For one arbitrary table they cannot. But in the Bounded Observer exchange law the tables for different numbers of travellers have to fit together. We can attach an extra path, or two idle travellers who either swap places or stay put. Now each original journey can be compared with a copy of itself carrying the other marker. The paired coefficients cancel. The combined return is the original quantity times the marker's contrast. If even one such marker has positive contrast, it restores every unrestricted positivity test. If all these markers are silent, the rules leave only two trivial assignments.

**What changed.** We can pose the founding positivity rule entirely in terms of relative comparisons. The same finite matrix representation follows. The crucial assumption that relative comparisons always give a nonnegative return still has to be defended physically. So do the complex phases and the way independent loops are put together.

## Fifteen passes and one failure

A natural shortcut would be to check every difference separately. It fails even if we test every pair at every order.

Take the simplest possible world of journeys. There is only the identity path. Give each closed loop weight 3/2. At any order the return between two arrangements is (3/2) raised to the number of cycles of their relative permutation. A diagonal entry is largest because it has the most cycles. Consequently every individual pair with coefficients +1 and −1 gives a nonnegative return.

With three travellers there are six possible arrangements and fifteen distinct pairs. The weakest of the fifteen scores **+9/4**. Now take the three even permutations with coefficient +1 and the three odd ones with coefficient −1 in **one joint test**. The coefficients still sum to zero. For every row the relative permutations have one identity, three swaps and two three-cycles. The answer is

$$
 6\left[(3/2)^3 - 3(3/2)^2 + 2(3/2)\right] = -9/4 .
$$

This violates the relative law. All the pairwise checks missed it. The sign sum is an application of the original exchange calculation. It illustrates why testing one pair at a time would change the theorem.

[How to sample the joint test two entries at a time](R546-readout.md) · [Exact calculation](R546-six.py) · [Results](R546-six.txt)

## Two connections to actual observation

[Preserve the three readings](Draft-R546/Checkpoint.md). In a model of two possible operation orders, three earlier failure probabilities of 30%, 0% and 0% force the later probability to be 30%. Keep only their average of 10% and the range expands to 0% through 67.6%. Those are exact model bounds.

[Check whether the accounts can coexist](Draft-R546/Glue.md). Two observers can agree throughout a long calibration record. Yet the extra data each acquired separately can be impossible for any single device to reproduce. The paper gives a quantitative tolerance for that conflict.

The theorem, counterexample and two applications address different assumptions. They show what a shared record must preserve in specified models. No physical experiment or independent review has established that these assumptions govern the universe.

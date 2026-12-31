# The clock that can keep going but can still run out of room

**Daniel John Murray · Bounded Observer · R488 · 31 December 2026 · Ongoing research**

[Try adding one pair](Draft-R488/Ladder.html) · [Proof](Draft-R488/Main.md) · [Test with finite precision](Draft-R488/Errors.md) · [Reproduce the study](Draft-R488/README.md)

Imagine an energy ladder with three levels. Put a device on its middle level. One incoming signal sends it up or down. The signal's partner brings it home. The two routes can acquire different phases before they meet. Their difference becomes an answer carried by the pair. Now send another pair. The same ladder works again.

What changes if the first partner has yet to return when the next signal arrives? Both signals can push the device in the same direction. **The number of unfinished comparisons can cost more than the number of completed ones.**

| Pairs sharing a single wait | Smallest ladder in the construction | Chance of at least one loss if one more pair shares a zero wait |
|---:|---:|---:|
| 1 | 3 levels | 75% for the example |
| 2 | 5 levels | 43.75% |
| 3 | 7 levels | 23.4375% |
| 4 | 9 levels | 12.109375% |

From two pairs upward, the numbers in the last column are compulsory for a device of the smallest possible dimension that passes the specified exact checks. A larger device can give a different result. The [proof of the first overload](Draft-R488/Capacity.md) also shows why rare failures get harder to find on larger ladders.

## What we had to change

[R487](Where-we-stand-R487.md) assumed that every hidden level was equally populated. Under the additional energy conservation rule, the ideal time reading was impossible. Here we allow a prepared starting state. A single known energy level suffices, even though the register has no initial energy uncertainty. The visits build a relationship between different ways of sharing the same total energy.

For identical energy-conserving visits, trusted singlets, fixed carriers and a hidden register advancing during the wait, three short probabilities plus a zero-wait check at each supported width force the results of every later whole-tick test at those widths. The ideal inputs are 0%, about 14.64% and 50% at zero, one and two ticks. The test also fixes the answer to a question that single readings left open. At two ticks two pairs must disagree half the time. A competing rotating device gives zero disagreement. [How to distinguish the examples](Draft-R488/Rivals.md)

## Who runs the experiment?

[One fixed Hamiltonian](Draft-R488/Inside.md) can implement a version of the comparison from an ordinary pair of energy labels, an internal offset and a blank display. It prepares the singlet and restores its working parts when it writes an answer. The record can later be undone by the same dynamics. The offset encodes the delay. The design still needs an initial state, a chosen interaction and access to the display.

A reader restricted to that display cannot distinguish its two labels while commuting exactly with the full generator. This is the next boundary to test. Can a second physical observer access the record through an allowed interaction without inheriting a prearranged copy of the result?

These are deductions and simulations in specified quantum models. The experiments have yet to be run on physical devices. [Lean scope](Draft-R488/Kernels.md) · [All 37 studies](R452-R488.md)

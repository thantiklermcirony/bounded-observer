# Can three readings constrain the motion nobody saw?

**Daniel John Murray · The Bounded Observer · R329 · 28 December 2026 · Ongoing research**

[Interactive comparison](index.html) · [Proposed 450-trial test](Witness.md) · [Proof and replay guide](Checks.md) · [Inventory](SHA256SUMS.txt)

A light reads **off, off, on**. Two possible clocks agree at every whole tick, including on everything an instrument could do at tick boundaries. Look halfway from the first off to the second. One light is on with probability **1/9**. The other is on with **certainty**. Both are finite quantum models.

What can an observer learn about the hidden motion before choosing a clock model? A constraint on the physical resources can turn the three readings into a narrow prediction. The reasoning can also run backwards. With access to a calibrated half tick, the readings can rule out too little energy spread.

## What each premise buys

| Known in addition to the certain word 001 | Probability of on at half a tick |
|---|---:|
| Least possible energy variance | Exactly 1/9 |
| Occupied energy width at most 1.34π radians per tick | 0.109441 to 0.112455 |
| Occupied width at most 1.5π | 0.073223 to 0.146447 |
| Occupied width at most 2π | 0 to 1/3 |
| Return to the starting subspace at tick 3 and width strictly below 2π | Exactly 1/9 |

Endpoints are rounded. These are separate cases. The width intervals are sharp over the allowed devices. Neither a return nor a minimum spread is assumed in the three middle rows. At width 1.34π the **next whole reading** must be off with probability at least about 89.57%. No fractional clock is required to ask that particular question.

1. [Exact energy theorem](Spectral.md). Why a finite word can force a full clock on the space the launch reaches if the variance is minimal. Includes the price of an internal change on return and prior literature.
2. [Two motions, one sampled operation](Weights.md). Fourier interpolation and a phase change that no whole tick can reveal. [Lean](Weights.lean).
3. [Return and bandwidth](Band.md). Why the strict width limit suffices, where equality breaks it and what a small population outside the band costs.
4. [Sharp prediction without return](Width.md). Bounds for the next letter of a general word and both attainable endpoints for the three-letter halfway test.
5. [Finite precision](Stability.md). Energy spread, reading errors and arbitrarily high frequencies. [Special three-position estimate](Half.md) and [supporting algebra in Lean](Stable.lean).
6. [Test in the other direction](Witness.md). Use 450 independent preparations with a separately calibrated half delay to test a low-spread model. Includes timing uncertainty and a separate 3,100-trial design that permits missed letters. The earlier large design is retained for comparison.

## What changes for the programme

R322 showed why knowing the whole tick can leave continuous motion undetermined. R328 counted how much internal space a displayed history needs. Here that history limits the energy spectrum and predicts some unread times. This joins records to dynamics within a specified class of systems. It supplies a way to challenge a proposed low-energy explanation, including when no energy measurement is available.

The physical assumptions are consequential. The launch must be repeatable, the generator fixed, the readout unchanged and the trusted delays available. The one law alone has yet to explain which generator, preparation and timing reference occur in nature. Forty-seven Lean statements verify selected Fourier and scalar steps. The analytic estimates and experimental designs have written arguments and numerical or rational checks. All displayed data are calculated. No experiment on a real clock is reported.

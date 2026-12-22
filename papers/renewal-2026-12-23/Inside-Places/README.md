# One history, many laboratories

**Daniel John Murray · Bounded Observer · 23 December 2026 · R34 · Working paper**

[21-page paper](Inside-places.pdf) · [Try the model](index.html) · [Blinded trial](Trial.md) · [Proof and calculation guide](Checks.md) · [Public baseline](https://thantiklermcirony.github.io/bounded-observer/records.html)

## Can a clock tell you where it lives?

The previous paper, *Can a shared record define time?*, started with two laboratories. Here we take away their labels. We know the parts of an apparatus and how its shared quantum state changes. Can we tell which parts are on the same side?

Draw a line between any two sites whose joint state changes while each laboratory's entire local state stays fixed. Every line must cross the boundary. If the lines connect the apparatus, following them determines the division up to swapping the two names. Pages 3 and 11 explain the two-snapshot and full-history tests. Pages 13–14 ask how two calibrated controls could first identify the individual sites.

**The same history can also hide different physics.** In the six-site example on page 10, every single-site and every two-site reading stays fixed. Six different unordered divisions give exactly the same full history. In one account three sites interact together. In another one of those sites is isolated. A pulse in two different orders can expose the difference.

## The cost of asking a better question

In the main example each bit is copied onto a pair of sites. Exactly one member of each pair receives a pulse. The clock normally sees two equal copies. Its complete history gives no clue which member received the pulse. Feed the device an input where copies can disagree and it can reveal every choice.

For n pairs the number of oriented choices is M = 2ⁿ. The ratio of even to odd equilibrium probabilities sets a log rate a. In the specific opposite-bias comparison on page 5, the sharp R22 sampling bound B gives a = artanh B. This same rate determines how long a device with the promised action must run. The shortest unrestricted pulse budget for perfect identification is arccos(1/√M) / a.

**Make the observer protect its input.** Require every call to pass a projection onto the original pure record with probability at least 1 − η. With two pairs at four-to-one parity odds, the time costs are as follows.

| Minimum input fidelity | Least time, as an infimum | Private workspace |
|---|---:|---|
| 0% | 1.51079 | One call suffices without extra memory |
| 75% | 4.73983 | At least three states, four suffice |
| 90% | 11.23196 | Exactly four states |
| 100% | Impossible | No amount suffices |

The sharper result on pages 16–20 bounds how much time the input must spend outside configurations the clock visits. The proof gives matching ideal strategies, a finite schedule approaching the time infimum and a memory lower bound. The time is in dimensionless pulse units. Preparation, control, communication and reset time are excluded. On graphs with only pair interactions, page 9 gives separate bounds within a factor of two.

## What would decide it?

A different device can produce identical passive histories while ignoring the hidden label on every input. The [four-qubit trial](Trial.md) includes that control. The proposed active experiment distinguishes those devices. A natural system would have to justify the extension independently of those measurements.

The [verification guide](Checks.md) separates 52 compiled statements from the written arguments and six numerical replays. All results are conditional on finite quantum mechanics, the chosen reference and specified access to controls. These calculations make no claim of a measured physical effect, a derivation of one universal dynamics, or a complete theory of nature.

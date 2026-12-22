# What three waits can tell an observer

**Daniel John Murray · Bounded Observer · 23 December 2026 · R24 · Working paper**

[13-page paper](Three-waits.pdf) · [Interactive comparisons](index.html) · [Proof guide](Checks.md) · [Calculations](results.txt) · [Combined Lean statement](OneContact.lean)

## What has changed

The [R20 model](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Delay/Room.md) starts by choosing partners uniformly and removing phase information. [R21](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Phase/README.md) shows why a coherent interaction alone can fail. [R22](https://github.com/thantiklermcirony/bounded-observer/blob/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Absorption/README.md) builds an apparatus that supplies those operations.

This study goes backwards. Leave the interaction unknown, including which sites can meet. Ask which readings force the earlier count law. We obtain an **if and only if** for one uninterrupted contact, assuming finite quantum mechanics, at most two visible sites per interaction term, an independent maximally mixed hidden system and the preparations and timers on page 2. No Euclidean geometry or uniform graph is assumed.

## Three comparisons

1. **Does a reference keep its average surprise?** With distinct positive preparation probabilities, a single-site score detects conservation of their additive logarithms. For the smallest number of labels that allows a population change, three, those probabilities have to be in geometric progression.
2. **Does every count change share a frequency?** Use three rates of an independent exponential timer. The sum of two measured autocorrelation losses has a nonnegative residual. Zero selects a common visible frequency. A fourth-moment argument then rules out jumps past the neighbouring count at any delay. Only the first two count moments are measured in that test.
3. **Does the answer depend on which pair was prepared?** Test a labelled 0 and 2 among otherwise middle sites. Use two phase settings as well as the separate placements. Their upward scores recover a matrix of interaction strengths and interference. Equal positive scores give the uniform count law. Unequal scores bound the number of active directions and the size of the hidden system under the first two conditions.

Three waiting rates are used across many preparations. The exact claim requires exact expectations. Full reconstruction at n sites uses the square of n(n−1) settings for the third comparison. Page 12 shows what randomized repeat comparisons measure. An approximate zero in the timing test alone cannot certify the whole theorem.

## The boundary we can prove

* **One average can hide a different law.** Four sites can show the same mean at every delay. At the peak, two distinct randomly drawn sites are both in the middle with probability 1/6 in one apparatus and 1/2 in the other.
* **Even every count can hide a motion.** Two three-level sites and a hidden bit admit a continuous family with exactly the same count operators at every time. This fixes every projective count history. At the peak, one labelled transition can have any probability between 0 and 1/2. A single type of extra observation after a random wait identifies the magnitude of the hidden rate in this family.
* **A measurement in between need not erase a memory.** Start at 02 and run two peak contacts with a count measurement between them. The final chance of 11 is 0 with the same hidden label and 1/4 with a fresh label. The [two boundary controls](boundaries.txt) also show why a sharp initial count matters.
* **A physical test is possible.** Page 11 gives a two-timer forecast and a trial rule against a stationary record that can be read without disturbance. The comparison does not distinguish the framework from quantum mechanics. No hardware run, preregistration or independent review is claimed.

## What remains

The exact result concerns probabilities from sharp initial counts and totals. It does not guarantee that a hidden memory is independent on the next step, or that available clocks and coherent operations arise spontaneously. In particular the finite step only connects to the long-time prediction after specifying how the memory is renewed. The next question is whether the same observers can implement the timing and phase tests with the resources whose presence they infer.

A common microscopic law governing matter, spacetime and the measuring apparatus remains open. This result identifies a specific ambiguity any proposed law must resolve.

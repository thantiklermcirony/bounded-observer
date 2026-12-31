# The answer can survive where the signs look unchanged

**Daniel John Murray · The Bounded Observer · R475 · Local research draft · 31 December 2026**

[Try the comparison](Draft-R475/Compare.html) · [Read the paper](Draft-R475/Main.md) · [Reproduce the calculations](Draft-R475/README.md) · [Full sequence](R452-R475.md)

In [the last experiment](Where-we-stand-R474.md) a passing wave flipped five signs and left a readable answer. Bringing it back over the same signs undid the marks. That raised a practical question. Could anything remember the answer after the return?

**Yes, in the same model.** Prepare two neighbouring cells together so they can hold a relative phase. Launch a wave towards the pair, a sign we want to identify and a short mirror. Let exactly the same rule run without steering it. After the wave returns, the original sign and the mirror can look unchanged while the two neighbours together carry the answer.

## Give two readers the same question

The source began positive or negative with equal chances. Neither reader may look at the source or the travelling wave. Each gets a snapshot during the same 257-tick window on a ring of 2,597 sites.

| What a reader can do | Chance of guessing correctly |
|---|---:|
| Read every remaining sign in the original sign basis | At most 50.000341% |
| Make any measurement on all remaining stationary cells with either member of the pair missing | At most 50.000341% |
| Check the exchange symmetry of just the two neighbours | Above 99.8394% |

The first two readers have access to almost the entire apparatus. The third needs just two cells and the right comparison. This is a concrete example of why an observer's available operations matter as much as the number of things they can see.

## What is being compared?

Imagine each neighbour gives a random answer. With the right aligned measurement, the two answers tend to agree for one source and disagree for the other. Each is nearly useless alone. Comparing them gives away the sign. The [interactive example](Draft-R475/Compare.html) lets you switch the source and remove the coherence that makes this possible. It labels the ideal illustration separately from the finite calculations.

A direct test of whether the pair changes sign under exchange can work without a shared choice of orientation. The initial entangled pair, the mirror, the pulse and the ability to perform that test are supplied. The result does not require entanglement to be the only possible way to store a relation.

## What else changed?

- **Repeated reads.** Under [ideal projective measurements](Draft-R475/Finite.md), even reading at every one of the 257 ticks gives a chance above 99.8% of getting them all right for either input. That is one record read repeatedly.
- **A single detector.** A different packet and mirror can write an answer to [one cell](Draft-R475/Root.md) with a calibrated phase comparison.
- **Two separate answers.** In a [more restricted scattering model](Draft-R475/Order.md) the ability to leave two independently readable answers has a sharp upper bound. Enlarging a detector can bring it closer to perfect accuracy.

The new work has 28 selected Lean statements and five calculation logs. The full physical interpretation and analytical arguments remain written proofs. All observations here come from a specified model. How an apparatus can prepare its own initial state, implement the comparison internally and preserve the answer through later disturbances remains open.

# Which laws can be learned from inside?

**Daniel John Murray · The Bounded Observer · R323 and R324 · Working studies for review · 28 December 2026**

[Try the switch](Inside-the-switch-R323.html) · [Two unknowns](Inside-R323/Two.md) · [One Law connection](Inside-R324/Law.md) · [Independent tests](Inside-R324/Clock.md)

Suppose your entire life is spent inside a room. You measure what moves, build a clock, keep a record and reconstruct a law that explains every reading. In another room somebody else does exactly the same thing. How much could the two of you learn by putting a door between the rooms?

In the simplest model here, you can learn something by watching the door itself.

## 1. The switch leaves evidence

[Two models](Inside-R323/Simple.md) differ in what happens between clock ticks. At the original settings their isolated operations agree at every whole tick. If the setting can change while the clock runs, the final position of the switch reveals part of the missing history.

In the [interactive experiment](Inside-the-switch-R323.html), start at the default setting. Press **Freeze**. Choosing between two equally likely models is a coin toss. Press **Flip in A**. With the first model the switch changes position with certainty. With the second it changes about 1.92% of the time. Guessing A when the switch changed and B otherwise succeeds about **99.04%** of the time. Both experiments use the same clock. The difference is the coupling to the device.

A [second device](Inside-R323/Meter.md) returns the switch and the particle to their starting states, leaving an exact answer in a three-level memory. An ordinary position reading misses the information in its phases. A further physical process is needed to copy that answer elsewhere. A [separate engineered detector](Inside-R323/Record.md) keeps either answer readable for 99 ticks and returns to blank at tick 100. The reset removes the answer from inside that device.

## 2. Go beyond choosing A or B

In [the reconstruction theorem](Inside-R323/Two.md), neither room comes with a known law. The switch couples corresponding states in a specified way. Its total energy is conserved. Each time an experiment ends, the parts of the energy account constrain each other. We prepare the same side many times and observe both sides and one switch measurement. We never have to prepare the other side.

Experiments of just two lengths, one tick and two ticks, suffice to reconstruct both finite energy matrices up to a common origin and the choice of unit, for almost every tick length if they share no nontrivial invariant sector. The rank of a matrix made from the observations tells us whether the linear equations have a unique answer. The readings need precision. For short ticks halving the duration can cut the weakest information in these equations by a factor of about 16.

**Reconstruction can fail even when identification is easy.** In all seven versions of the second model we tried, the switch that was very useful for deciding A versus B gave extremely poorly conditioned equations for inferring two general laws. A stronger switch at the bare orbital resonance improved the reconstruction in all seven. That choice used prior design knowledge.

## 3. Can the answer be trusted tomorrow?

A [delayed rival](Inside-R323/Future.md) passes every visible test available in two ticks and fails on tick three. Its secret is a three-state counter. The larger the hidden memory allowed, the longer such perfect agreement can last.

Under stronger conditions we also know exactly when the past is enough. If a device has a fixed reversible quantum update, a common independent initial memory and at most D hidden dimensions, exact agreement with a visible unitary on every input at each of the first D ticks makes the agreement permanent. A hidden counter of dimension D can still wait until tick D to disagree. This is a statement about a bounded model. Learning an upper bound on what is hidden remains a separate scientific problem.

## 4. What does the original law actually force?

The same question appears in the geometry branch. Is there exactly one way for a given flux to cross a boundary, or can several states look identical from this side?

The [new Lean file](Inside-R324/Cut.lean) imports the original One Law. It proves that a doubled return weight satisfies that law. It also proves that the only nonzero weight admitting arbitrarily fine equal factors that all obey that same law on the same full room is one. Giving such a weight a lawful multiplicative inverse is sufficient as well. Reversing a physical trip alone establishes neither assumption.

An independent route uses [two different bends](Inside-R324/Factor.md). If a single independent extra state explains the correction at both bends through the same coefficient, its probabilities must all be equal. Its effective count is then a whole number. If the original probabilities themselves can shift, two readings can instead imitate 1.6478 labels. A third reading distinguishes the constructed example.

The [cross-check](Inside-R324/Clock.md) uses three geometries with equal volume and the same topology. The count inferred at the boundary predicts a relative energy change only if the same factor enters the physical transfer between geometries. An independent energy term can pass all three geometry comparisons while failing the boundary prediction.

## 5. What remains to close

The records of a physical observer, the space of possible records, and the energy of carrying them need a common physical origin. The mathematics now supplies explicit ways in which they can agree or come apart. The next decisive test is to derive which operations can be implemented by a bounded observer using the same microscopic dynamics, with the clock, energy source, copy and reset included. A weight used at a boundary must be justified by those operations or identified as an independent input.

These are finite mathematical results and proposed tests. They do not establish a unique law of nature, a physical value for gravity or an explanation of subjective experience.

## Check this edition

* [R323 calculations and formal checks](Inside-R323/Checks.md) and [R324 calculations and formal checks](Inside-R324/Checks.md).
* [Additional rank audit](Audit-sampling-R323.py) · [Output](Audit-sampling-R323.txt). Run **python -B Audit-sampling-R323.py** with NumPy at the root of the extracted package.
* [Browser test](Check-switch-R323.py) · [Output](Check-switch-R323.txt). With NumPy, Playwright and Chromium available, run **python -B Check-switch-R323.py PATH_TO_CHROMIUM**. The program compares the page with direct Hamiltonian evolution at 16,016 settings for each of four screen widths.

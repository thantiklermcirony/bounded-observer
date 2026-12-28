# One answer or a record you can keep using?

**Daniel John Murray · The Bounded Observer · R313 · 28 December 2026 · Working study for review**

[One sample](Coin.md) · [Approximation](Approx.md) · [Repeated use](Repeat.md) · [Changing the precision](Scale.md) · [Reproduce the results](Checks.md)

A reader is handed a record of a small region. Later, someone supplies a neighbouring region and asks which clock should set the combined reading. The rule gives each clock a weight. With probability equal to its share of the total weight, a clock is chosen. Repeating this procedure on fresh records would reproduce the weighted average.

**How much must the first region send to the reader?** It depends on whether the reader needs one sample, an exact value or a record that remains useful after every answer. The same clock rule and visible averages lead to very different costs.

## The sharpest comparison

Two cells have lengths $1-x$ and $1+x$ with $0\le x\le1/4$. Both clocks read one. The visible averages never change. The assigned weight per cell is the mean of the inverse cubes of the lengths. A future neighbour supplies a positive weight of its own and a clock reading of two. The reader must choose the neighbour with probability equal to its share of the combined weight.

Give the reader an absolute probability error budget of **one part in ten million**, uniformly over the possible inputs and the later questions. No information from the block can reach the reader except the original message. Independent local randomness is allowed.

| What the original message must support | Minimum classical labels | Minimum complex quantum dimension |
| --- | ---: | ---: |
| One binary sample at a later chosen setting | Between 5 and 13 | **3** |
| Arbitrarily many samples, accurate after every previous sequence | **456,833** | **456,833** |

[Derivation and certificate](Scale.md) · [Tests of the explicit matrices](scale.txt)

The larger number is the dimension required of the original message, equivalent to 19 bits in a fixed binary register. It counts what must survive about the original input. A reader could use unlimited independent scratch space. A single answer is still one bit. The tolerance specifies the probability of that bit, not how well one trial can estimate it.

As the permitted error decreases, the best single-sample classical alphabet grows in proportion to the number of requested digits, and the best quantum dimension grows like the square root of that number, up to constant factors. For indefinite conditional reuse, both dimensions grow in proportion to the reciprocal error. The latter result has an exact formula.

## Nine preparations that can be checked individually

Use sixteen cells with zero through eight balanced pairs of short and long cells. This gives nine possible weights, all in the interval of the two-cell experiment. Here are four independent questions about this finite case.

| Requirement | Result and scope |
| --- | --- |
| [Give the exact numerical reading](Coin.md) | Nine distinguishable states are necessary and sufficient. |
| [Give one binary sample with exactly the right probability](Coin.md) | Nine classical labels or a three-level quantum state. This remains true per sender if both blocks are independently encoded and one joint measurement is allowed. |
| [Use just a qubit or four classical labels](Approx.md) | For a single message with an arbitrary later known query, the two have the same optimal worst-case probability error, about $3.31677\times10^{-7}$. Five inputs and four questions certify the numerical lower bound. |
| [Keep answering from one copy](Repeat.md) | A promise covering 272 exact conditional calls at either of two specified settings already forces nine levels. This is a sufficient horizon. Its proof involves events rarer than $10^{-330}$. A separate test uses ordinary counts and many more calls. |

## Why this belongs in the programme

An observer who gets the next probability right might have discarded information needed to answer the question again. An observer with a durable record has undertaken a different task. This distinction matters whenever a proposed physical law uses a record more than once, including when a summary of a measurement becomes part of the apparatus for the next measurement.

The clock weighting is a model from the R312 calculation of light on a fixed lattice. This study asks what that rule would cost to represent. It does not establish that nature uses the rule, or that sampling one clock implements the underlying field dynamics. A proof that this response arises from the same law that moves the records remains open.

The [21 Lean statements](Checks.md) verify the rank obstruction, probability identities and scalar truncation bounds. The quantum constructions, optimal approximation proof, repeated-use arguments and precision theorem are paper arguments with reproducible calculations. None of the numbers above is a laboratory measurement.

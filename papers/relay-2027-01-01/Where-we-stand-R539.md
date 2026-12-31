# What can a bounded reader actually learn?

**Daniel John Murray · Bounded Observer R539 · 1 January 2027 · Local research edition**

[Four-page illustrated paper](R539-What-the-reader-carries.pdf) · [Try the reader offline](R539-try-the-reader.html) · [Technical route](Draft-R539/README.md) · [Replay log](R539-replay.txt)

A scientific fact needs a physical route from the evidence to a record someone can use. We asked what happens when the reader, its memory and the cost of staying ready are part of the calculation.

## The result worth trying first

Suppose the entire state of every pair of three records is identical under two different preparations. No isolated pair can tell the sources apart. But a joint test can. An earlier calculation used one comparison and obtained a yes response of 50% versus 53.125%. Four comparisons together reach **50% versus 62.5%**, the exact maximum difference in this model. A finite device can use that result to operate a switch. With equal prior odds, the best single guess of which source was used succeeds 56.25% of the time.

The switch responds to a local mark. It needs no lookup of a controller position. Its response is available for a finite interval, and an exactly reversible return erases the mark. The device still has an engineered controller. An observable invariant under the entire dynamics cannot register a change as that system evolves. [Construction and limit](Draft-R539/Device.md)

Now give a reader the three energy levels 0, 1 and 3 and let it visit the records once each.

| Order | Maximum difference in yes probabilities |
|---|---:|
| A, B, C | 8.84 percentage points |
| B, A, C | 12.50 percentage points |
| A, C, B | 8.84 percentage points |

All three individual records give no information about the answer. The first visit still matters. It changes which relationships the reader can carry into the next comparison. [All order and spectrum cases](Draft-R539/Order.md)

## A second route from the reader’s answers

In a separate experiment, an observer has to infer a hidden sign from eight signals. Every set of seven is uninformative. There are two ways to put a ceiling on the reader’s success.

1. Limit the range of energy differences its memory can retain between arrivals.
2. Vary the earlier and later probe settings and count the independent patterns in the table of answers. This count is its rank.

For this family, two energy units of span and a table rank of at most four lead separately to the same sharp ceiling of **60.546875%**. The full curves match after shifting the index by two. The proof allows the modes retained by the table to change at every step. An external phase reference breaks the rank conclusion. Even rank two can then reach the unrestricted 63.671875%. [Rank theorem, counterexample and error bound](Draft-R539/Rank.md) · [Sequential detector](Draft-R539/Stream.md)

That distinction makes the programme testable. If controlled trials exceed a prespecified ceiling, the input model, the shared phase assumption, the memory accounting or the measurement rule has failed. The calculation alone cannot identify which premise was wrong.

## What thirteen attempts buy

At width two, thirteen fresh independent batches raise the best prediction to **97.70%**. One hidden condition shared across the batches can hold it to **60.55%**. Both cases pass every check on a single batch. A different correlation can even reveal the sign to a reader that would learn nothing from independent batches. [Three exact cases](Draft-R539/Repeat.md)

A separate count asks how many classical timing histories can imitate independent timing for four three-level records. The exact minimum is seven if only consecutive triples are read separately, nine if any triple may be chosen, and nineteen for a joint read of all four. These figures assume invariant measurements and the phase ensemble specified in [Sectors](Draft-R539/Sectors.md). They are distinct from the Hilbert-space size of a general quantum source.

## What is still supplied

The One Law helps bound the response coefficients after the outcome paths have been calibrated. The constructions still supply the record types, the symmetry of a common phase shift, the couplings, a preparation, the permitted visits and access to fresh or retained systems. No Euclidean background is needed to count the paths. No spacetime dynamics has been derived here.

The next hard question is whether a reader can establish that a comparison is physically fresh using only records it can retain. An outsider who already knows the entire preparation can simply declare it fresh. A reader inside the experiment needs a procedure and an explicit failure case. Any proposed procedure has to survive the common-condition example above.

This is AI-assisted mathematical research. Both verification tools accepted the [24 formal statements](Draft-R539/Questions.in) and rejected a changed target. Six scripts reproduce the numerical results. The full theorems remain paper proofs with selected steps formalized. No outside peer review or physical trial is claimed.

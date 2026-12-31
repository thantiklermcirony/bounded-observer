# What does a shared past cost?

**Daniel John Murray · Bounded Observer R534 · 1 January 2027 · Local research in progress**

[Four-page overview](R534-What-a-shared-past-costs.pdf) · [Interactive example](R534-both-checks.html) · [Main theorem](Draft-R534/Rate.md) · [Research guide](Draft-R534/README.md) · [Verification](R534-replay.txt)

## The simplest version

Suppose someone knows whether two coin tosses will agree. They can have exactly zero information about the first toss on its own, and exactly zero about the second on its own. When they see one toss, they know the other.

A measuring instrument and an observer can share a past like that. Looking at each part separately can miss the very information that matters. The interactive example shows this for all sixteen probabilities of a particular four-input experiment. A writer sends one ordinary bit. With a small hidden correlation, the reader can give the right frequencies for every combination. Both separate independence checks can pass.

This is a reason to put the observer, their record and the check on that record inside the same calculation.

## The result worth taking forward

Fix the possible behaviour of a simpler instrument. Ask how closely its best mixture of rules can approach the target response table. Measure that gap by average relative entropy. For the model studied here the same number describes three tasks.

| Task | Meaning of the number |
|---|---|
| One trial | The least information about the upcoming input and question that has to be available in advance to imitate the full table. |
| Many ordinary trials | The limiting growth rate of the number of distinct starting labels needed to coordinate the observed frequencies. A fixed public rulebook and a trial counter are permitted. |
| One reversible comparison over a block | The best rate at which a false pass can become exponentially unlikely while the honest design passes with probability tending to one. |

The equality is a [mathematical result under explicit assumptions](Draft-R534/Rate.md). It uses established ideas in information theory and statistical tests. The third part relies on reversible control of the comparison. Each part has a precise scope. Matching a long-run frequency table is weaker than simulating the complete law of every history.

### Why the answer changed since R533

R533 priced knowledge of the input alone while protecting the later probe. R534 lets the prior information depend on both. These are two different physical conditions.

| Access to the shared past | Information for the same 16 ideal probabilities |
|---|---:|
| Either input alone or probe alone | Minimum 0.073679 bits |
| Both jointly | Minimum 0.011940 bits |
| Jointly, while passing both separate marginal checks | Explicit construction using 0.019553 bits |

These are averages over uniformly weighted inputs and probes. The last number is an achievable upper bound. It would be wrong to describe this as measuring information inside the actual trapped ion. The eight archive frequencies reused in the technical note are hypothetical targets for a separate calculation. [Proof and exact checks](Draft-R534/Joint.md)

## A direct route from the One Law

There are twelve ways for a best one-bit rule to miss two of eight questions. Remove each such pair of paths from a coherent comparison. Add up the absolute return weights. A sharp lower bound follows from positive histories. Reaching it forces every path to leave exactly the same returned vector. From the One Law the corresponding eight matrices agree, even under any common continuation. With a perfect reference return, this also forces the equal weighting of the eight paths on the calibrated span.

This is a concrete instance of geometry coming from the operations the observer can perform. The drawing on page four is a relation between questions. It does not single out the dimension or curvature of physical space. A second, untested memory sector can still behave completely differently. [Path argument](Draft-R534/Arms.md) · [Formal theorem](Draft-R534/Arms.lean)

## How to test it without assuming innocent questions

One can tolerate **arbitrary initial correlations** in the reversible design because the final interference test charges for the information that has to remain. A different physical requirement takes the place of independent incoming questions. The computation must actually be undone, including the records that might have revealed the probe. If another operation quietly clears them instead, our counterexample passes every time.

| Proposed design | One-bit upper bound | Ideal clean design |
|---|---:|---:|
| One eight-path experiment | 89.0625% | 90.5141% |
| 998 rounds in one coherent comparison, two probes, optimized hit-count filter | 1% | Just over 95% |
| 2,048 rounds in one coherent comparison, all four probes, integer evidence rule | 1% | At least 96.93% |

These are model probabilities of a final return, not ordinary answer accuracies or laboratory observations. The shortest-length result applies to the specified two-probe filter family. The much larger four-probe design is one sufficient construction. Its memory and control requirements are formidable. The small version and the deliberate false reverse are the right place to start. [Circuit and failure](Draft-R534/Return.md) · [Integer checks](Draft-R534/evidence.txt)

## What is still missing

The mathematical problem has moved from assuming independent questions to asking which physical controls make a trustworthy comparison possible. A second route uses [a known blank register](Draft-R534/Isolation.md). Both approaches must pay for some controlled part of the apparatus. A classical transcript alone cannot exclude an unused hidden copy.

The next question is whether the observer can certify that the supposed reverse really is the inverse **on all histories it will use**, including hidden memory, with a finite budget. The exact result to seek is either a sufficient operational test with an error bound, or indistinguishable lawful implementations that make such certification impossible until an explicit extra control is available. A finite family of calibration vectors gives no assurance about arbitrary unvisited states without a reachability or capacity bound.

That is a test of the framework's foundations. It does not settle why the exchange-positivity law holds, how the universe selects dynamics, how spacetime, gravity, particles or constants arise, or why living observers have subjective experience. No independent peer review or new laboratory test has occurred. There are 26 formal component results and seven numerical replays. The information-rate theorem is a paper proof. No public release is implied by this local archive.

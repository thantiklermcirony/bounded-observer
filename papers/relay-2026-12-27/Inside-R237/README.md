# One answer at one event

**Daniel John Murray · The Bounded Observer · R237 · 26 December 2026 UTC · Research in progress**

[Try the comparison](index.html) · [Main proof](Deadline.md) · [Change the geometry](Growth.md) · [Reproduce the results](Checks.md) · [R236 and its correction](https://github.com/thantiklermcirony/bounded-observer/blob/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/CORRECTIONS.md)

A detector covering a whole universe may hold the answer in a joint phase. Where is the observer who knows it? Specify the event at which the answer must be available. Work backwards from that event through the receiver, the messages, the fields and the initial record.

## The result in one example

Two different fields could carry the wave. Knowing its initial sign in advance gives no clue which field it is. Yet that one piece of information can reduce how long we have to wait to tell them apart.

Take a free quantum field with one periodic direction and two large flat transverse directions. Hold the excitation energy per volume fixed and raise the wave number $N$. Give the receiver the precise local access and communication rules in [the proof](Deadline.md). In units with amplitude and $\hbar$ equal to one, the earliest time to answer correctly on 75% of independent runs is asymptotic to

| What the observer knows | Time for one decision |
|---|---|
| The initial sign is known | $0.12072342\sqrt N$ |
| The initial sign is random and unreported | $0.18739063\sqrt N$ |

The second time is about **55% longer**. This is a comparison of optimal decisions in an ideal model. The input is one preparation on each run. The two physical hypotheses carry equal energy. The limiting constants depend on the receiver model. No data about the sign arrive separately in the hidden experiment.

## What ties the evidence together?

1. **Which difference is visible?** [Dual](Dual.md) gives an exact identity for linear records with common covariance. The least squared size of a change explaining every accessible mean difference equals the best squared signal divided by its variance. For coherent states it also fixes the minimum measurement overlap. Lean checks the projection identity.
2. **How much evidence can get here?** [Deadline](Deadline.md) uses alternative global states agreeing on every locally available test. This bounds even a reader with entangled equipment. A distributed receiver with two-qubit packets reaches the same limiting success curves. [Growth](Growth.md) changes the transverse geometry. The time grows as a square root on the flat family and logarithmically on the hyperbolic disks. On a fixed sphere the target eventually becomes impossible.
3. **Can the device transfer the information?** [Cone](Cone.md) charges only interactions in the past of the decision, including unsuccessful trials. [Lattice](Lattice.md) handles small propagation tails. On a two-dimensional lattice with sensitivity fading as inverse time squared, the specified optimal time grows as $N$ with a suitable previously entangled probe and as $N^2/\log N$ for initially independent sites. These exponents describe the local coupling model in that paper.
4. **Does the observer change the geometry?** [Geometry](Geometry.md) bounds access to the classical R236 apparatus. At the original gate at most 5.141 units of the reference charge can contribute to one event. The global quantum example used a charge growing as $N^2$ at fixed $\hbar$. Extending its local interpretation requires an additional causal model. The [rate sensor](Rate.md) shows how a classical detector can evade the amplitude restriction. The remaining cost appears in the dependence of the material wave speed on how its clock was prepared.

## What still has to work in one world

These results make different physical commitments. A lower bound from one column cannot automatically be paired with a construction from another.

| Model | What it supplies | Missing physical input |
|---|---|---|
| Coherent free fields | Quantum noise, local records, known and hidden reference, time of delivery | Energy and backreaction of mode extraction at increasing frequency |
| Finite quantum networks | A controlled interaction budget and cost of preparing correlations | A derivation of these gates and couplings from gravitating fields |
| Classical gravitating medium | Metric reaction, clock drift and causal reach | Fluctuations of a locally quantized sensor and the cost of its reference |

**The next decisive test** is to quantize the local rate-sensitive receiver with its reference and account for the energy needed for a readable signal. Can it still work with the same finite charge by a fixed proper-time deadline? The classical result gives a nonzero phase. The coherent-field obstruction concerns distinguishability in a different model. A common dynamics is needed to settle the question. Neither a universal geometry nor a unique matter law is claimed here.

[Formal and numerical scope](Checks.md) · [Lean source](Record.lean) · [Axiom reports](Record-log.txt) · [Numerical thresholds](deadline.txt)

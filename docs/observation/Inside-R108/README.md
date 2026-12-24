[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R108/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# R108 · What survives a journey between observers?

**Daniel John Murray · 24 December 2026 · Ongoing research**

[Try the clock test](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R108/index.html) · [The inverse problem](Order.md) · [One complete model](Coupled.md) · [Joint dynamics](Dynamics.md) · [Reproduce the work](Checks.md)

Imagine two rooms with identical histories of expansion. Someone inside one of them sends a plus sign. Someone inside the other sends a minus sign. Could you recover the message from a perfect record of how the room grew?

**In the model here, even the full expansion history gives no advantage over a coin toss. A local receiver can read the sign.** Both waves carry energy. Both affect expansion. Their signs disappear from the gravitational record because an exact symmetry preserves the quantities that source the geometry.

The converse question is just as important. How much of the history of expansion survives in a few readings sent to another observer, especially if the intervals on the clock are in doubt?

## First, move the clock

In [the interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R108/index.html), leave the first two controls alone. Increase the permitted interval ratio from 1.44 to 1.45. Three unchanged lengths go from excluding an entire specified class of flat Einstein models to admitting a fit. Select **A deep dip**. No rearrangement of positive intervals can now explain away the dip at this measurement accuracy. Both records let an accurate clock distinguish the two narrower starting templates.

[Order](Order.md) proves an exact formula for three readings with a bounded ratio. With any finite number of readings and only their order trusted, the infimum worst log error is **half the deepest dip below both flanks**. Prefix and suffix maxima suffice to compute it. The proof runs backwards as well. It constructs a smooth expanding then contracting alternative with a scalar field, to arbitrary extra tolerance. The comparison assumes spatial flatness, homogeneity, the total null energy condition, proportional scale readings and fixed gain.

## Then give the observer a way to find out

| Question | What is established in this model | Where to check |
|---|---|---|
| Can a local device read length with no external flux? | Driving and reading the same end of a passive guide yields a length signal. Summing every echo bounds the error without damping. | [Echo](Field/README.md) |
| Can another station receive the result? | A continuum field with local clocks can carry a specified sign. There is an explicit error and energy account also for a separate 72-bit transmission. | [Line](Return/README.md) |
| Can acquisition and communication coexist with their own gravity? | A single joint generator with three finite clocks, two fields, two stations and homogeneous feedback. The one-bit receiver error is below $10^{-8}$ for either prescribed template band. | [Combined proof](Coupled.md) · [Checks](../../../papers/observation-2026-12-24/Inside-R108/Joint/results.txt) |
| Does the evolution exist when all modes are retained? | A constrained limit, energy identity and uniqueness estimate for the stated expectation-value equations. | [Dynamics](Dynamics.md) |
| Does changing the message change gravity? | An exact polarity symmetry preserves the metric in the quantum reduction. A separate classical spatial solution preserves the metric and total stress for four query and sheet choices. | [Quantum](Coupled.md) · [Classical](Gravity/README.md) |
| Could a single moving memory replace the separate clocks? | A different lattice model uses one carrier, a two-lane return and reversible computation. Two copies and the carrier are recovered with joint failure below $0.00021$. | [Journey](Journey/README.md) · [Tests](../../../papers/observation-2026-12-24/Inside-R108/Journey/mirror.txt) |
| Does this finite transport have a sharp causal front? | No. Its early tail is exponentially bounded yet genuinely nonzero. The continuum test for a prepared polarity has an exact front. | [Failure and bound](Journey/Cone.md) |

These are mathematical constructions. No run sampled the entire clock space. Error guarantees use analytical inequalities. The [formal checks](../../../papers/observation-2026-12-24/Inside-R108/Bridge.lean) cover 28 selected statements. The [replay guide](Checks.md) draws the boundary between those checks, written arguments and numerical controls.

## What connects the results

A record of a field sign can distinguish states that gravitation treats alike. A record of a length can distinguish histories that a faulty clock conflates. In both directions, the decisive step is to specify the physical operation that produced the record and ask which changes leave it invariant. This supplies explicit examples of the Bounded Observer programme's starting question. The underlying evolution is an input to these constructions.

The earlier R107 reader used a calibrated electric field and a spatial average. This edition supplies two replacements with different costs. The guide model uses continuum propagation and ideal endpoints. The moving register uses a calibrated lattice. Neither derivation assumes that spatial flatness follows from boundedness. Flatness is one of the conditions being tested. The framework does not yet select the laws E or B, matter content, or the formation of observers.

## The remaining physical gap

The [classical solution](Gravity/README.md) resolves local stress but uses a prepared sheet sign, balanced illumination and a test observer. The [quantum receiver](Coupled.md) actually writes a result but averages gravity over the whole volume. Its example uses $2\cdot10^{210}+1$ states per clock, an exposure scale of $10^{260}$ in the specified units, prepared vacua and ideal guide supports. The exact message-front result applies to a specified polarity comparison starting at initialization. A general change to an apparatus can still alter the homogeneous geometry everywhere.

The next decisive test is to make the local stress of a **writable** receiver part of the same spatial field equations. A successful calculation must conserve total stress during the write, preserve a readable difference after the pulse and account for both the receiver's recoil and the energy source. A fixed sign at a boundary does not meet this test. Nothing here claims a detected cosmological turn or a completed theory of nature.

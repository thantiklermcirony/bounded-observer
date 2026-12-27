[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# R303 · How much of a message can a finite reader recover?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Try the four comparisons](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html) · [Recovery proof](Pair.md) · [Finite counter](Counter.md) · [Lean statements](../../../papers/relay-2026-12-28/Inside-R303/Record.lean) · [Reproduce](Checks.md)

**A finite reader can approach certainty indefinitely, even when no finite observation can deliver certainty.** This is proved for one explicit model of emission. The necessary resources depend on what the observer already knows and what the observer can keep coherent.

## Start with a real distinction between two questions

A ring holds four particles in eight places. There are 70 possible starting configurations. After each beat of 32 ticks a site leaves as light and an empty site replaces it. The dynamics are specified in [Reader](Reader.md). A parallel project investigation, *Count the telling*, compared several measurements on 48 packets. Its question about adaptive readers prompted this study. We keep its original 32-tick law throughout the ring analysis. An alternative eight-tick simulation in *A clever reader* is a different experiment.

For the 32-tick law, **every starting configuration can still leave completely empty light at each finite deadline**. No measurement on that light can always identify the start. Yet at 768 packets the following bounds hold.

| Prior question | Sufficient persistent quantum storage | Guaranteed error bound |
|---|---|---:|
| Which of all 70 configurations? | 12 qubits and a joint measurement implemented in one pass | 0.0193536% on each start |
| Which of two specified configurations? | Five coherent number levels and classical feedback | 0.0024192% averaged over the pair |

There is one decoder for the 70-way task. For the second task the reader is given the pair in advance and can change the policy with the pair. A further 192 packets multiply either error bound by 0.12, with at most 13 persistent qubits for the first task at any length. These are mathematical guarantees. They assume ideal collection, known dynamics, control and classical resources.

## Follow the reasoning

1. [Can the body stay silent?](Pair.md) Eight invertibility checks show why there is always a chance of seeing nothing. A separate backward calculation bounds the chance that the body still holds a particle. It gives both recovery guarantees.
2. [Where does the phase standard come from?](Counter.md) A blank counter with levels zero through four lets any adaptive reader of individual packets reproduce ideal probabilities on the allowed light. It must keep its charge coherent. Five levels are necessary for the universal simulation task on arbitrary four-particle streams of at least eight packets. Minimal storage for this particular pair task is unknown.
3. [Does changing the measurement ever help at 48?](Reader.md) Yes. Two finite phase references on a rare branch beat counting, even without quantum memory across packets. [Extending the search](Policy.md) to 1,555,092 history and packet-pair choices gives a gain of about 0.0000103 bits per launch for a specified 14-trigger policy. The small gain is a lower bound for the unrestricted optimum.
4. [Could the count settle what any reader knows?](Decision.md) Counting is optimal with number-diagonal single-packet measurements and classical memory. A different fixed-charge code can match a 0.6-bit count yet yield all 6.13 bits when the measurement basis can change.
5. [Why does about 0.61 bit keep turning up?](Uniform.md) Proved asymptotically for random message bases, simultaneously over adaptive readers with a specified bound on coherent storage. [Perfect discrimination](Perfect.md) has a different memory threshold. The random theorem gives no numerical cap for this deterministic 70-label ring.
6. [What happens at 64.65% remaining?](Size.md) A separate stochastic size law predicts the crossing of accumulated conditional entropy and remaining size. It does not date the onset of correlations in a coherent state.

## What remains open

The large-size behavior of a reader measuring one packet at a time on a **deterministically stirred family** remains unresolved. We also lack an implementation that derives timing, control, work and reset from the same internal laws. Extending the eight-site result requires tracking how fast the body empties and what local measurements can decode as the number of sites grows. The two rates need not agree.

These results concern finite quantum models. The work assumes quantum mechanics and the port dynamics. It supplies neither a measured physical signal nor a derivation of spacetime or gravitational dynamics. See the [evidence map](Checks.md) for the boundary between proofs on paper, checked Lean statements, numerical searches and integer arithmetic.

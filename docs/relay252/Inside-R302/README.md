[Reading edition](../README.md) · [R302 overview](../R302.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R302/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html)

# R302 · What can an observer recover by waiting?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Research in progress

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R302/index.html) · [Forward proof](Forward.md) · [Reversal test](Clock.md) · [Lean statements](../../../papers/relay-2026-12-28/Inside-R302/Record.lean) · [Replay](Checks.md)

**Two finite devices can agree exactly on every first-flash probability through 141 ticks. Give an observer control of the interaction and its inverse and the same pair can be distinguished in 13 launches.**

## The comparison

The eight output sectors have dimensions 252, 210, 210, 120, 120, 45, 45 and 10. The largest is silence. Both devices give the same average frequencies of all eight outcomes from a uniform initial body. In one, every starting state is equally likely to stay silent. In the other, the probability depends on the starting state by exactly the minimum allowed in R301 when all seven light patterns have their separate minimum variations.

| What is available | Result for the specified alternatives |
|---|---|
| [First-flash times alone](Forward.md), independent uniform launches | One fixed choice of the second device needs more than $1.74\times10^{89}$ launches for both errors to be at most 5%. The first difference occurs at tick 142. |
| [Reversible control](Clock.md), uniform initial body | Ten launches suffice for both errors below 0.1%. |
| [Reversible control](Clock.md), unknown initial state in the input sector | Thirteen launches suffice for both errors below 0.1%, even with a stated small error budget per launch. |

Each controlled launch uses 230 applications of the step, 230 of its inverse, 460 phase changes and a final binary test. Timing alone allows none of that intervention. The timing result is a lower bound from an existence proof. The control result is a sufficient protocol. These numbers do not measure a speedup at equal experimental cost.

## Follow the evidence

1. [The return probability](Echo.md). The eight dimensions alone force a strict excess in the probability of returning after a measurement and reversal from a uniform initial body. The size of this excess can be distributed between changes in the mean rates and variation within sectors.
2. [Attaining the tradeoff](Sharp.md). Every allocation on the derived lower boundary has a unitary realization. R301 is a corner of that result.
3. [Which histories prepare the mean?](History.md) A body can look uniform for all 252 separate history labels and still react differently to coherent combinations. Protecting uniformity against all superpositions can require 63,504 inaccessible dimensions.
4. [Which inputs reveal the variation?](Orbit.md) One fixed occupation basis can miss all of it. In the stated five-fermion model, uniform complex orbital rotations guarantee a standard deviation of at least 0.011415 percentage points across settings. The exact minimum in this restricted ensemble remains open within a small certified interval.
5. [What is checked?](Checks.md) The archive includes 30 selected Lean statements, exact integer certificates, numerical examples, the interactive comparison and a replay script. The longer analytical proofs remain open to independent review.

The parallel falling-body work supplied the question and the eight sizes. The results here assume finite quantum evolution and specified access to the system. They do not establish that a physical horizon can be reversed or that a particular falling process prepares the uniform ensemble. A decisive remaining issue is which differences are still visible in light that can leave once and never return. These are model calculations, with no laboratory or astronomical data.

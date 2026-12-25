# When does a wait become a clock?

**Daniel John Murray · Bounded Observer · R182 · Working research**

[Interactive comparison](index.html) · [Timing theorem](Late.md) · [Minimum energy](Energy.md) · [Proof scope](Checks.md)

Move one pulse from the start of a wait to its end. For seven ticks the two paths agree. At tick eight their relative sign reverses.

Could a stationary apparatus do this? Under a repeatable quantum step, fixed pulse, common initial state and calibrated phase reference, **no**. The apparatus itself has moved through distinguishable states. Its first eight stages can be read in principle. It also needs at least nine points in the spectral support of the tick. At minimum mean waiting energy it must run through a full nine-stage cycle on the used support. Nothing about the input specified a ring, a spatial dimension or a dial.

[Try the comparison](index.html) by advancing from seven to eight. Switch to **Three waits** to see which third reading remains possible if the start is stationary.

| Question | Result | Read |
|---|---|---|
| What do these observations force? | A test that distinguishes earlier stages using a remaining wait, a minimum phase count and an exact test for a stationary explanation. | [Late](Late.md) |
| How much error can fool the reader? | With eight occupied phases and equal error budgets, below 0.692% is impossible and 1.17% is achievable. The exact finite threshold between these bounds is open. | [Sharp](Sharp.md) |
| What is the energy cost? | Sharp lower bounds on mean energy above the floor, spread and bandwidth. Equality forces equally spaced occupied levels and an internal cycle. | [Energy](Energy.md) |
| Can a single local reader probe a joint interaction? | Three systems still participate. Only the reader needs coherent timing. Three waits can distinguish a single occupied interaction shift from multiple visible shifts in this model. | [One](One.md) |
| Could a shift leave the reader blind? | The specified pulse has excitation probability above 1/200 everywhere on the stated unit interval. The later wait can still cancel the readout. | [Gap](Gap.md) |

## Why these two branches belong together

The stationary branch shows how observations can reveal an occupied spectrum. The delayed reversal is a pattern that no stationary start can supply. It gives a way to detect when the apparatus must itself keep time. The stationary oscillator of [One](One.md) is **not** claimed to realize that second pattern. Its failure to do so is a prediction that distinguishes the assumptions.

A timing reference enters the protocol. The theorem identifies an additional internal record of time. It does not create the external controls, derive the quantum rules from boundedness, or imply consciousness. The next physical question is whether one finite autonomous system can supply the impulses, phase convention and readable record at the inferred energy cost while including its own backreaction.

[Lean source](InnerTick.lean) · [Dependency report](InnerTick-log.txt) · [Replay instructions](Checks.md) · [Hashes](SHA256SUMS.txt)

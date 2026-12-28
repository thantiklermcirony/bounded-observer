# Who times the experiment?

**Daniel John Murray · Bounded Observer · R351 · 29 December 2026 · Ongoing research**

[Illustrated paper](Read.pdf) · [Text](Read.md) · [Try all twenty markings](index.html) · [Programme overview](Overview.md) · [Reproduce the work](Checks.md)

Three marked links on a network of four sites form a star, a triangle or a path. Can one signal identify the shape and predict what will happen if the links change? The answer turns on a surprisingly physical question. **Who operates the clock?**

## Two ways to make the comparison

**Use a clock.** At the first reading the observer learns whether the signal returned. At the second, the observer changes the memory only if the first answer makes that question relevant. The wave can now return to its starting bond with the answer still on record. [Sixteen quarter periods](Short.md) are necessary and sufficient in the specified model. The previous [vertex mixer](../Inside-R350/Echo.md) is no longer required. The detector has a different timing resource.

**Build the schedule into the links.** A simple unweighted graph with 2,040 sites executes the same logical steps using the same type of incidence wave equation. A launch on one physical bond supplies an endpoint difference. The correct output can appear at any read time with nonzero arrival probability. All wrong outputs stay dark. [One missing link breaks this guarantee](Network.md). At time 21.5 the chance of a conclusive result in the intact graph is just 3.4 percent. A repeated test can succeed almost surely under ideal measurement conditions.

The fixed graph incorporates the input and programme in its construction. It has no timed switches during propagation. Preparing it, measuring the ports and preserving the record remain physical assumptions.

## The useful information and its limit

| Label | Shape | Memory at step 6 | Memory at step 11 | Tree sum after doubling | Squared-frequency shift factors |
|---:|---|---:|---:|---:|---|
| 0 | Path | 0 | 0 | 51 | $2-\sqrt2,2,2+\sqrt2$ |
| 1 | Star | 1 | 1 | 50 | $1,1,4$ |
| 2 | Triangle | 1 | 2 | 49 | $0,3,3$ |

The same label predicts the entire spectrum for a common change to the three weights. Change just two and two paths with the identical record can give 35 and 36. A record can be complete for one family of questions and inadequate for a different one. [Exact checks](quarter.txt)

## Which assumptions pay for the answer?

| Available resources | Strongest result here |
|---|---|
| Original $\pi/6$ ticks and address-preserving operations with restricted coefficients | [No finite deadline](NoGo.md) for zero error, even with a finite coherent pointer and the specified feedback. With repeated measurements, one probe can finish and reset almost surely, with worst mean about 107.04 ticks. |
| Original ticks, sign changes and a known incident site | [Fixed time approximation](Approx.md) gives joint failure below $1.294\times10^{-9}$ in 5,292 ticks, counting a wrong record or failure to restore the signal. |
| Precisely adjustable waits | [Twelve waits](Continuous.md) and local signs realize the earlier mixer exactly on this graph. Rate changes can destroy exactness. |
| Unknown stable tick and fresh launches | [Three probabilities](Blind.md) suffice away from two blind phases. The longest experiment is three ticks when simultaneous flips are available. Finite sample uncertainty matters. |
| Quarter periods, signs and one nondisturbing detector | [Exact deterministic answer and signal return](Read.md) in sixteen steps. [All 299,593 short words](short.txt) checked for the lower bound. |
| An engineered network with fixed links | [Exact label whenever the final sites register](Network.md). The chance of registering depends on timing. No uniform deadline. |

These are separate resource statements. A tick, a quarter period, a time unit in the larger network and an experimental repetition have different costs. Neither sampling rate nor storage is free.

## What to inspect first

1. Read pages 1–4 of the [paper](Read.pdf) for the prediction. [Clock.lean](Clock.lean) proves the central three-way classification under explicit operator and incidence conditions.
2. Read pages 5–8 for the physical implementation. Compare [the generator](web.py), [path proof](Embed.lean) and [full wave calculation](lab.py). The graph construction and stopping proof have separate written arguments.
3. Review [the checks](Checks.md) and the [whole project](Overview.md). No new physical observations, external peer review or derivation of the wave law from boundedness are claimed.

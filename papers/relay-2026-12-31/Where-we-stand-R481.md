# What can three short paths tell us about a memory?

**Daniel John Murray · Bounded Observer · R481 · 31 December 2026 · Local research draft**

[Walk the paths](Draft-R481/Six.html) · [Read the argument](Draft-R481/Main.md) · [Reproduce the work](Draft-R481/README.md) · [Browse all thirty studies](R452-R481.md)

Imagine two devices with six places arranged around a ring. Each of three switches exchanges two pairs of places. Both devices send you to exactly the same place. One device changes the sign of a wave when it crosses a particular seam.

You can ask a precise question after any sequence of switches. Add up the amplitudes for returning to the starting place, over all possible starting places. That sum is called a trace. **All 364 sequences with at most five switches give identical answers on the two devices.** Six switches can take you all the way around. The trace for ABCABC is +2 on one and −2 on the other.

Why should anyone care about a sign in a ring? It enters two questions that the programme had been treating separately.

1. Does changing the order of two relative motions make a difference? The same trace measures this in the [earlier field calculation](Draft-R472/Loops.md).
2. How much of a qubit stored across three carriers survives their different motions? For the specified memory the sign changes its [score](Draft-R481/Six.md) from 46/315 to 47/315. The small difference matters because the entire shorter table misses it.

## A way to check

Start three carriers in a completely random state. Measure a label for cycling their order. Send one carrier through each switch in parallel, then read the label again. Count the cases where the labels add to a multiple of three.

| Device | Predicted fraction | Percent |
|---|---:|---:|
| Original | 55/162 | 33.95% |
| Sign reversed at the seam | 53/162 | 32.72% |

The [trial plan](Draft-R481/Trial.md) gives a conservative budget of 145,000 independent, unbiased trials to put the chance of picking the wrong device below one in 50,000 for either device. These are proposals and simulations. A coherent measurement of the permutation is an experimental requirement. A short sequence on one carrier and a joint measurement on three carriers are different resources.

## A second result about clocks

Suppose the reader receives a qubit after an unknown number of ticks. The reader can signal failure, but any announced success must return the state exactly. In the [specific walk](Draft-R481/Clock.md), with a known pure launch, the largest window of possible ages grows from **13** without a clock to **14** when the clock is read first, and to **26** when the same clock can be processed jointly with the device.

The gain has a price. At 26 equally likely ages the best of three tested launches succeeds about [once in 360 trials](Draft-R481/Rate.md). One model of rare clock errors eliminates exact success. A good approximate return can survive that same error.

## Where the programme stands

The [formal result](Draft-R481/Exchange.lean) begins with the programme's exchange law and derives the matrix expression behind the memory score. The interpretation as a physical experiment needs additional operations described on paper. Both devices satisfy the law. The law alone leaves the choice between them open. The next question is what the observer must physically retain to make that joint measurement.

# What a second look can reveal

**Bounded Observer · R583 · 2 January 2027 · Local research edition**

[Try both examples](R583-walls.html) · [Main theorem](Draft-R583/Repeat.md) · [Counterexample](Draft-R583/Alias.md) · [Short paper on the missing spin](Draft-R583/paper/One-Missing-Spin.pdf) · [All twelve notes](Draft-R583/README.md) · [Reproduction log](R583-replay.txt) · [Previous milestone](Where-we-stand-R582.md)

Imagine a box with one switch on the outside. You can set it however you wish, wait as long as you wish, and inspect everything about the switch. Every time you get a new box prepared exactly as before.

**Even perfect results from all those experiments can miss a working part inside.**

In our example one box has three internal levels and the other four. Both return exactly the same output qubit for every input and every waiting time. Both cost the same mean energy to load. Both withstand every attempt in our model to take work from two copies, and both give up work on three. Every internal level participates.

## Change just one thing

Keep the same box. Load the switch, wait a specified time and see if it empties. If it does, load it again. Repeat once more. Do not reset the contents of the box between attempts.

| Observation at the chosen delay | Three levels | Four levels |
|---|---:|---:|
| First attempt succeeds | 6/7 | 6/7 |
| Three successes in a row with a fresh box each time | 216/343 | 216/343 |
| Three successes in a row on the same box | 0 | about 33.24% |

One such triple rules out the smaller ideal model. Among 12 independent triple attempts the larger one produces at least one hit with probability above 99.2%. With an independently verified one percentage point error bound on each **whole triple probability**, three or more hits in 23 trials give a false positive probability below 0.153% and power above 99.04%. These numbers distinguish two specific alternatives. A third model might mimic either of them.

The [algebra](Draft-R583/Alias.md) establishes the equality for every delay. The [2,592 comparisons](Draft-R583/aliascase.txt) check the implementation at selected times. No experiment with a physical box has been performed.

## When an observation forces an interaction

[R582](Where-we-stand-R582.md) used a known energy span to connect a message's transit time to a limit on work. Here the observer can learn something about the shape of the motion itself without assuming the size of the interior.

* **A repeated record fixes a ladder.** In a finite quantum model at rest, the switch is initially independent of its surroundings and has a known bias. If a run has a strict cutoff and the one-step probability is as large as that cutoff allows, the hidden state separates into a ladder with geometric probabilities and an extra factor. Each successful transfer advances one rung.
* **A work limit and an energy reading fix the motion.** Suppose joint access to the switches of a specified number of independent copies, at least two, never yields work in a closed cycle of controls and waits. If loading costs the least compatible energy at the specified time, the [interaction table](Draft-R583/Repeat.md) follows. Every active pair has a fixed splitting and equal mixing. Changing hidden coordinates or adding a separately evolving, invisible system leaves the same observations.
* **Finite accuracy changes the question.** Failing to see a triple does not prove its probability is zero. An arbitrarily rare sector can hide a substantial interaction error. We give [probability bounds](Draft-R583/Repeat.md) without a size limit and [an interaction error bound](Draft-R583/Selection.md) when a size limit is justified.

The proof assumes finite quantum mechanics, exact stationarity, full support, the initial product across the observed cut, fixed dynamics and ideal control. Neither the work restriction nor the least energy principle has been derived from bounded observation. A port-only proof for one copy with arbitrary overlapping hidden populations remains open. Separate [291-trial](Draft-R583/Bridge.md) and [479-trial](Draft-R583/Drive.md) proposals can falsify specified three-copy work hypotheses under calibrated timing assumptions. They cannot establish a universal absence of work.

## The same question across space

Consider a chain of interacting spins. There are two preparations on which **every team that misses even one spin** gets the same complete experimental history. One is thermal. In the other the difference is a single correlation among all the spins. Comparing every spin on one specimen reveals it. For the chosen parameters a specific three-copy cycle releases one fifty-fourth of the gap on average in the second preparation and costs one twelfth of the gap in the thermal one. Preparation and control costs are excluded. [Read the five-page paper](Draft-R583/paper/One-Missing-Spin.pdf) or [inspect the ideal simulator results](Draft-R583/paritylab.txt).

There is a separate [gravity calculation](Draft-R583/Interior.md). In a static spherical spacetime, a crossing clock with a known sideways momentum can in principle recover two metric functions by sending each timestamp in two directions. Finite readings can resolve a smooth average even when curvature at an individual point remains ambiguous. This starts from a specified spacetime and light law. We have no derivation taking the qubit interaction table to that spacetime.

## Where this leaves the programme

The common question is which observations must belong to the **same physical history** to distinguish two worlds. Pooling independent copies is powerful for tests of work. A retained interior is indispensable for distinguishing the matched examples with this type of reload. Combining records from all sites is indispensable in the chain example. The observer's access and timing conditions enter each theorem explicitly.

The next test is to replace exact saturation with a prediction about future sequences of finite length, uniformly over unknown interiors. The rare-sector example rules out a uniform guarantee on the entire hidden Hamiltonian. An error guarantee for outcomes that an observer can actually gather may still be possible. The deeper open step is explaining why a real system should approach the optimum at all.

All 12 calculation transcripts reproduced, including the ideal Aer comparison. Six Lean files checked 29 supporting declarations. The main operator arguments are written proofs awaiting outside scrutiny. No claim of empirical confirmation, unique fundamental dynamics, particle selection, a cosmological initial state, life or subjective experience follows here. The separate BO-QVC level-2 fold rejection is unchanged.

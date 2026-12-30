# Which part of the world can an observer recover?

**Daniel John Murray · The Bounded Observer · Programme overview through R417 · 30 December 2026 · Ongoing research**

[The new study](Draft-R417/README.md) · [Previous step](Where-we-stand-R416.md) · [Programme through R415](Where-we-stand-R415.md) · [Reproduction](R417-replay.txt) · [Public programme map](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/docs/programme-overview.md)

Suppose you could repeat a measurement forever, with any timing you liked and no experimental error. Could you still be wrong about what was out there?

**Yes.** Write down these two lists.

- A has 0, 1, 4, 10, 12 and 17.
- B has 0, 1, 8, 11, 13 and 17.

Count every distance between entries. Every answer is the same. This is a [classical example of ambiguous distances](https://www.sciencedirect.com/science/article/pii/0097316577900139). It gives the computing and physics branches one problem that can be followed all the way through.

## Give the observer one more thing to do

**As a computer scientist**, treat the entries as event times. A complete tally of the gaps answers every question about how often a gap occurred. Add an event at time 18. Only A adds a gap of 14. In fact, comparing the old and new reports recovers every original timestamp. Anyone promising that one extra operation must preserve enough information to tell all possible histories apart. [Try it in Python](Draft-R417/History.md).

**As a physicist**, treat the same entries as energy levels. Prepare the same equal superposition. Ask whether the system returns to its starting state. The probability curve depends on precisely those same gap counts. Nothing about the choice of waiting time will ever distinguish A from B. Now reverse the sign of just the prepared direction halfway through the wait. The predicted returns in one setting are **3.23% and 56.83%**. [See the calculation and experiment](Draft-R417/Echo.md).

The argument extends beyond the example. In the finite model the two curves recover all visible energy levels and their weights up to a common shift and a reversal. Those two ambiguities survive for a reason. Both operations are blind to them. The timing and control resources have to be supplied. The 21-trial design is a test of two particular spectra under a five-percentage-point error budget. It has not been run.

## Why computing belongs in the centre of the programme

A programmer can save the true history, compare different summaries against it, change one operation and run the whole experiment again. That makes [Computational Sufficiency](https://github.com/thantiklermcirony/bounded-observer/tree/92beb6727c08c0a0955a8c8864e81549dad15b58/branches/computing) a practical way to test what an observer can afford to forget. Its questions run in both directions.

| If you want to know… | Try this comparison | What it establishes |
|---|---|---|
| Can the past be discarded? | [Fresh and reused references](Draft-R415/Reuse.md) | Identical single readings can hide very different joint errors. |
| Can a reduced record update itself? | [Two stages and three histories](Computing-R415/README.md) | Summaries that work with fresh access can fail once only the summary survives. |
| Are two instruments really calibrated alike? | [A clock that reverses every tick](Draft-R416/Clock.md) | Agreement on many timing moments can coexist with maximal disagreement. |
| What extra intervention breaks a tie? | [One appended event](Draft-R417/History.md) and [one midpoint reversal](Draft-R417/Echo.md) | Exactly the same hidden ambiguity is exposed in two different experiments. |
| Can the observer physically make and keep the comparison? | [The instrument and the archive](Draft-R417/Machine.md) | A physical pulse can be measured with restored battery and a sharp memory cost. |
| Can the clock be entirely inside the system? | [Changing the rate](Draft-R417/Rate.md) and [seeing the finish](Draft-R417/Invariant.md) | An invariant reader can be blind to the very change the observer wants to detect. |

A tested software example, a proposal to a maintainer, an accepted improvement, a formal theorem and a laboratory result each answer different questions. The current review edition includes the general demonstrations. Repository-specific contributions have their own review and evidence requirements.

## Where this leaves the ambition of one theory

The [founding equivalence](https://github.com/thantiklermcirony/bounded-observer/blob/92beb6727c08c0a0955a8c8864e81549dad15b58/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) supplies finite complex matrix returns under a specific exchange condition. This study uses those returns directly to [test a common reset](Draft-R417/Reset.md) and [constrain a uniform clock](Draft-R417/Controller.md). The spectral experiment assumes a particular time evolution and access to a reflection. These physical operations have not been deduced from the exchange condition.

| Larger question | Best relevant result here | What has yet to be supplied |
|---|---|---|
| Quantum theory and time | A hidden-delay saturation rule forces a whole curve. The echo identifies its visible spectrum under stated controls. | A reason that the same physical world supplies the evolution, reference, intervention and readable finish. |
| Motion and gravitation | These record tests start without distances in space. | The shared spacetime structure and the gravitational balance condition are separate open derivations. |
| Matter and cosmology | Some candidate spectra can be distinguished using finite observations. | Which particles, interactions, constants, large-scale history and initial conditions nature selects. |
| Life and observers | A precise distinction between copying a record, retaining it and being able to use it later. | Why self-maintaining observers arise and which physical processes, if any, explain subjective experience. |
| Evidence | Exact counterexamples, conditional theorems, numerical controls and a proposed measurement. | Independent checks and observations capable of adjudicating the physical assumptions. |

The next test is whether a device can supply its own midpoint operation with a finite reference that also records when the operation took place. The first comparison should remove the external trigger while holding the two candidate spectra fixed. If the contrast disappears, identify which resource restored it. If it survives, measure the preparation, memory and disturbance needed. This question links the founding law to an actual observer more directly than adding more examples of the same contrast.

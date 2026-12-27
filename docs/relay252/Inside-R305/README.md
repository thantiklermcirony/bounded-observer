[Reading edition](../README.md) · [R305 overview](../R305.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R305/README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html)

# R305 · What the reader gives away

Daniel John Murray · 27 December 2026 UTC · Local research edition · Ongoing

[Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R305/index.html) · [Reproduce the work](Checks.md) · [Lean](../../../papers/relay-2026-12-28/Inside-R305/Record.lean)

**How much can an observer keep after making just one classical record?** A reader can be good at naming what happened and poor at preserving the correlations that made the observation possible. Even when its storage stays fixed, the answer depends on which question is asked and who knows when it will be asked.

## Start with the eight-site body

Four particles occupy eight sites. The body emits one packet at a time. Count one packet and keep every other packet coherent. We use eight internal ticks per emission as in the separate reader study, distinct from the 32-tick dynamics of R303 and R304. The law and all parameters are specified in this package.

| What must survive? | Count the first packet | Count the second |
|---|---:|---:|
| Which of 70 starts was sent | 51.81% | 77.12% |
| A maximally entangled test state | 50.00% | 76.79% |
| The most vulnerable entangled input | 50.00% | 51.19% |

The last two rows are squared fidelities on a joint input and isolated reference. The tests have their own optimal decoders. For a single binary count the middle score also equals the best guessing rate in the hardest orthonormal alphabet. Two extreme directions alone determine the bottom score.

1. [Ring](Ring.md) specifies the dynamics, the finite collection bound at 521 packets and the two optimal label scores.
2. [Recovery](Recovery.md) proves which quantum and classical tests agree. A four-outcome example breaks the agreement. It gives a proposed experiment and the numerical margins.
3. [Delay](Delay.md) explores later counts and an initial fair two-time strategy. [Effect](Effect.md) checks the first eight input effects with integer arithmetic.

## The deadline and the observer

The reader has to count by packet eight. It can continue collecting the rest. The source knows the strategy and tries to choose the worst input. When it learns the exact time in advance, the best guarantee is **91.7404% to 91.7405%**. A private draw moves the optimum to **95.0612% to 95.0620%**. Five times suffice for the lower bound. One adversarial input bounds every independent draw from above.

4. [Game](Game.md) gives the strategy, the two witnesses and the test for when timing helps.
5. [Leak](Leak.md) derives a sharp crossover. Suppose an independent message sometimes reveals the chosen time before the source commits, and both parties know whether it arrived. In the ideal limiting experiment the advantage disappears at a reveal probability between **64.285% and 64.287%**. With no receipt flag at the reader the exact crossover remains open.

These results require a calibrated receiver, a classical note, unrestricted joint recovery and, for the private strategy, a timing resource independent of the source. They price an intervention made by an observer inside a specified quantum model. They leave open how a finite autonomous observer obtains those resources under its own dynamics.

## A different question about memory

Consider a classical message of $n$ bits sent in a known random orthonormal basis of $n$ qubits. At large size, counting one qubit separately leaves about half the original information, counting two leaves about a quarter. For 100 bits the specified read averages 49.305 and 24.646 bits respectively. This ensemble is a mathematical comparison. It is not assumed to describe the ring.

6. [Read](Read.md) gives exact averages, a small counterexample to finite optimality and matching asymptotic optima even for adaptive group choices.
7. [Shape](Shape.md) proves the uniform posterior bound with an additive constant.
8. [Memory](Memory.md) prices a coherent message sent between two readings.
9. [Stream](Stream.md) shows that a one-pass reader with unlimited classical notes and coherent dimension $o(2^n/n^2)$ gets only about **0.60995 bits** at optimum in this limit. A fixed improvement is possible with order $2^n/n$ dimensions. The interval between these scales is open.
10. [Notes](Notes.md) shows why erasing a prefix note before using it can cost much more than compressing it later.

## Evidence and next test

The [replay guide](Checks.md) separates paper proofs, integer calculations, numerical explorations and 30 selected Lean statements. The result is conditional on finite quantum mechanics and on the operational restrictions in each experiment. No physical observations were collected. Nothing here selects a unique fundamental dynamics or establishes a theory of everything.

The next test is to account for the timing resource inside the same finite dynamics as the observer and source. If knowledge of a clock can reproduce the proposed advantage without a fresh independent choice, the operational interpretation must change. The paired work on a physical reader has a local handoff. Held-back studies remain separate.

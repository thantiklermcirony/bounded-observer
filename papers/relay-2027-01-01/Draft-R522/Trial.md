# A physical dictionary and two ways it can fail

**R522 · Prospective tests only**  
[Guide](README.md) · [Packet preparation](Source.md) · [Collecting without timed slots](Arrival.md) · [Paired carrier comparison](Two.md)

## 1. Meet the problem left by R521

Two readers have $s$ distinct local types with equal frequencies. Assume the physical source has exactly $s$ stable settings, each distinguishable by both people. Their relationship must be a permutation. The separate frequencies give no dictionary. Repeatedly sending words that depend only on the two separate archives cannot help. Even an adaptive conversation with independent random coins then has the same law for every permutation, by induction on the transcript. An independent reference signal alone does not reveal which physical state the two labels describe.

Give the readers one more resource. They can keep the **same physical specimen** in its setting while it is successively read at the two ends. Only one specimen is in the apparatus at once. Its arrival or a confirmed latch can trigger the local reading. There is no shared clock. This is a testable persistence and non-disturbance premise. Holding an unchanged setting may be difficult and its cost must be counted. If either reader substitutes a fresh independent specimen, the following protocol ceases to establish a relationship.

* Alice indexes her own types from zero to $s-1$. She can impose the convention of a new name by the message she sends. Bob initially needs no translation to his own types.
* Alice reads the specimen and sends that index in a group of qubits with total spin identifying the number. For a lossless link with unknown collective change of basis and unknown internal ordering, $2(s-1)$ active qubits are necessary and sufficient to send any of $s$ numbers in **one** group under the [packet contract](Packets.md). If using the invariant writer, $s-1$ retained qubits suffice as well as the fresh neutral supplies and invariant controls in [Source](Source.md). Without this limit on group count there are other encodings.
* Bob obtains his own reading on that specimen and records the two names together. Automatic return of every group, independent of its content, delimits the exchange by conservation. A new exchange starts only after the specimen is released and the apparatus is reset. A distinct completion signal is needed if the end cannot otherwise be determined.
* After $s-1$ **different** matches the remaining match is forced. Before then, with $k$ different noiseless matches, $(s-k)!$ permutations remain possible. For independent uniform draws the expected number of specimens needed by a reader tracking completion is $\sum_{k=0}^{s-2}s/(s-k)$. For a fixed budget of $L$ draws a bound on the probability of two or more unseen types is $\binom s2(1-2/s)^L$ by a union bound over missed pairs. Here $s\ge2$ and $L\ge1$.

The reader needs a table of at most $s$ local names plus the received labels and seen flags. One-bit transmission uses two flying qubits and four one-way carrier traversals with a blind return. If Alice must learn Bob's existing private names too, a reverse exchange is required. The procedure assumes known preparation, local readout and a common way to count spin sectors. It learns the specimen dictionary. It does not explain how to construct the two readers from scratch.

**Control.** Randomly break the specimen association while preserving each side's local distribution and every message size, trigger and route. Use fresh data to test the dictionary. Under independent uniform rematching, agreement with a fixed bijection has chance $1/s$ per trial, conditional even on the training record. If the source is biased or histories are correlated, the control law must change. A score still near one in a supposedly independent control is a reason to audit leakage and the randomization.

For imperfect local labeling the errors include both readings, the writer, the transmission and setting change. If each complete training exchange has conditional error at most $\eta$ under all previous histories, any failure over $L$ exchanges costs at most $L\eta$ in addition to the missing-type bound. The lossless passive collector does not handle missing arrivals. Using [the corruption formula](Packets.md) also requires a way of recognizing the end of a damaged batch.

## 2. A single observed signature of different dynamics

Consider two different **four-level** controls that can each prepare every pure state. One preserves an alternating form on pairs, the other can break every such form. In the noncommuting ninth-root model the two alternatives arise at the same subdivision count. [Closure](Closure.md) gives the conditions. Here is a proposed experiment within that model.

1. Establish the four-level model, coarse clocks and the return of the same ninth-root gate over the whole device. Independently calibrate the two copies, preparation and readout. Establish the noncommuting branch. Freeze one candidate maximally entangled alternating line of the form in [Two](Two.md) using separate pilot data.
2. On fresh independent trials prepare that pair, send both copies through the same gate, then measure return to the line. Keep every trial. Declare in advance what qualifies as a valid run and how loss will be scored. For the simple zero-failure rule count any missing result as failure.
3. Under the unequal-step alternative the true failure probability is at least $\sin^2(\pi/9)$ for every allowed candidate. Under the equal-step alternative a correctly calibrated optimum returns with certainty in the ideal model. The ideal unequal-step chance of zero failures in 25 trials is bounded by $\cos^{50}(\pi/9)\simeq0.04460$. This is a one-sided test against one composite alternative. The rule cannot certify arbitrary assumptions. One failure is insufficient to prove unequal steps.
4. Swap order, deliberately misalign the two actions, and insert a known form-breaking control. Repeat the independent preparation and readout checks. A device that always reports a return must fail at least one control. Exclude none of these trials on the basis of their outcomes.

For a justified bound $\eta$ on how much preparation, readout and gate error can suppress the failure probability, use $`p_*=\max(0,\sin^2(\pi/9)-\eta)`$ in place of the ideal floor. With independent trials or a uniform conditional floor, the probability of zero failures is at most $`(1-p_*)^B`$. With $\eta=0.02$ a predeclared $B=30$ suffices for 5%. If the floor is zero this design has no exclusion power. Calibration uncertainty needs its own confidence allocation. Approximate ninth-root return alone is insufficient to bound this error.

## 3. What would count against the proposal?

A failure of the coarse calibration or of whole-device repeatability blocks the inference from [Root](Root.md). A physical hidden counter is a rival model with a larger state space. A third independent perfect label surviving every common full-unitary action on a pair would contradict the two-message conclusion **if** the full action, irreducibility, common use and absence of extra signals were independently secured. Near-perfect performance for a handful of motions does not establish such a contradiction.

These are distinctions between specified apparatus models consistent with ordinary quantum mathematics. The proposed trials do not yet separate the Bounded Observer framework from established quantum theory. No hardware, participants or external interventions were involved.

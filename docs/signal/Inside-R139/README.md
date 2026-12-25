[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R139/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The cost of a reading

**Daniel John Murray · Bounded Observer R139 · 25 December 2026 · Ongoing research**

[Interactive results](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R139/index.html) · [Verification guide](Checks.md) · [Energy threshold](Rule/README.md) · [Finite recorder](Clock/README.md) · [Experimental check](Evidence/README.md)

## Abstract

An isolated classical clock can give the right time at every speed while being unreliable as soon as it is read. We ask when a wave that reports the clock's state also makes the clock an amplifier. In one canonical three-field class, a measured conversion coefficient and the resting energy per inverse width determine a threshold in the weak-clock limit. At equality we construct finite incident packets whose normalized conjugate response grows linearly in slow time. A quantum derivative inequality then rules out extending this response to arbitrarily weak clocks at fixed quantum scale if the decoupled receiver has only the classical clock energy available.

We also construct an autonomous finite receiver that returns its source excitation while recording a phase sign. It uses joint access to the paths, prepared memory and engineered interactions. Its stored answer costs the measured object coherence. This second model clarifies which conditions allow energy recovery. Building such an apparatus from the first field theory is open.

## The result that changed the direction

In R138 the more promising clock gave a centre response of +0.009742 after 24 periods. Continuing the identical linearized pulse gives +0.000687 at period 34, −0.000391 at 36 and **−0.293395 at 180**. Those are even-period readings. The intermediate odd readings show an additional oscillating component.

An independent calculation finds a mode that grows by a factor 1.02971 per period. Refining the grid, moving the boundary, changing the number of harmonics and directly propagating the calculated shape support this interpretation. [Read the audit](Floquet/README.md) and [inspect all 180 values](../../../papers/signal-2026-12-25/Inside-R139/Floquet/curve.txt). This is numerical evidence in a linearized continuum model. It establishes neither nonlinear destruction nor the failure of every kind of receiver.

## A question that can be answered with two measurements

Measure $\mu$, the weak conversion strength between the clock field and two different daughter fields. Then measure $D$, the ratio of the clock's rest energy to its inverse width for increasingly weak clocks. In the canonical normalization with squared gaps $0,4,8$ and the leading sech profile specified in [Rule](Rule/README.md), the number to compare with 16 is $\mu^2 D$.

| Value | Consequence for the limiting mixed wave equation |
|---|---|
| Below 16 | The total response norm stays uniformly bounded. |
| Exactly 16 | The strongest possible growth is linear in slow time. A specified input with only one of the two components already achieves this order. |
| Above 16 | An explicit square-integrable mode grows exponentially. |

This rule requires normalizing the fields, the kinetic terms and the width. The number 16 has meaning in those units and conventions. Five exact families agree on all the original weak resonances, the leading interaction coefficients and the tick rate for each specified width. Their energy per inverse width ranges from 4 to 64. They occupy all three regimes. Measuring frequency alone leaves out what makes the difference.

## The mathematical chain

1. **From a clock to waves.** [Packets](Packets/README.md) expands the transverse variation of a localized sine-Gordon clock. It gives an energy estimate for fixed slow time, including the massless field. Two independently integrated field models give conjugating response magnitudes 1.44564 and 1.44572 at slow time 24 and inverse width 1/32. The leading calculation gives 1.44463. A failed factor-of-two prediction and its correction are preserved.
2. **From waves to finite gain.** [Gain](Gain/README.md) proves the threshold classification for the mixed transport system. It bounds the output projection $\beta(T)$ onto a specified packet from below by $T/40$ at criticality for $T\ge12$. The illumination is normalized. The duration and the spatial extent grow. The [Lean file](../../../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean) verifies algebraic steps and a joined budget implication.
3. **From gain to expenditure.** [Readout](Readout/README.md) shows that every deterministic quantum evolution of an independently prepared probe obeys $|\beta|^2\le n_0$ for its conjugating derivative. Here $n_0$ is mean occupation of the selected output with the input empty. The proof is a Cauchy–Schwarz inequality between the one-quantum output state and the result of annihilating one quantum from the empty-input output. The bound applies to the conjugating part of a response. It also gives a sharp finite-source optimization with fixed charge sectors.
4. **From expenditure to a contradiction.** A separated receiver with a positive energy floor $`\hbar\omega_*`$ for that packet requires at least $`\hbar\omega_*|\beta|^2`$ available energy in the empty-probe case. The classical clock has only $16\alpha$ at the original binding scale, where $\alpha$ is inverse width. At fixed $T\ge12$ and fixed $\hbar>0$, this energy tends to zero as $\alpha\to0$, while the proposed conjugating response remains bounded away from zero. A closed quantization cannot preserve all these premises at once.

This last conclusion concerns a proposed extrapolation. The fixed-$`T`$ result does not exchange the long-time and small-amplitude limits. It does not establish spontaneous emission by an isolated quantum breather or its lifetime. A classical pump, a finite autonomous clock and an externally powered detector have different energy budgets.

## What can be given back?

[Reference](Reference/README.md) distinguishes a receiver supplied with an independent phase reference from a receiver that can still access the physical source of the signal. Returning a finite independent pure reference exactly can make individual signs unreadable. A coherent joint preparation permits source reuse.

[Clock](Clock/README.md) replaces a schedule of externally executed steps with a single time-independent Hamiltonian in a finite device. It recombines the two paths, restores its pump state and writes a sign into a fresh file. Choosing a stronger interaction improves each file's accuracy and reduces the object's remaining phase coherence. A moving control provides a window in which the completed files can be read. The eventual reversal and the required blank memories are part of the result.

## A test against existing measurements

[Evidence](Evidence/README.md) uses a published microwave qubit calibration on one pulse shape to predict the measured coherence on another. Across 12 settings the RMS discrepancy is about **2.1 percentage points**. Eleven of the twelve observed values lie above the prediction. This residual pattern deserves attention. The data are digitized from published figures. The measured relation comes from standard dispersive readout theory. Neither the three-field threshold nor the engineered recorder was tested by that experiment.

## What belongs to the observer premise?

An observer inside the world must acquire and retain an answer using physical states available to it. Including the receiver, source, elapsed time and reference in the calculation exposed an inconsistent extrapolation. The observer premise alone supplies no numerical value for the vertex, no potential, no universal quantum scale and no guarantee that these ideal measurements are accessible. The conditional field estimate, quantum bound, receiver construction and experiment address different links.

The next decisive test is to replace the prescribed oscillation by a finite dynamical pump whose initial energy and phase reference are both counted. The same conversion should predict the outgoing conjugate amplitude, the background occupation in empty runs, the pump's residual coherence and a later readable file. If matching the first two suppresses the last two, a receiver or its energy supply is still missing from the proposed dynamics.

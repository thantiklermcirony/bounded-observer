# When can a bounded reader really forget?

[Four orders](ORDER.md) · [A stable alternative with three](Shift.md) · [Checks](Reader.py) · [Transcript](Reader.txt)

**A third route to reverse support.** A live input can disappear from view. If a reader records it, can it make a one-off report later and then permanently forget the distinction? A finite reversible reader with no other storage cannot do this on arbitrary repeating inputs. This gives a conditional route to the four-order proof without the work rectangle postulate. It also identifies exactly where ordinary apparatus can escape.

[The pulse test](Pulse.md) takes a different approach. It allows the meter to export a record. It counts how many outputs can change by the deadline.

## 1. A repeatable test

Take one clock order and follow the same type of reading along full ticks. At stage $n$ the reader sees a window $V_n$ of live records, has state $q_n$ just before its update and reports $r(q_n,V_n)$. Update by $q_{n+1}=U_{V_n}(q_n)$. A report made after the update can be included in $r$. Give the following premises.

1. The state space is a compact metric space. Each fixed-input update preserves distances. The readout is continuous in state for fixed current input. The rules are the same at each stage. Every path carrying information from older inputs to this reading passes through the state or the current window.
2. Whenever two histories give the same current window, they admit a common continuation that repeats that window after some positive period and keeps repeating the entire intervening sequence of windows. We require only arbitrarily long finite prefixes. Inputs may be chosen without feedback from the reports.
3. On every such continuation, differences of reports for the two histories tend to zero at returns to the window. A fixed finite dependence on earlier records implies this test. It also allows a response that was only assumed to fade asymptotically. It excludes a meter that permanently displays the parity of its entire past.

The return condition is automatic for registers seeing an unconstrained sliding window of symbols. Copy a block longer than the window with a blank gap. For a moving clock cut, partition the grid into rank slices relative to the reading. Use the live slab $-12\le g\cdot z\le12$. A full time translation $2e_0$ increases rank by 12. Replicate the common overlap and the current slab every four full ticks with zeros between copies, translating along $2e_0$. More explicitly, prescribe the input on ranks $-12$ through $35$ relative to the first reading by the current slab and zeros on the rest, then translate this pattern by all positive multiples of $8e_0$. Subsequent windows see no earlier ranks. For compact tests truncate after covering the final live slab. This uses free preparation of actual staggered entries. A constrained material evolution may fail to permit the replay.

## 2. Why the present report cannot depend on that old difference

The two states at a return undergo a common distance-preserving period map $F$. The ordered pair of states is in a compact metric product and its update is also an isometry onto its image. For every tolerance, two iterates of the pair are that close by compactness. Subtract their indices. Preservation of distance puts the resulting positive iterate that close to the starting pair. As the tolerance shrinks, either the return indices become arbitrarily large or there is an exact period, whose multiples suffice.

Continuity now makes the initial difference of reports a subsequential limit of the later differences. By the fading test this is zero. Thus two histories agreeing on the live window give the same report immediately. There is no linearity assumption and no requirement to reset the hidden state. If the limiting upper bound on the absolute difference is $\eta$, the same argument bounds the initial difference by $\eta$.

For a finite permutation reader recurrence is exact. For a finite-dimensional quantum memory updated by a unitary selected by the live input, the density matrices form a compact space with distance preserved by conjugation. Expected readings of a fixed observable are continuous. The conclusion concerns these expectations with the stated unitary updates. Irreversible measurement, unrecorded environment outputs and state replacement need separate analysis.

## 3. What this gives the geometric argument

Assume four readers of the same reading, one for each forward order of [route B](ORDER.md). Each may keep its own state. They must satisfy the live-slab, recurrence and fading conditions on the tested inputs. They must agree on the outputs. The proof above confines that common reading to the intersection of the four **two-sided** slabs. The four rank calculations therefore still apply. Give compact gradient invariance and bounded calibration separately as in route A, as well as the same translations, symmetry and conservation. The [column argument](Conserve.md) gives the four coefficients. Their operators then imply reciprocal work. The access argument alone does not prove gradient invariance.

This deduction puts the assumption on how long a record stays available and on what a reader can do with a record once it has gone. The two-tick aperture, repeatability, common report and fading requirement are physical inputs. They cannot be inferred from a finite number of distinguishable states alone. A slab being live means the information can enter **directly** only there. The result concerns all additional dependence through memory. It does not demand a person literally moving backwards in time.

## 4. Why a memory restriction is needed

* A two-state reversible parity reader on a binary stream can remember an earlier bit forever. It fails fading.
* A two-state shift register that overwrites its state with the current bit returns exactly the preceding bit. It passes fading and fails distance preservation for each fixed input. The full operation can be reversible if the displaced state goes out on an output channel. In fact swapping the incoming bit with the old register performs the delay, with no need for fresh blank cells if the outgoing bit itself is the wanted output. The map on the **joint** pair is a permutation. On the retained state alone it erases the difference. Global reversibility is insufficient.
* For a quantum example start with a spin in one of two opposite states. Repeated rotations return the distinction. Swapping the spin with an identical incoming state instead exports the distinction and makes the retained states coincide.

These cases explain why the source of a readout, its output ports and its return to service all matter. The finite checks illustrate the proof. A laboratory test would have to track channels that carry a difference away, and allow for recurrence times longer than an observer can wait.

**Provenance.** The joint project investigated a bounded reversible reader as an alternative to reverse orders. This proof uses periodic continuations and simultaneous recurrence in place of demanding that the reader return to a prescribed blank state. It also retains the case in which the outgoing signal carries the old state.

**Following the record through a cycle.** Compare the [real spin readouts](Observed.md), [reversible source](Stores.md), [autonomous clock](EchoClock.md), [tidal time threshold](Window.md) and [reserve test](Reserve.md). The measured data concern the control relation in silicon.

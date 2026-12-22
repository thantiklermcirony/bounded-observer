[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Counterworld.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two observers can repair their records with only one possible advance

**[D] Finite construction for review · 21 December 2026**  
[Guide](README.md) · [Exact checks](../../collection/Record-Law/counterworld.py) · [Output](../../collection/Record-Law/counterworld.txt)

## 1. Which implication fails?

**[F] Reliable exchange and correction, even with a record necessary for continued service, imply physically available independent advances of local clocks.**

Here two stations repeatedly send each other bits. Each corrects a damaged message, retains a record after the message is gone, and uses it later to keep a service operating. A single reversible rule drives the entire system. A measurable difference between two clock readings stays exactly constant on every allowed trajectory. Each clock runs. Neither can advance on its own.

An observer here is a finite receiver that reads, stores, communicates and acts. A missed service during any round counts as a failure. The model says nothing about subjective experience, reproduction, permanent death or the spontaneous assembly of these devices. It tests a logical implication of the stated capabilities. A physical clock offset and a change of coordinate lapse in a continuum theory are different operations. The construction cannot dismiss a theorem that already assumes a canonical metric, an open set of smooth initial data and a nonzero lapse preserving their constraints.

## 2. A closed world with no external switches

Take two stations and a relay on each of two separate paths, one channel in each direction. Each station serves as source on one channel and target on the other. A carrier on each channel moves between the source $S$, relay $X$ and target $B$, with each leg taking one tick. It can also wait at the source. All positions and registers are finite. Only graph adjacency is used.

One directed channel has the following state.

| Location | Registers |
|---|---|
| Source | A length-$`K`$ circular tape of cue bits with front $s$, and a work bit $r$ |
| Relay | A length-$`K`$ circular tape of three-bit error masks with front $e$ |
| Target | Memory bit $m$, clock $t$ modulo 18, and write inhibitor $c$ |
| Carrier | Phase $p$ modulo 18 specifying its location and route, three-bit word $d$, and answer rail $a$ |

The two channels have disjoint registers. For each tick, perform the row for the **present** carrier phase, then advance $p,t$ by one modulo 18. All gates at a row act only where the carrier is. The target clock advances locally even when the carrier is elsewhere. Each operation is part of the same time-independent rule. $\oplus$ means bitwise exclusive or, $\mathrm{rep}(s)=(s,s,s)$, and $M$ returns the majority bit.

| Phase | Site | Operation |
|---|---|---|
| 0 | S | $d\gets d\oplus\mathrm{rep}(s)$ |
| 1 | X | $d\gets d\oplus e$ |
| 2 | B | $m\gets m\oplus(1-c)M(d)$ |
| 3 | X | $d\gets d\oplus e$ |
| 4 | S | $d\gets d\oplus\mathrm{rep}(s)$ |
| 5 | X | Pass |
| 6 | B | If $t=6$, set $a\gets a\oplus m$ |
| 7 | X | Pass |
| 8 | S | $a\gets a\oplus s$ |
| 9 | S | $r\gets r\oplus(1-a)$, then $a\gets a\oplus s$ |
| 10 | X | Pass |
| 11 | B | If $t=11$, set $a\gets a\oplus m$ |
| 12 | X | Pass |
| 13 | S | $d\gets d\oplus\mathrm{rep}(s)$ |
| 14 | X | $d\gets d\oplus e$ |
| 15 | B | $m\gets m\oplus(1-c)M(d)$ |
| 16 | X | $d\gets d\oplus e$, then rotate the relay tape one place |
| 17 | S | $d\gets d\oplus\mathrm{rep}(s)$, then rotate the source tape one place |

The inverse decrements both phases and reverses the operations in the recovered row. The tapes rotate back before their fronts are reused. This proves bijectivity even with incorrect inputs and unprepared memory. There is no deletion of the source, error record or packet history by a reset. The initial blank registers, synchronized phases, local routing, fixed devices and one shared elementary update are supplied resources.

## 3. Necessity, reliability and cost

Start both channels with $p=t=d=m=a=r=c=0$ and arbitrary independent cue tapes. Permit any sequence of masks of Hamming weight at most one on each tape. The same mask acts on four crossings of a given round. For all these inputs

$$M(\mathrm{rep}(s)\oplus e)=s.$$

The memory therefore contains the right bit at phase 3. The entire travelling word is blank by phase 5. On arrival at phase 6 the target uses $m$ to select the answer rail. The source compares the rail with its own cue by a reversible switch. At phase 9 the carrier lies on the work rail $a=0$ exactly for a correct answer. Only this rail operates the work bit. The remaining gates undo the answer and clear the memory by replaying the same physical message. Both tapes rotate. After $\mathrm{lcm}(K,2)$ rounds every ready preparation returns to itself. All $K$-round prefixes of independent cues and permitted errors can be encoded in the initial state. A single finite world then repeats. It supplies no unbounded stream of fresh randomness.

The two record values are necessary for this task. Change just the current remote cue, fixing the local station data and all other tape entries. At phase 6 the incoming word and rail are blank. The only local distinction between the two cases is $m$. Without that distinction any local policy must use the same answer distribution. Its worst-case success is at most $1/2$, attained by a fair guess. With the bit, success is certain. Setting $c=1$ in the initial world disables both writes and misses service on every cue 1. Reenabling them restores service. Flipping just the stored bit immediately before the decision also defeats either cue. That last comparison is a counterfactual preparation, separate from the autonomous trajectory.

Two flipped bits in a word defeat the majority. Independent changes to a mask between the four crossings can also defeat cleanup. Neither arbitrary noise tolerance nor indefinite recording without reused input is assumed. In any finite reversible device, if $n$ independent binary disturbances leave all other registers identically restored with no remaining history in them, an environment holding the distinctions must have at least $2^n$ distinguishable states by injectivity. The tapes explicitly pay for that finite capacity.

## 4. A clock restriction that survives a unitary description

Let $U$ denote the global tick. The difference $p-t$ modulo 18 on each channel is invariant on **every** state. Thus all histories starting with the two readings equal stay in the equal sector. An advance of the target clock alone cannot occur under any number of forward or reversed ticks. If the two clocks start with any nonzero offset, both conditional action gates miss their moment even though the corrected record is accurate. The work bit then misses every cue 1.

Represent the finite configurations by orthonormal basis vectors. The tick is a permutation unitary with reversal $U^\dagger$. Composition, reversal and the ordinary unnormalized matrix trace therefore give the project's finite trace representation. Indeed for identical travellers the exchange-weighted quadratic expression is the squared Hilbert–Schmidt norm of a sum of tensor operators with factor permutations. Tracing a permuted tensor closes each cycle into the trace of the corresponding product. This is the finite matrix direction of the project's [One Law theorem](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257). Mathematical composition of tests does not supply independent physical controls.

Even a continuous time-independent generator can preserve the restriction. Write $U=\sum_j e^{-i\theta_j}P_j$ with distinct eigenvalues, spectral projectors $P_j$ and angles in $[0,2\pi)$. In units with tick duration and $\hbar$ equal to one, $H=\sum_j\theta_jP_j$ is positive semidefinite and has $e^{-iH}=U$. Each projector onto a fixed offset commutes with $U$, hence with its spectral projectors and $H$. No continuous evolution generated by this $H$ can escape that sector. Its energy is conserved. This optional interpolation ensures exact records at integer ticks only. Spatial locality was established for those ticks. A local Hamiltonian at intermediate times has not been shown.

## 5. Why independent operations alone would still be insufficient

As a separate extension, allow one additional target-clock tick $C$ as an intervention. Use a valid prepared trajectory with cue 1 just before phase 6. Compare the two orders, with every other preparation fixed.

| Operation order | Final $(p,t)$ | Answer rail | Work bit after three further ticks |
|---|---|---|---|
| $C$ then $U$ | $(7,8)$ | 0 | 0 |
| $U$ then $C$ | $(7,8)$ | 1 | 1 |

Both histories end the two operations with the same clock readings and memory. A later physical bit distinguishes their order. This concerns a change to the apparatus. It is no contradiction of coordinate invariance. A derivation using equivalent local histories must explain which changes are actually passive changes of description, and which records must agree under them.

## 6. Scope and check

The conclusion is a failure of implication from the specified finite capabilities to independent local clock control or to a unique continuum dynamics. The model has no dynamical spatial metric and supplies no gravitational field equation. Nothing here rules out embedding such a machine in a gravitational world. An argument about smooth constraint preservation must justify its accessible preparations separately. Even the weaker requirement of one admissible lapse per continuum preparation is a statement about a much richer class of data than these finite histories.

Run the standard-library [program](../../collection/Record-Law/counterworld.py) with Python 3.12 and assertions enabled. It enumerates the full 663,552-state directed system at $K=1$, which implies the product permutation on 440,301,256,704 global states. It checks all 4,096 clean bidirectional preparations at $K=2$, including independent permitted errors, and checks the interventions and timing example. The general-$`K`$ argument and spectral interpolation are analytic. [Recorded output](../../collection/Record-Law/counterworld.txt).


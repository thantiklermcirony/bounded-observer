[All studies](../../ORDER.md) · [Original source](../../collection/The-Ninth-Tick/Carrier.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a record keep its own carrier here?

**Bounded Observer · An autonomous reversible example and a necessity theorem · 20 December 2026**

Take one object with an internal bit and an unknown quantum payload. Let it encounter a signal once. Its bit starts blank. Afterwards the object has to stay within a small region while both the signal and any escaped part continue on their way. The object needs no further source of messages to stay. How do we tell whether an internal record actually helped?

Here is one precisely delimited answer. In a two-path network, record quality sets the maximum probability of permanent residence. For two equally likely environments, a perfect record makes that probability one. Without accessible information about the earlier signal the best guarantee is one half. A record swap, a wrong response and a rescue separate the act of retaining a bit from using it. The object persists locally by interference. Its global excitation number is conserved in every outcome.

[Lifetime theorem](Lifetime.md) · [Information resources](Resource.md) · [Closed-ring calculation](../../collection/The-Ninth-Tick/carrier.py) · [Values](../../collection/The-Ninth-Tick/carrier.json) · [Selected formal results](../../collection/The-Ninth-Tick/Carrier.lean)

## 1. What exists before the encounter

The model has directed channels with a one-slot shift, finite internal registers and local unitary scattering. A tick repeats the same operations. All pulses, including any that control an interaction, occupy channels. The candidate physical system is the excitation together with the information carried by it inside the two loops. The apparatus and environment are supplied. No act of looking is required for their dynamics.

* **Environment.** A static local setting $`b\in\{0,1\}`$ adds one waiting slot to the first loop if $b=1$. A passing marker has three states, absent, present with zero and present with one. At the setting a local reversible gate adds $b$ modulo two to the value of a present marker. An incoming marker starts present with zero. It then travels to the junction by a channel, passes once and continues beyond it. At long times assume a nonreturning line. At finite deadlines use rings longer than the experiment. The setting, the start positions and their relative timing are part of the preparation.
* **Carrier.** A separate incoming excitation carries a binary flag $f$ initially zero and a freely chosen two-state payload. All gates act as identity on the payload. It can even be entangled with a reference. In loop two the excitation waits one additional tick if its own flag is 1. Either loop takes four ticks otherwise. The optional wait is internal to the loop, so loading takes place before either wait. Its timing depends on a local record in the first loop and on the moving flag in the second.
* **Junction.** In the two ports of the loops use symmetric and antisymmetric combinations $u=(1,1)/\sqrt2,\ v=(1,-1)/\sqrt2$. Call the external port $e$. Without a marker, exchange $v,e$ and leave $u$ alone. With a marker of value $b$, exchange $u,e$ and add $b$ modulo two to the flag on both exchanged components, leaving $v$ alone. Both rules are unitary involutions. The presence and value of the marker control a single fixed scattering operation. Give each return a minus sign. Thus two simultaneous returns of the same sign go back into the loops without loss. A lone return has a component on the outward port.

**A wait is a permutation.** On a loop numbered 0 through 3 send 0 to 1, 2 to 3, and 3 to the junction. Without a wait send 1 to 2 and leave spare slot 4 fixed. With a wait send 1 to 4 and 4 to 2. Use the same permutation for a spectator pulse of either type. The different time of arrival can therefore be measured separately. Moving an occupied input onto an occupied delay slot is never implemented by silently overwriting it.

A marker arrives with the carrier. It transfers the challenge to the initially blank flag while putting the excitation into $u$. Empty incoming loops supply no other amplitude. Call that moment tick zero. After that first encounter the empty-marker branch runs by itself. No clock outside the network orders a later change. The two scatterings and the cue route were designed into the rule. A badly timed or absent marker can prevent capture. In fact [Lifetime §2](Lifetime.md) proves that the empty-marker junction alone cannot load the permanent component from an ordinary incoming pulse.

## 2. Which physical property depends on the record?

Fix the boundary as the ten represented loop slots and define $S_H$ as the probability of finding the payload there at tick $H$. This criterion concerns keeping an identifiable excitation in a region. No utility table or biologically defined survival threshold enters the equation. Since the line carries all outgoing amplitudes away, $S_H$ decreases and equals the probability of no escape through tick $H$. An outgoing arrival can be detected without interacting with any later internal state. Conditional on still being inside, a joint local reader can recover the original payload perfectly by leaving the spectator degree intact and ignoring location and flag. If it has left, the inside is the vacuum, independent of that payload. Thus this is also a quantum memory with a readable erasure indicator.

The pair of actual return times is $(4+b,4+f)$. When the flag is right both return at once and the state stays inside. When it is wrong one path takes four ticks and the other five. The exact [two-return theorem](Lifetime.md) gives $S_\infty=0$ in that sector and a mean residence of 20.25 ticks. **The first observable difference is on tick 4.** At the end of ticks 0 through 3 the carrier is still entirely inside for either flag. A single early return on tick 4 loses a quarter of its probability.

The escape changes where the flag and payload can be recovered. It does not annihilate a particle globally. Neither inferring the presence of an internal record nor an observed signature of local loss establishes consciousness.

## 3. Necessity under a specified decision interface

At the end of loading, fix the location and port to be the same launch in every case. Only one binary path choice is available. Allow any procedure turning accessible side information into this flag, including a coherent one. Afterwards the gates are controlled by the flag and preserve it. Prohibit extra access to $b$, the outgoing marker or an external decision during circulation. These assumptions make an exact question possible.

Let $p_0,p_1$ be the prior probabilities and $\rho_0,\rho_1$ the states of **all** systems available for the choice, conditional on the setting. The payload cannot be used as undisclosed side information. If a protocol produces the correct choice with probability $P$, then at nominal phases

$$
\Pr(\text{inside at }H)=P+(1-P)S_H(4,5).
$$

To verify this for a coherent choice, decompose by the two orthogonal flag projectors. The final question of being inside commutes with both and the two timing sectors never mix. Cross terms have zero trace in that question. Even a coherent operation writing the flag pulls its two projectors back to a binary measurement on the initial accessible systems. For any effect $0\le E\le I$ for choosing zero, its success is $p_1+\mathrm{Tr}[E(p_0\rho_0-p_1\rho_1)]$. Diagonalizing the Hermitian difference shows the best choice is its positive eigenspace. Consequently

```math
\boxed{\sup S_\infty=\frac{1+\|p_0\rho_0-p_1\rho_1\|_1}{2}.}
```

This is the [binary state discrimination bound](https://arxiv.org/abs/0810.1970) applied to a dynamical residence event. For classical records $i$ it reduces to $`\sum_i\max\{\Pr(0,i),\Pr(1,i)\}`$. A weak cue whose two pure states have overlap $\cos\eta$ for $0\le\eta\le\pi/2$ gives $(1+\sin\eta)/2$ for equal priors. Dependence on the physical cue is continuous. A guaranteed permanent residence for both alternatives requires perfectly distinguishable information at the choice interface. For a balanced blind choice the average is $1/2$, and fair randomization attains the same worst-case value. A reliable prior alone may suffice for a lower target.

At tick 100, a 95% residence target at nominal phases requires $P\ge(0.95-S_{100})/(1-S_{100})$, about 0.94845. For fair challenges the mutual information between the setting and the binary choice is at least $1-h_2(1-P)$ bits. Indeed the setting can be recovered from the choice and its error bit, so the conditional entropy is at most the entropy of that error. In the quantum case this last inequality describes the classical choice statistics, without asserting a classical state before the readout.

## 4. Change one relation at a time

Keep both settings equally likely. The intervention takes place after loading, before the branch where the flag changes travel time. A flip exchanges the labels. A swap exchanges the flag with an independent fair side bit, leaving the old flag on an inaccessible spectator wire. The spectator can accompany the particle without participating in any subsequent response. This preserves global information and the local marginal distribution of the active flag. It removes the correlation accessible to the response. A rescue inverts the flag and also reverses which value invokes the wait. The wrong-action control changes the latter alone.

| Treatment | Tick 3 | Tick 4 | Tick 24 | Tick 100 | Infinite line, late |
|---|---:|---:|---:|---:|---:|
| Intact | 1 | 1 | 1 | 1 | 1 |
| Flip the record | 1 | 0.75 | 0.239990 | 0.030048 | 0 |
| Exchange with independent fair bit | 1 | 0.875 | 0.619995 | 0.515024 | 0.5 |
| Swap and restore before use | 1 | 1 | 1 | 1 | 1 |
| Correct record, reversed wait | 1 | 0.75 | 0.239990 | 0.030048 | 0 |
| Flipped record, reversed wait | 1 | 1 | 1 | 1 | 1 |

[The closed-ring simulation](../../collection/The-Ninth-Tick/carrier.py) uses independent finite bus and marker rings, the spare delay slots, a side bit and a complex payload. It checks all 24 treatment, setting and side-bit combinations through tick 100 against a separate rational recurrence. The command line has 118 slots and the bus 108 outside slots. Both are longer than the post-loading horizon. Changing the response can be implemented using a static selector fixed before the run. The intervention tests compare different preparations and selectors of the same gate family. They are hypothetical comparisons. None is an observation from a device.

The ideal permanent result is fragile. For a **fixed** phase error on either arm no larger than 0.02 radians, correct choices guarantee over 99% at tick 100, while an uninformed choice under a balanced challenge has average below 60.11%. These guarantees use the matched and mismatched bounds of [Lifetime §4](Lifetime.md). Repeated loss of coherence needs a separate calculation. A different preparation or geometry can make the record unnecessary. For example the equal-phase criterion fails to distinguish choices if both path lengths are wired equal independently of the flag.

## 5. Costs of autonomy

A deterministic update may alternate which branch it uses because a control pulse physically moves. The control cannot be silently removed from the theory.

* The model uses one prepared marker and one carrier, their relative timing, an initial flag value, two five-slot storage lines, the static setting, an incoming and outgoing path, and coherent phase control. The swap experiment uses one additional bit. Written information about $b$ remains at its source and in the passing signal. A fully accessible outgoing record could replace the flag.
* On a fixed finite device the loading requires an available input state. The invariant confined sector of a fixed unitary cannot spontaneously gain norm from its orthogonal complement. More generally simultaneous approximation of its finitely many eigenphases gives a sequence of positive times tending to infinity along which the whole finite unitary approaches identity. To see this, partition the phase torus into fine boxes and take differences of powers falling in the same box. If these return times stay bounded along finer partitions, some positive power is exactly identity and its multiples suffice. Any observable with a late limit must therefore have that initial value and, by translating the start, be constant. Infinite escape and a one-time permanent environmental change are inappropriate assumptions for a fixed closed finite ring.
* Excitation number and marker number are conserved. A bookkeeping Hamiltonian assigning fixed energies to each excitation and each present marker and degenerate energies to all internal states commutes with the update. Its change is zero. It does not supply the Hamiltonian generating the tick, a cost of phase control, a temperature, dissipation or a free supply of blank preparations. [Resource](Resource.md) treats the extra demands of repeated use.

The result proves **conditional causal necessity**. It does not show that the universe must construct this junction, that it must supply the matching encounter, or that all persistent structures need a record. The wave and gravity branch uses the same idea of controlled waiting in a different geometry. Keeping these instantiations distinct matters when asking what a common law would still have to explain.

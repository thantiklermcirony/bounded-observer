[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R137/Flight/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# The same reactions can move at different speeds

**Daniel John Murray · R137 · A local quantum test of energy transport**

[Machine](../../../../papers/signal-2026-12-25/Inside-R137/Flight/check.py) · [Results](../../../../papers/signal-2026-12-25/Inside-R137/Flight/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R137/Flight/Flight.lean) · [Reports](../../../../papers/signal-2026-12-25/Inside-R137/Flight/Flight-log.txt) · [Reaction mechanics](../Law/README.md)

Reaction counts alone give no travel time. Here are two reversible machines with exactly the same local reactions, transition probabilities and additive records. They differ in one measurable consequence. This models a possible test, with no experimental data.

## 1. A finite instrument

Use three outer parents $A_-,A_0,A_+$, their six daughter modes and both possible centres $H,U$ between each neighbouring pair. **Thirteen labels, fifteen different binary reactions.** The code first solves their linear incidence equations. It finds two free scalar readings. Assign energy 2 to each central daughter and opposite signed values $+2,-2$ to them. The remaining energy and signed records are fixed.

At each site of a ring of 97 positions, each label is empty or occupied once. A collision mixes the single-parent state with all its allowed two-daughter alternatives when no other label is present at that site. The seven blocks are disjoint. Use the same rule on each block of size $n$,

$$
V=I+(i-1)|u\rangle\langle u|,\qquad u=(1,\ldots,1)/\sqrt n .
$$

The uniform state picks up phase $i$. Orthogonal states are unchanged. Every block entry is nonzero. All other occupancy subsets retain their state. Thus an additive diagonal observable commutes with this site unitary exactly when its values agree on each parent and its daughter pairs. This is precisely the incidence calculation. It concerns additive diagonal observables, with no claim about all quantum symmetries.

After the collision, shift each label's occupancy register by its specified integer displacement. This is a permutation. The range of a full tick is at most 15 sites. One can split a shift into nearest-neighbour propagation steps with an external schedule. Both models have spatial translation symmetry and reflection. The conserved quantity named $E$ is an additive label on basis states. The construction does **not** derive it as the generator of time translations. In particular the labels mix and can decay. The listed velocities refer to the streaming part of one tick.

* **First machine.** Set the shift in sites to $15P/E$. It is integral on the admitted states.
* **Second machine.** Change only the shifts of $A_\pm$ from $\pm9$ to $\pm6$.

Launch the upper positive centre $H_+$ at position 40. No packet crosses the ring seam on this step. For a position measurement, weight each outgoing particle by its measured energy and divide by their total. The displacement of this centre is

| Output | Probability | First machine | Second machine |
|---|---:|---:|---:|
| $H_+$ | 5/8 | 5 | 5 |
| $R_++L_0$ | 1/8 | 5 | 5 |
| $A_0+R_0$ | 1/8 | 5 | 5 |
| $A_++L_+$ | 1/8 | 5 | 5/2 |
| **Mean** | | **5** | **75/16** |

The two predictions differ by **5/16 of a site per trial on average**. Evolving a ring position through wraparound would require an unwrapped current. This is a single-step calculation on a common local chart.

## 2. Averages suffice under a testable condition

Suppose the instrument has a complete finite unitary collision block. For input $a$ put $j_a=\sum E_s v_s$ over its active particles and $p_{ab}=|V_{ba}|^2$. The matrix is doubly stochastic. Compare the mean advance after collision with the advance if the input streamed freely. Total energy stays fixed on the block. Their difference in current units is, up to sign,

$$
e_a=j_a-\sum_b p_{ab}j_b.
$$

Expanding a square gives

$$
\sum_{a,b} p_{ab}(j_a-j_b)^2=2\sum_a j_a e_a .
$$

Thus **zero change on average for every prepared input** forces equal currents on every nonzero transition. Conversely equality on every transition gives the mean test. See **Flight.moment** and **Flight.microscopic**. A single equilibrium average over all inputs would always vanish by column sums. It could miss every problem in the second machine. Loss into omitted channels, nonuniform energy within the block or unobserved support currents would invalidate the inference.

A finite error version for a block of size $n$ follows from a cut. If $|e_a|\le\epsilon$ and $j_a>j_b$, split states into $H$ with current at least $j_a$ and the rest $L$. Sum $e$ over $H$. Using column sums gives the incoming current from $L$ to $H$ weighted by the destination reading minus the outgoing current to $L$ weighted by its destination reading. The two crossing probability totals agree. Subtract $j_a$ from every destination reading. Both terms now contribute nonnegatively and one contributes $p_{ab}(j_a-j_b)$. Also $\sum e=0$, so

$$
p_{ab}|j_a-j_b|\le \lfloor n/2\rfloor\epsilon.
$$

For the other ordering reverse the sign of the readings. Rare channels require higher precision. The script tests these bounds on both machines.

## 3. Consequences for motion and clocks

An energy current passing this test is another additive record. If the two central daughters stream in opposite directions with equal speed $c$, their current readings are $+c E$ and $-c E$. The [two-dimensional solution space](../Rank/README.md) now gives $j=cP$ on every connected state, hence $v=cP/E$. **Flight.motion** gives the local equation in units $c=1$. The upper centre's measured speed is also the secant $(E_C-E_A)/(P_C-P_A)$ of the two outer levels in these units. This connects two different measurements. The extra hypothesis is substantial. Compare [Boyer's discussion of the relativistic centre-of-energy law](https://arxiv.org/abs/physics/0501134).

If the two centre levels coexist and can be coherently compared, they have the same ratio $P/E$ because $H=2U$. **Assume additionally** that the measured energy and momentum differences generate the relative phase $`(e\,t-p\,x)/\hbar`$ in these units. Along their common motion the phase rate multiplied by $\hbar$ is

$$
e-vp=(e^2-p^2)/e=m^2/e,
$$

where $m$ is the invariant gap. The rate relative to the rest rate is $m/e$ (**Flight.clock**). The example gives $e=3,p=1$ and a rate of $8/3$ in action units. This part is a conditional phase calculation. The two machines have no implemented free phase clock of this kind. If a balancing reference cancels the energy and momentum differences of the whole state, the total phase difference can vanish. An independent reference and interference protocol must be specified before treating the calculation as a clock measurement.

The central unresolved physics is why the complete dynamics would preserve energy drift or generate the required phases. Even a successful free dispersion can fail on conversion, as the [independent interacting walk](../Local/README.md) illustrates.

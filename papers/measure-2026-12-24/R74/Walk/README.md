# A wave, a record and an autonomous moving clock

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Directed gates](../Wire/README.md) · [Exact source](../Sharp/README.md) · [Readout](../Experiment/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Walk.lean) · [Compiler](Lean-log.txt)

Two packets arrive at a cell. They can advance together, or the entire exchange can be undone. Which cells should advance next? Here a single fixed Hamiltonian moves a boundary through the circuit. Every permitted position of that boundary carries the correct field and measurement state for all events below it.

A localized start leads to the complete output in a calculable time, without an external sequence of gates. Each local timing contribution has constant expectation. **Demanding an exact, fluctuation-free source changes which states are possible.** [Sharp](../Sharp/README.md) analyzes the same generator with this additional condition.

## 1. Embed the receiving triangle

In [R73](../../R73/Record/README.md), take the 64 positions of the periodic lattice, with base height $b_i=i\bmod2$ and target height $c_i=\max(b_i,18-|i|)$ on centered representatives. These cuts surround exactly the 153 diamonds needed for the report at tick 18, position 0. The first write is centered at tick 9, position 8. The rest of the ring remains on its original zigzag. A cut is the boundary between completed and pending operations. Every active step replaces a valley by a peak.

Use a clock with $2m$ slopes, $18\le m\le96$, with $m$ slopes of each sign. End heights at positions $\pm m$ equal $m-18$. Down steps followed by up steps give initial height $|i|-18$ and the reverse ordering gives $2m-18-|i|$. The letter $x$ denotes a complete string. Write $h_i(x)$ for its height. Store edge slopes and endpoint heights locally, with neighboring endpoints required to agree. The redundant heights can instead be inferred from the string. Keeping their local copies lets a gate read a height without accessing a distant prefix. There are $D=\binom{2m}{m}$ allowed clock configurations.

For $|i|\le18$ the actual data boundary is

$$
d_i(x)=\min(c_i,\max(b_i,h_i(x))).
$$

All other data sites stay at base height. The maximum and minimum preserve the unit Lipschitz bound, and parity forces every adjacent difference to have absolute value one. Initially this is exactly the input cut, at the opposite extreme it is the output cut. At an exchange of down-up into up-down only one $h_i$ changes, by two. If the clamped value changes it rises by two as well, and both adjacent clamped values equal the middle level. That is a legal [wire operation](../Wire/README.md). If it stays fixed the data gate is identity. The extra timing operations represent genuine resources. They do not add physical propagation cells to the tested model.

The chain is open. Place consecutive clock slots on consecutive ring edges, wrapping if necessary with distinct local registers. At most three slots are needed per edge per clock. The clocks have pinned ends with no exchange between their last and first bits. At a bond $j$ the center is $i=j-m$ with slope indices $j,j+1$ numbered from 1. The gate can read their endpoint labels and both data edges. Only the central turn of the folded chain advances data. Slots outside the physical triangle perform timing moves only.

## 2. Lift the entire circuit into one generator

For each $x$ apply all data operations below its clamped cut in any allowed order to obtain $U_x$. Any two orders are related by exchanging adjacent incomparable operations. To see this, bubble the first operation of one order to the front of the other, then continue on the remainder. The exchanged operations have disjoint live wires, so the result agrees. Use consistent finite unitary extensions for a finite launch set as in [Wire](../Wire/README.md). A continuous family of real labels carries the representation caveat in [R73](../../R73/Record/Gate.md).

Write $X_j$ for the clock exchange, zero on identical slopes. The operator
$$
W=\sum_x |x\rangle\langle x|\otimes U_x,\qquad
\widetilde X_j=W(X_j\otimes I)W^\dagger
$$
executes only the local operation at that exchange, since $U_{x'}U_x^\dagger$ is its gate or inverse. This includes both angle readers, the carrier conversion, the [differential meter](../Meter/README.md) and the final lookup. $W$ simplifies the proof. It does not appear as a preparatory operation required for the moving clock. On consistent heights the local update of the heights and gates agrees with this expression. Local terms can be set to zero on unrecognized two-slot inputs, retaining their norm bound.

Take $g_j=\gamma\sqrt{j(2m-j)}$. Relabel ring edges so the slot immediately to the left of bond $j$ is $s=j\bmod64$. The model assigns that slot the entire local hopping term, with support on the two incident slots. Set $Y_s=\sum_{j\equiv s}g_j X_j$ and denote its dressed version by $\widetilde Y_s$. A second timing reference has bare generator with the opposite sign. The total timing Hamiltonian, omitting identity factors, is
$$
H=\sum_s \big[(B/4)I+\widetilde Y_s+(B/4)I-Y_s^T\big],
\qquad B=1/1024,\qquad 0<\gamma\le B/(12m).
$$

Each of the two bracketed contributions per slot is positive semidefinite, since $`\|Y_s\|\le 3\gamma m`$. The reference has a reflected spectrum about a positive offset. The other half of $B$ is reserved for the meter or an inert equivalent on ordinary wires. The field, clock and extra record costs of R73 remain separate diagonal terms in the gravitational constraints. $H$ generates the processing of those data. It is **not** identified with a canonical Hamiltonian for the Einstein and matter fields.

We make an explicit coupling assumption. Assign the controller contribution to the gravitational link in the same units as the generator, using $\hbar=1$. One choice uses the expectation of each term, another uses an operator constraint on the joint state. The spatial grouping and the choice of rest offset have physical consequences. The norm of the programmed exchange is bounded even when the gate varies rapidly with the data. Implementing that dependence is a further demand on a microscopic theory.

## 3. Transfer, proved directly

The clock construction uses established ideas from [local circuit clocks](https://arxiv.org/abs/1311.6101), [string motion on a circuit grid](https://arxiv.org/abs/1409.7745) and [engineered perfect state transfer](https://arxiv.org/abs/quant-ph/0309131). Here is a self-contained proof for this cut space including all slopes at once.

Drop the offsets, reference and dressing for the calculation. Write $U$ for the sum of the raising exchanges weighted by $g_j/\gamma$, and $V=U^\dagger$. A raising exchange moves a one to the left. The rank $k$ counts the displacement of the ones from the starting positions $m+1,\ldots,2m$. Thus $0\le k\le M=m^2$, and only the final configuration has rank $M$. In $[V,U]$ different exchange positions commute or have both cross products zero. With $n_j$ the occupation, the diagonal part is
$$
\sum_j j(2m-j)(n_{j+1}-n_j)
=\sum_{j=1}^{2m}(2j-2m-1)n_j=M-2k.
$$

On the initial word $|0\rangle$ we have $V|0\rangle=0$. Induction gives $VU^k|0\rangle=k(M-k+1)U^{k-1}|0\rangle$. The squared norms therefore grow by that factor and are positive through rank $M$. Normalizing these vectors gives $|k\rangle$, with upward matrix element $\sqrt{(k+1)(M-k)}$. In time $\theta=\gamma\tau$ the amplitudes are exactly

```math
a_k(\theta)=(-i)^k\sqrt{\binom Mk}\,(\sin\theta)^k(\cos\theta)^{M-k}.
```

Indeed differentiating the two powers, the resulting coefficients after factoring out $a_k$ are $k\cot\theta$ and $-(M-k)\tan\theta$. The two neighboring amplitudes give precisely these terms in the Schrödinger equation. Continuity includes both endpoints. The unique top word is reached with unit probability at $T=\pi/(2\gamma)$. Dressing restores the data operations. The reference started at its own initial word moves with conjugated amplitudes.

At a timing error $\Delta\tau$ the first clock's final-word probability is $\cos^{2M}(\gamma\Delta\tau)$, with failure at most $M(\gamma\Delta\tau)^2$. The local report may already be available before that extremum. The dynamics reverses after it, so there is no claim that every later instant retains the result.

## 4. Mean cost, exact cost and a speed limit for this family

In undressed coordinates each rank has phase $(-i)^k$ times a real vector up to a common phase. Each $X_j$ links consecutive ranks, so the real part of each cross term vanishes. Thus $\langle\widetilde Y_s\rangle=\langle Y_s^T\rangle=0$ for every slot throughout this run. The prescribed expectation-value coupling pays exactly $B$ including the meter base. The data on each cut obey the old edge equations. Conditioning on an individual height **measurement** and then evolving again would be a different experiment.

At the initial product state only the central exchange is enabled on either clock. The two output vectors are orthogonal, so the total standard deviation is $`\Delta H=\sqrt2\,m\gamma`$. The variance stays constant. The same nonzero fluctuation already occurs in the central slot at launch. Even with an arbitrary independent reference initially uncorrelated with a localized first clock, the first clock alone contributes variance $m^2\gamma^2$. No shift of the energy zero eliminates it.

In particular this run fails the stronger operator source condition. For the two-clock product start
$$
T\Delta H=\pi m/\sqrt2,\qquad TB\ge6\pi m .
$$
The latter inequality uses our sufficient rate cap. It is not an optimal speed limit over all devices. In normalized units at $m=96$ and the rate cap the duration is about 1,852,987. There is no conversion here to seconds. A [different initial state](../Sharp/README.md) attains the stronger condition for this same generator, with a different meaning of the clock reading.

## 5. Verification

[Direct checks](check.py) evolve complete small clocks and a 1,280-dimensional system with noncommuting two-qubit operations. Uniform weights fail the specified transfer time. At the experiment sizes the numerical check evolves the one-particle chain and evaluates a filled-block determinant. This works because taking the exterior power of one-particle evolution gives the sum of one-body generators. A hop onto an occupied slot vanishes and adjacent hops across no other particle have positive sign in the ordered wedge basis. The rank proof above works without this representation.

[Lean](Walk.lean) checks the telescoping coefficients, ladder recurrence, amplitude relation, positivity budget, timing tolerance and speed product algebra. The operator reduction and differential equation are written arguments. The causal statement refers to data operations for a given cut. No strict propagation speed in the continuous processing parameter $\tau$ is inferred.

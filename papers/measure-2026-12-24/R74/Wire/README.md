# Which side of a measurement can send information?

**R74 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [R73 record](../../R73/Record/README.md) · [Original gate](../../R73/Record/Gate.md) · [Replay](check.py) · [Results](results.txt) · [Lean](Wire.lean) · [Compiler](Lean-log.txt)

Suppose an instrument reads a gravitational scale. The scale label stays unchanged. Can the instrument nevertheless send information back to the scale? If the label can be in a quantum superposition, **yes**. The phase can change even when the label never changes. On two scale values from the previous experiment, a hypothetical independent control port would allow reverse distinguishability of **0.98888** on a scale from zero to one.

There is a local solution for the R73 experiment. Send two separate packets to each meeting and do the quantum operation where they meet. Each packet carries its own copies of the endpoint labels needed at that meeting. The two copies of a common vertex form a joint quantum encoding. Only the pair retains the coherence between different labels.

**Result.** In this encoding a collision has two incoming and two outgoing wires. Its full quantum channel obeys the directed causal graph, including for observations of phase, entanglement with an external system and arbitrary operations on wires outside the past. On the allowed configurations it propagates the clock, the wave, the two scale constraints and the record. Any legal order of the collisions gives the same map between the same cuts. A clock that chooses which cut is reached needs a separate argument.

## 1. Try to send a signal backwards

Consider the tempting assignment of one reusable control register to one location and a meter to another. In a two-label sector let the operation be

$$
W=\sum_{b=0}^1 |b\rangle\langle b|\otimes V_b .
$$

The control probabilities stay fixed. Its off-diagonal matrix unit pulls back to

$$
W^\dagger(|0\rangle\langle1|\otimes I)W
=|0\rangle\langle1|\otimes V_0^\dagger V_1 .
$$

For the control output to be independent of all meter inputs this must act as identity on the meter up to a scalar. Equivalently $V_1=zV_0$ with $|z|=1$. These two meter operations have identical observable consequences on each classical label. A useful controlled measurement has to fail that independence test if the control is returned intact as an independent quantum port.

Use the [R73 Fourier meter](../../R73/Record/Gate.md), $`V_b=Q\,\mathrm{diag}(\exp(-2\pi i l x_b/P))A`$, with $P=0.0005$ for log-scale contrast. The R73 write can encode $f=0$ or $f=1/8$ by its two word indices $0$ and $32768$. The same wave is present in both branches. Their scale difference at the later location is

$$
\Delta=x_1-x_0=d(1-c)/8+\frac d{128}(dc^2/e-1),\qquad
d=2/147,\quad e=2/161,\quad
c=\prod_{n=10}^{16}\frac{128+2n}{129+2n}.
$$

Prepare the independent control in $(|0\rangle+|1\rangle)/\sqrt2$. Choosing meter input $A^\dagger|l\rangle$ gives the control a relative phase $-2\pi l\Delta/P$. The choices $l=0$ and $l=3$ therefore give control states at trace distance

$$
D=|\sin(3\pi\Delta/P)|\simeq0.98888214 .
$$

The [replay](results.txt) checks $0.150<\Delta/P<0.152$ by rational arithmetic. These numbers also rule out a close approximation by a channel with no reverse influence on this port. If each of the two control outputs were within trace distance $\epsilon$ of the same state then $2\epsilon\ge D$.

This is a test of the proposed **port assignment**. The R73 apparatus starts the meter in a specified state. The two control branches also have different clock and carrier labels elsewhere. Those premises do not supply an independently accessible coherent control at a distant point. The test excludes treating an unchanged control label as a proof of one-way causality.

## 2. Give each collision its own two inputs

Write $S=(n-1,i)$, $L=(n,i-1)$, $R=(n,i+1)$, $N=(n+1,i)$ on the 64-site ring. The meeting is the **cell center** $(n,i)$. A wire crosses a field edge at its midpoint. The direction of transport is between cell centers, transverse to the edge whose labels it carries.

| Wire | Comes from center | Input edge | Output edge | Goes to center |
|---|---|---|---|---|
| Plus | $(n-1,i-1)$ | $SL$ | $RN$ | $(n+1,i+1)$ |
| Minus | $(n-1,i+1)$ | $SR$ | $LN$ | $(n+1,i-1)$ |

The two incoming edges meet at their lower endpoint $S$. The two outgoing edges meet at their upper endpoint $N$. An individual wire is a physical tensor factor with an orthogonal label

$$
|n,X,Y,p\rangle,\qquad X,Y=(U,T,F),\qquad
d_n=\frac{2}{127+2n}.
$$

Here $n$ means that the edge runs from row $n-1$ to row $n$. The payload $p$ contains the carrier charge $f$, travelling tags and the designated neutral storage. The extra cost of an occupied carrier is fixed at $E(f)=d_{10}(f-f^2/2)$ throughout its trip. The wave position $U$, material clock $T$ and log scale $F$ have the [earlier definitions](../../R73/Record/README.md).

Use the tensor product over all edges crossing the current cut. Each vertex on the cut appears at two endpoints on two separate wires. The allowed basis has matching duplicates at every vertex. In addition every occupied edge obeys

$$
F_Y-F_X=\frac{(T_Y-T_X)^2+r_0^2 X_q(\ell(U_X,U_Y))}{2d_n}+B+E(f),
\qquad B=1/1024,\quad r_0=1/4096 .
$$

Here $X_q$ is the [squared chord](../../R73/Diamond/README.md). The two occurrences of a vertex are two descriptions of the same data. The edge cost is counted once per wire. Granting enough internal states at the given base cost is an apparatus assumption.

**Where is the phase?** For a shared label the encoding is $D|a\rangle=|a,a\rangle$. If $a\ne b$, then $\langle a,a|M\otimes I|b,b\rangle=0$ and the same holds on the second wire. The joint matrix element of $M\otimes M$ is $M_{ab}^2$. The state $\sum_a c_a|a,a\rangle$ retains the phase information jointly. Neither wire alone carries the coherence of an isolated qudit with amplitudes $c_a$. More correlations can occur because neighboring labels must also satisfy the edge equations. A general logical change of a vertex requires access to both copies and must respect any other constraints.

### How to prepare the first cut

In the R73 launch the row-zero triple is a known constant $X_0$. At each preparation center $(0,i)$ with $i$ odd the two outgoing wires have the same row-one label $Y_i$ and the same lower triple $X_0$. The two required prices agree since both predecessors are equal. Given the local wave label and the common first clock increment, $F_{Y_i}$ follows from the edge equation.

Prepare this **local** pair coherently. For a finite label table a permutation can take $|a,0\rangle$ to $|a,a\rangle$ by modular addition. Reversibly fill the two headers from that label and the known constants, using the first label itself as part of the first header. Clear scratch registers by reversing their lookup using a retained header. Equivalently map an orthonormal launch basis directly to the corresponding pairs. No third copy of $a$ stays behind. On this family the two initial step charges are one and the signed scale difference is zero. This prepares the code. It does not describe a dynamical origin of the launch.

Set the tags to arrive at centers $(1,0)$ and $(1,-16)$ on plus wires and $(1,16)$ on a minus wire. These initial placements select the two later meetings. A fixed speed may be calibrated across the ring in advance. A **coherent superposition of common speeds** requires earlier distribution of that correlated state. Independent preparations cannot create it from local blanks in one step.

## 3. A reversible collision on the full pair of wires

Choose a finite horizon and a finite list of launches at fixed field law. Include all branches needed through that horizon, whole participating word blocks and the neutral memory states. A single finite alphabet containing these labels can be used on every wire. Distinct numerical values are stored as distinct orthogonal labels. The alphabet can be very large. There is no claim that a fixed finite memory stores the continuum exactly.

The collision consumes two complete packets. It leaves the two side triples unchanged in the outgoing packets, uses their other copies nowhere and passes each tag along its stream.

1. **Free evolution.** Compute $U_N$ by the short-branch diamond rule. With $\rho=d_{n+1}/d_n$ use $T_N=(1+\rho)(T_L+T_R)/2-\rho T_S$. The two prices agree on $F_N$. For given $L,R$, the [inverse midpoint rule](../../R73/Diamond/README.md) recovers $U_S$. The clock equation recovers $T_S$, then either price recovers $F_S$. Both payloads are available. This basis map is injective on its allowed domain.
2. **First meeting at $(9,8)$.** Fix $L,R$, with $T_L=T_R$, and fix the incoming wave. For $J=65536$ let $f_j=j/(4J)$. The two incoming words agree, $T_S(j)=T_L-d_9(1-f_j)$ and the prices determine $F_S(j)$. Apply the [complete unitary on this block](../../R73/Record/Gate.md). It sends the input pair for $j$ to a superposition of output pairs for $k$, each with $T_N(k)=T_L+d_{10}(1-f_k)$. Their common clock and carrier cost is $d_{10}/2$ on each edge, so $F_N$ is independent of $k$. The old cost is $d_9/2+(d_{10}-d_9)(f_j-f_j^2/2)$. An old clock or scale copy that stayed behind would leak $j$. Both occurrences of the old bottom are consumed in this one collision.
3. **Second meeting at $(17,0)$.** Use the two scale increments and $U_S$ from these input packets. The contrast is $(F_R-F_S)-(F_L-F_S)=F_R-F_L$. The readout operation has no pointer argument. It writes neutral bins and the reversible label computation retains both bins. Ordinary propagation still carries the original pointer. The output pair leaves the result available by row 18. The [previous error bound](../../R73/Record/Gate.md) applies to the same ideal launch and measurement law because the encoding intertwines those complete updates.

The two side labels stay matched with their outside copies. The two new occurrences of $N$ match one another on every basis branch. All other edges remain as they were. This proves preservation of the constraints on an arbitrary legal cut, including superpositions. In the first meeting the free permutation identifies the full input and output word blocks before replacing that permutation by the mixing matrix. Distinct blocks have orthogonal images, since the outgoing pair recovers the side triples, the wave control by inversion, and all preserved tags. The second meeting is a controlled unitary on retained data with the invertible free propagation. No outside value is needed to choose a column.

### Complete the matrix without breaking its charges

For each directed packet define the diagonal values

$$
\chi=\frac{T_Y-T_X}{d_n}+f,\qquad
g=F_Y-F_X,\qquad
\mathcal J=\frac{U_X\wedge U_Y}{2d_n}
$$

using homogeneous wave coordinates for the last expression. On a pair, use the joint sectors

$$
C=\chi_++\chi_-,\qquad P=g_+-g_-,\qquad
I=\mathcal J_++\mathcal J_- .
$$

The free clock equation preserves $C$ and the write has charge one per edge on both sides. Conservation of $P$ follows from
$(F_L-F_S)-(F_R-F_S)=(F_N-F_R)-(F_N-F_L)$.
The wave rule preserves all three components of $I$ independently of the word. These are diagonal charges on a configuration basis. Their conservation leaves open the question of which operators generate a continuous quantum symmetry.

Restrict each finite single-wire alphabet to valid individual edges. The entire tensor product still includes mismatched neighbors. In every joint sector of the **same** pair space, the prescribed isometry has a domain and image of equal dimension. Map their orthogonal complements unitarily onto each other. One may refine the sectors by the tags that simply pass through. Distinct input rows have distinct output rows. Taking their direct sum before completion gives a single local matrix on the finite alphabet. If a table contains the same local input from several histories, count it once. The rule uses that packet alone.

This proves a full-space unitary with exact sector conservation. Its arbitrary completion need not advance the row of an illegal input, repair broken duplicates or propagate the intended geometry from such an input. The causal statement below covers that larger space as well. The dynamical claims about gravity apply on the code.

The [local action](../Action/README.md) supplies a branch interpretation of $\chi$ and $g$ as derivatives. The [comparison meter](../Meter/README.md) can occupy the marked neutral payload arriving on the plus wire at the second station. Its two allocated costs sum to a fixed part of $B$. The support proof only requires that both controls arrive before their joint operation, the cost remain within the sector, and all phases be retained, including any common phase depending on the geometry branch. The numerical witness in section 1 uses the original R73 linear phase law.

## 4. Why every quantum observation respects the directed graph

Group any layer's relevant input factors into one space and the unused ones into another. If necessary first add the other input of every collision touched by the chosen outputs. After a permutation of tensor factors, write the layer as $U\otimes V$. A general output operator on the relevant factors pulls back as

$$
(U\otimes V)^\dagger(A\otimes I)(U\otimes V)=(U^\dagger A U)\otimes I.
$$

There is no diagonality condition on $A$. Applying this identity backwards leaves support only on the incoming wires in the directed past. The argument is unchanged with an untouched reference system attached to $A$. An arbitrary trace-preserving intervention outside that past has Kraus operators $K_j$ with $\sum_jK_j^\dagger K_j=I$. Its dual therefore fixes $A\otimes I$. Thus even if the input is entangled, an outside intervention cannot change any unconditioned output statistics. Conditioning on a remote measurement result would be a different operation.

**The granularity matters.** This is a statement about packets and meetings on the dual graph. A single spatial lattice step separates neighboring centers one tick apart. Each collision consumes both inputs before either output is supplied. The construction grants no coherent, independently accessible port for a label at a primal vertex. It gives no instantaneous comparison of spacelike points.

### Cuts can advance in any legal order

A cut consists of the live wires between a predecessor-closed set of completed collisions and its complement. A collision can fire when both its input wires are present. Two available incomparable collisions have disjoint inputs and disjoint outputs, even when the logical diagrams show one shared endpoint. Acting in either order gives the same tensor product up to canonical wire ordering. This is an equality of amplitudes, including phases.

Any two linear orders of the same finite predecessor-closed set are connected by such swaps. Move the first event of the desired order leftward in the other list. Nothing it passes can be its predecessor, since it comes first in the desired order. Nothing it passes can be its successor, since the other list was legal. Remove that first event and repeat. This proves equality of the complete maps for every legal order. It also fixes the relative phase around each square of the cut graph.

### Interface to an autonomous clock on cuts

Let $W_c$ be the map of the initial wire space to cut $c$, with any fixed full local completions as above. There are equally many live wires at each cut. If $e:c\to c'$ advances one collision, the identity just proved gives $U_e W_c=W_{c'}$. The corresponding backwards hop is its adjoint. For a direct sum of cut spaces the change of basis $\bigoplus_c W_c$ therefore conjugates a hop $a_e U_e$ to $a_e I$. If all coefficients and any diagonal cut potentials are scalar in the wire variables, the conjugated Hamiltonian is a clock graph operator tensored with the identity on the initial data.

In that case a state starting at a single initial cut evolves to $\sum_c b_c|c\rangle W_c|\psi\rangle$ with amplitudes independent of the input data. The distribution of a measured cut cannot reveal a remote data choice. At any particular reached cut the conditional wire channel is the directed channel above. A measurement coherent **between** different cuts need not obey a single cut's support statement. Nor does the proof supply a sharp external time of arrival for a continuously evolving Hamiltonian. Data-dependent hopping, extra clocks, or physical costs of carrying the enlarged packets must be examined in the corresponding model.

## 5. Independent checks and limitations

[Run the script](check.py) with Python and NumPy. The [stored results](results.txt) cover four checks.

- **A complete ring.** Choose $q=0$, $v=6$ and the first turn $2\arctan(1/128)$, so the Cartesian sine and cosine are rational and the amplitude lies inside the launch band. Use exact fractions for the planar wave, clock, pointer price and scale. At every one of 544 collisions, check both prices, charge, signed scale and three currents. After each replacement check the two endpoint copies at every vertex of the cut. For $j=0,32768,65535$ compare the whole final wire set in row order and a seeded asynchronous order. The scale difference also agrees exactly with the R73 transfer formula.
- **A coherent record.** Use 16 words to exercise an entire input block. There are 16 distinct old scales and one new scale. Check a reversible swap between its old and new subspaces, acting as identity off those subspaces. One inverse-prepared input gives a designated output with probability one. If a hidden copy of the old word is left behind, that probability falls to about 0.077616. Then propagate all 16 possible outputs in two orders each and append the two local meters. The resulting $4096\times16$ map has Gram matrix within $2\times10^{-13}$ of identity entrywise. The small register tests coherence. The full-size accuracy estimate uses the analytic Fourier bound.
- **A prohibited port assignment.** The first calculation gives the explicit reverse-influence witness for an independently accessible control.
- **A test that can fail.** On a smaller ring of four meetings per layer with two incoming qubits each, compose two layers of general unitary matrices with directed routing. Pull back all 16 matrix units of a selected output pair. Each acts as identity on the initial pair outside its past, with entrywise residual below $10^{-13}$. A deliberately inserted swap of the home and outside input pairs produces residual above $0.01$.

The [16 Lean statements](Wire.lean) check tensor commutation, unrestricted operator pullback, outside-channel invariance, the duplicate-label matrix elements, the independent-control criterion, the reversible hop square and charge algebra. [Compiler output](Lean-log.txt) lists their axioms. The finite completion, legal order argument and program interpretation are written proofs. The exact rational test is for the flat example. The general transfer of the encoding assumes the [R73 short-branch solution](../../R73/Diamond/README.md).

The result supplies a causal implementation of a specified finite register model. It does not derive the packet alphabet, the gravitational cost assigned to that alphabet, a microscopic interaction or a continuum quantum theory of geometry.

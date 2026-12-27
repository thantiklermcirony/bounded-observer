# A decision under a common clock and energy range

R291 · [Guide](README.md) · [General speed law](Width.md) · [Full Hamiltonians](apparatus.py) · [Output](apparatus.txt)

The question from R290 was whether a known reader saves time once the observer pays for it. At a particular deadline we can optimize the entire answer, including arrival failures. We will price the operations explicitly. Other choices of the physical interface need their own comparison.

## One problem, three resources

The unknown gate is identity or a rotation $R(-\chi)$ on two levels, fixed throughout, with $\chi=\pi/15$ (12°). The labels have equal prior probability. The additional reader toggles a bit on the ray $(c,s)=(\cos\chi,\sin\chi)$. It is the unitary $(I-Q)\otimes I+Q\otimes X$ for that ray projector $Q$ and bit flip $X$. Both alternatives have the same reader.

Begin with basis zeros. Allow permutations of whole basis words, stored computational measurement results and basis feedback. No initially prepared superposition, continuously variable extra gate, controlled bypass of the unknown, postselection or extra measurement basis is allowed.

- A **call** to the unknown device is one use in the abstract forward program. We distinguish this count from calls to the known reader.
- A **layer** carries one use of either device, with arbitrary basis permutations absorbed immediately before and after. The order and device type at each layer are fixed. The choice of wires can depend on earlier results. Count one layer even when the gate is applied to an unused wire. Nothing can inspect the hidden label directly.
- The **clock budget** is $\tau=BT/(2\hbar)$, using the same full spectral width ceiling $B$ and inspection deadline $T$. Its static implementation and output interface are specified below.

Conditioned on completion this is exactly the prescribed logical program. We require the same launch and clock response under the two labels. Only the completed output is available. A late flag has to count as a decision with a fair guess. Early layers are inaccessible. Changing these terms could change the answer.

## What an autonomous implementation means here

Take an ordinary scalar chain $K$ and replace the edge from layer $j-1$ to $j$ by its scalar coupling times the full layer unitary $G_j$. Put its adjoint on the reverse edge and leave each on-site scalar times identity. Write $V_j=G_j\cdots G_1$, with $V_0=I$. The block-diagonal basis change $\bigoplus_j V_j$ turns $K\otimes I$ into this Hamiltonian. All energies stay the same and every amplitude at layer $j$ is the scalar clock amplitude times the corresponding prefix state.

The motion needs no intermediate timing pulses. Every edge is a physical interaction in a hypothesized static Hamiltonian. It includes the adjoint on the reverse edge and simultaneous access to the couplings. This does **not** implement a time-independent device from access to a one-way black box alone. Counts are serial program depths in the specified hardware. Nor does the model charge a basis permutation by the number of elementary laboratory interactions it would require. Extra idle layers after the last gate and acceptance anywhere on that completed tail are allowed. Such acceptance is still bounded by the [distance theorem](Width.md).

For isolated inspection the common probability $F$ of completion gives actual success $1/2+F(S-1/2)$ if the completed circuit succeeds with probability $S$. Use the uniform energy ladder when $\tau=\pi L/2$. A time offset $\Delta\tau$ changes its arrival probability to $\cos^{2L}(\Delta\tau/L)$.

## The optimum at a clock budget of four pi

**The best equal-prior success at $\tau\le4\pi$ is 99.6988195815%, rounded.** It uses three bits for the logical program, a nine-position clock and the known reader first. The following cases cover arbitrary finite workspace and every fixed schedule in this model.

| Program | Best success or upper bound |
|---|---:|
| At most six unknown turns, any number of known reader layers | At most 97.553% |
| Seven turns alone | At most 99.454% |
| Eight turns alone | 99.4773055081% |
| One reader and seven turns | **99.6988195815%** |
| Any program with nine or more paid layers | Below 98.6098% |

For at most six unknowns, successive replacements of the uses in a purified circuit give real angular separation at most $6\chi$. The trace distance is at most $\sin(6\chi)$, giving success at most $(1+\sin(6\chi))/2$. With seven turns alone, identity follows a deterministic basis word. At least $\cos^2(7\chi)$ of the rotated probability follows that same record for each frozen seed. With eight alone, [the general first crossing proof](First.md) optimizes all possible basis pairings and measurement feedback.

For one reader and seven turns, after the reader the amplitudes on four words are $(s^2,c^2,-cs,cs)$. In each of the seven turns pair the large word with the small one, choosing the orientation to cancel the large word under rotation. Pair each of the other two with a separate blank word. Decide identity on the large word or either of those two, rotation otherwise. Put $C=\cos(7\chi),S=\sin(7\chi)$. The two errors are

$$
 s^4,\qquad (C c^2-S s^2)^2+2C^2c^2s^2 .
$$

The [optimality argument](seven.py) shows that an equally good decision has to sacrifice the small word while keeping the other three. The rotation must then concentrate more than 0.92 in amplitude on the small word. Angular constraints force the same pairing of the large and small words at every turn. Inserting the reader partway through breaks that alignment. Placing it last sends too much amplitude back to the large word. The script supplies the full proof, checks the numerical separations by rational bounds and exercises 6,720 three-bit configurations. The proof covers arbitrary finite workspace.

Finally the [degree-eight uniform certificate](cert.py) bounds the probability of reaching any completed record at distance nine or greater by a number strictly below $0.986^2$. This gives the last row even if every completed result is correct. The certificate uses exact integer bounds for a displayed trial polynomial, an exponential series remainder and a second-derivative interpolation bound across the gaps between samples. Any smaller time scales into the same spectral interval. Eight layers with the uniform ladder complete with certainty at $4\pi$. This proves both optimality and attainment.

The [simulation](apparatus.txt) evolves all amplitudes of sixteen static Hamiltonians at two times each. A reader angle error at most $\epsilon$ changes its unitary by at most $2\epsilon$ in operator norm. Each true rotation with angular error at most $\epsilon$ costs at most $\epsilon$. Thus in this construction the success can fall by at most $9\epsilon+(1-F)/2$. At $\epsilon=10^{-4}$ radians and $|\Delta\tau|\le0.01$, the resulting lower bound exceeds 99.608%. This compares a perturbed design to the nominal reference. It is not a universal robustness statement for adversarial timing, drift or state leakage.

## When the answer must be perfect

R290's [basis-only circuit](bare.py) uses twelve turns on three bits. Eleven cannot suffice in that laboratory. At $\tau=6\pi$ the twelve-layer implementation completes and succeeds with certainty.

Previously the eight-turn exact design required a herald announcing a usable preparation. The [new deterministic design](load.py) takes seven blank bits, fourteen known-reader layers and eight unknown turns. It prepares three coherent answers on one signal and uses their changes to select an effective number of turns by bit flips. Reversing the known operations makes the return amplitude a polynomial with the required zero. No intermediate result is discarded. At the same eight unknown calls, at least three known readers are required for a guaranteed exact decision from zeros, even with classical feedback. Fourteen is a constructive upper bound.

With equal layer prices the new design has length 22. It reaches exactly at $\tau=11\pi$. At the twelve-layer deadline $6\pi$, the [degree-21 certificate](cert.txt) bounds its arrival below 0.5476% for **any** clock obeying the width and distance premises. With fair guessing its success there is below 50.2738%. This is a timing limitation, despite its exact logical output.

The [combined call bound](cost.py) leaves a narrow gap for certainty with both kinds of device. A fixed word of device types needs eleven or twelve total calls. Only the pairs $(10,1),(9,2),(8,3)$ of unknown and known calls could succeed with eleven. With adaptive choice of device type the bound is ten to twelve, outside the fixed clock comparison. We have not established which of these possibilities is attained.

A useful next test compares a dynamically supplied local clock with this engineered program, charging for the physical interactions that implement the basis changes. [The cyclic clock result](Cycle.md) explains why repeatedly advancing every possible clock state can cost much more than carrying a single prepared record.

The static program uses the gate-weighted clock method discussed by [de Falco and Tamascelli](https://arxiv.org/abs/quant-ph/0504024) and [Kay](https://arxiv.org/abs/0903.4274). This gives a constructive setting for the comparison. The return law alone leaves the existence and price of those physical interactions open.

# Which later record gives back a lost phase?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Finite reversible model**

[Calculation](marker.py) · [Log](marker.txt) · [Limit for one stored qubit](One.md) · [Mixed inputs](Supply.md) · [Prior return test](Return.md)

A device can forget a qubit locally while its outputs, examined together, still cannot give that qubit back. In the model below a single retained partner of a later input can restore it exactly. Saving a partner at the wrong time gives no improvement. The device never learns which partners the observer kept.

## 1. A physical comparison

Use one memory qubit initially $I/2$, with zero Hamiltonian for its bare energy. A succession of carriers of gap $\Delta>0$ passes through it. At each call apply the same unitary

```math
 U=(I\otimes H)\,\mathrm{CZ},\qquad
 U|a\rangle|v\rangle=|a\rangle H Z^a|v\rangle ,
```

where $a=0,1$, $H$ is the Hadamard matrix and $Z$ the diagonal Pauli matrix. This unitary conserves the additive bare energy. One may choose a blockwise Hermitian logarithm for a fixed call duration. Supplying and collecting carriers on schedule remains a physical input to this model.

Call zero carries an unknown signal. Assess a decoder by entanglement fidelity, the probability of recovering the original Bell pair when the signal is half of a Bell pair. The other half is kept isolated for assessment and **cannot** be used to decode. Later carriers have product marginal $\tau^{\otimes n}$, where $\tau=\mathrm{diag}(1-p,p)$ with $p=1/(1+\exp(\beta\Delta))$ and $\beta\ge0$. The receiver retains all outgoing carriers. A selected later input can have a retained partner, prepared together in the fixed-energy state

```math
 |\phi_p\rangle=\sqrt{1-p}\,|0,1\rangle+\sqrt p\,|1,0\rangle .
```

Every unselected carrier is independent of the rest. The partner costs preparation and storage. It can be discarded without changing any input seen by the device. The final internal memory remains inaccessible. Allow any quantum operation on the accessible systems. All probabilities below are exact population values.

**Optimal recovery.** Let $k$ count selected calls among $2,4,6,\ldots$ only, with the signal labelled zero. Then
$$
 \boxed{F_{\rm opt}=\frac{1+\sqrt{1-(1-2p)^{2k}}}{2}.}
$$
Take the power to be one for $k=0$. Without partners the best fidelity is $1/2$ for every horizon. At $p=1/2$ a partner on call two suffices for fidelity one. At $p=0.1$ one useful partner gives $0.8$, two give approximately $0.8842$ and ten give approximately $0.9971$. Any number of odd partners alone gives $1/2$.

## 2. What the receiver actually sees

For the whole string $z=(z_0,\ldots,z_n)$, the conditional memory operator is
$$
 H^{n+1}(H^{-n}Z^{z_n}H^n)\cdots(H^{-1}Z^{z_1}H)Z^{z_0}
 =(-1)^{f(z)}H^{n+1}X^{o(z)}Z^{e(z)} .
$$
Here $e,o$ are even-index and odd-index bit parities and $f(z)$ sums $z_i z_j$ modulo two for even $i$, odd $j$ and $i>j$. Each crossing of $Z$ past $X$ contributes that sign. Since all outgoing carriers are available, the receiver can undo the known phase $(-1)^{f(z)}$ by diagonal two-qubit gates, each conserving energy. No measurement of the input bits is required.

Tracing out the initially mixed memory multiplies each matrix element $|z\rangle\langle z'|$ by the normalized trace of the product of one conditional operator with the adjoint of the other. After phase correction this is one for equal parities in both classes and zero otherwise, by Pauli orthogonality. Thus the channel is exactly the average of two independent fair phase flips, one on all even carriers together and one on all odd carriers together. The latter carries no information about the signal error. Under the stated independent preparations it factors out entirely.

Write $T$ for the useful later tape, $R$ for any retained record correlated only with that tape, $\Omega$ for their joint state and $J=Z^{\otimes |T|}\otimes I_R$. The signal is independent of $\Omega$. What remains is the channel
$$
 \rho\longmapsto\tfrac12\left[\rho\otimes\Omega+
 Z\rho Z\otimes J\Omega J\right]. \tag{1}
$$
Here $|T|$ counts carriers. This equation also applies to [records prepared jointly across the even tape](One.md), with odd inputs independent. The odd carriers can then be omitted after correction.

## 3. No coherent decoder improves on deciding the sign

Let a decoder act on the corrupted qubit and record (including $T$), with qubit output. For each fixed record state $\sigma$ it induces a qubit channel. Apply that channel to half a Bell pair and measure in the Bell basis indexed by Pauli errors. Its probabilities are positive linear functionals of $\sigma$ summing to $`\mathrm{tr}\,\sigma`$ on unnormalized inputs. They therefore define a four-outcome measurement on the record alone. For error $I$ or $Z$ before the decoder, the probability of final Bell agreement is exactly the corresponding outcome probability. This follows by transferring the input Pauli to the untouched Bell half by transposition. Thus the average fidelity is bounded by the best binary decision probability between $\Omega$ and $J\Omega J$. Conversely decide the sign then apply the corresponding Pauli. This realizes that probability.

For equal priors the optimizing effect projects onto the positive part of $\Omega-J\Omega J$, as follows by diagonalizing it. Let $P_\pm=(I\pm J)/2$ and $C=P_+\Omega P_-$. Then

```math
 F_{\rm opt}=\tfrac12+\tfrac14\|\Omega-J\Omega J\|_1
 =\tfrac12+\|C\|_1 .
```

The difference has off-diagonal blocks $2C,2C^\dagger$. For the independent selected partners the hypotheses are pure states on the marked pairs with overlap $(1-2p)^k$, tensored with identical unmarked states. Diagonalizing the difference on their two-dimensional span gives the formula in section 1. The measurement can be chosen to conserve total energy, since the two states being compared lie within the same total energy on each marked pair. This still assumes access to the requisite joint comparison.

For any other extension of the **same** thermal marginal on $k$ useful carriers, $C=P_+\sqrt{\Omega}\sqrt{\Omega}P_-$ has trace norm at most $\sqrt{\mathrm{tr}(P_+\Omega)\mathrm{tr}(P_-\Omega)}$ by the Hilbert–Schmidt product inequality. These two probabilities are $(1\pm(1-2p)^k)/2$. The independent pure partners attain this ceiling. The optimal value requires neither a classical readout of each carrier nor maximal entanglement at nonzero temperature bias.

## 4. Why local forgetting is insufficient

Send thermal carriers and discard each entire output. For the reduced memory the step is $\rho\mapsto H[(1-p)\rho+pZ\rho Z]H$. On Bloch coordinates two steps multiply $x,z$ by $1-2p$ and $y$ by $(1-2p)^2$. In particular for $p=1/2$ two steps remove every dependence of the reduced memory on its former state, including correlations with a spectator of that memory channel. This does not imply the ability to decode the signal from outgoing carriers alone. Lost information can be shared with inaccessible purifications.

One direct test uses only Pauli observables. Keep the partner on call two in the stated fixed-energy state. After correcting the known diagonal phase, measure the product of $X$ on outputs zero and two and $X$ on the partner. Its mean is $2\sqrt{p(1-p)}\langle X_{\rm in}\rangle$. The common random sign cancels. With just the odd partner present, the two possible signs leave exactly the same record, so all signal phase information disappears. A single-axis product measurement presupposes a phase reference. The optimal decision in section 3 can instead use an exchange within a fixed-energy subspace. Gate errors, losses and leakage of a preparation flag have not been included.

The surviving information is relational in this specific operational sense. These are predictions of a particular interaction. Different devices can mix at the same rate and present quite different records. This example assumes a register prepared in advance. Its physical preparation must be counted when interpreting persistent observation.

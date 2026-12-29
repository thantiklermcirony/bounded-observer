# An energy store that is also the observer's record

**Daniel John Murray · R393 · Mathematical draft and proposed test**

[Main theorem](Inside.md) · [Motivation](Challenge.md) · [Local precision law](Layers.md) · [Reader](Reader.md) · [Checks](pointer.py) · [Output](pointer.txt)

A phase comparison can mistake a large energy increase for a desired energy drop. Replace the phase display by a physical store that must actually fill. In this model the same object receives energy and records a binary fact about the source. A bound on the false signal holds at **every time**, with no assumed upper frequency of the source. A second result identifies exactly how much can be certified when many sources are available and the storage space itself is charged.

This calculation uses the established thermodynamics of finite quantum systems. Free energy as an asymptotic work rate with a bath is an [existing result](https://arxiv.org/abs/1111.3882). Explicit work storage has been studied by [Skrzypczyk, Short and Popescu](https://arxiv.org/abs/1307.1558) and its entropy and price by [Gemmer and Anders](https://arxiv.org/abs/1504.05061) and [Wang](https://arxiv.org/abs/1703.04610). Our question is what an inside observer can certify with a fixed interaction, a record of stated size and an uncertain inspection time. No priority claim is made.

## 1. A bound for any finite source

Use thermal units. Write $A=\beta H$ for the unknown source generator, and use dimensionless time $u=t/\beta$ with $\hbar=1$. Its initial state is an arbitrary density matrix $\rho$, and the quantity at issue is

```math
 C=D(\rho\Vert e^{-A}/\mathrm{Tr}\, e^{-A}).
```

Take a physical register with one ready state $|0\rangle$ of energy zero and a rank-$`D`$ excited subspace $Q$ of energy $\lambda>0$. The register begins ready, uncorrelated with the source. Let the single dimensionless total generator be

```math
 G=A\otimes I+I\otimes\lambda Q+K,\qquad
 \|K\|\le\eta,\qquad (I\otimes\langle0|)K(I\otimes|0\rangle)=0 .
```

The source includes all hidden systems that might supply energy. There is no later switching, driving or extra supply. The fixed coupling may depend on the specified reference design. It must obey its bound on the full system. Let $p$ be the probability of seeing the register excited on the **first** inspection. Write $h(p)=-p\log p-(1-p)\log(1-p)$ in nats.

**Certificate.** At any time,
$$
 \boxed{C\ge p(\lambda-\log D)-h(p)-\eta.} \tag{1}
$$
If the coupling commutes with the bare sum, the $\eta$ subtraction can be dropped. If only its norm is known and the zero ready-block condition on $K$ is absent (the register still begins ready and uncorrelated), use $2\eta$ instead.

**Proof.** Write $\sigma,\xi$ for the source and register reduced states just before inspection. Conservation of total mean energy gives
$\mathrm{Tr}(\rho-\sigma)A=\lambda p+\langle K\rangle_{\rm final}$
under the ready condition. Conservation of total entropy and subadditivity give $S(\rho)-S(\sigma)\le S(\xi)$. For a specified $p$, dephasing across the two subspaces and maximizing entropy within the excited one gives $S(\xi)\le h(p)+p\log D$. Finally
$$
 C = D(\sigma\Vert\tau_A)+\mathrm{Tr}(\rho-\sigma)A-S(\rho)+S(\sigma).
$$
Combining proves (1). Commutation conserves $\langle K\rangle$. Without the ready condition the change of its mean is at worst $-2\eta$. The first bound holds also for a mixture over inspection times independent of the system by concavity of $h$.

**What was supplied to the reader?** The ready state costs $\log(1+De^{-\lambda})$ at its own thermal reference. The initial relative entropy to the Gibbs state of the full generator differs from $C+\log(1+De^{-\lambda})$ by at most $\eta$, since the initial mean interaction vanishes and adding $K$ changes log partition by at most its norm. The latter follows by the eigenvalue min-max bound. This prices preparation relative to the assigned Hamiltonian. Constructing that interaction, the value of $\beta$, isolation and the final inspector remain outside the proof. A high-energy excited register with many internal labels can absorb entropy. Counting only the energy would overstate the evidence.

## 2. Replace the timed intervention by a resonance

For the eight-clock reference of [Challenge](Challenge.md), $A=-3\sum_iY_i$, with uniform initial state. Take $D=32$, $\lambda=12$ and $\eta=0.1$. For each input word $a$ with $k\le6$ plus signs, choose the distinct pair $(b,r)$ in the layer $k+2$ and excited label $r$ as in that experiment. On source and register put

```math
 V=\sum_{a:\, k\le6}|b,r\rangle\langle a,0|,\qquad K=\eta(V+V^\dagger).
```

Leave the other basis vectors uncoupled. This is one constant Hermitian interaction. Its norm is $\eta$ since the paired vectors are all distinct and the two spaces are orthogonal. Each active pair has equal bare total energy. The initial $247$ active words out of $256$ transfer by an ordinary two-level oscillation. Thus
$$
 p_{\rm ref}(u)=\frac{247}{256}\sin^2(0.1u).
$$

* If the first inspection is anywhere in $[5\pi-1,5\pi+1]$, the reference probability exceeds $0.955$.
* At **any** first inspection time, every competing source with $C\le5$ has $p\le(5+\log 2+0.1)/(12-\log32)<0.679$ by (1). The proof requires no commutation for the competitor. No claim about a known particle system is involved.
* Allow total acceptance probability error at most $0.01$ per trial under either hypothesis in addition to the stated time window, with the intended energy and coupling specifications. For 256 independent fresh launches reject the entire low-price class at **210 or more charged registers**. [Direct binomial tails](pointer.txt) use the conservative probabilities $0.689$ and $0.945$. The calculated false rejection probability is below $1.38\times10^{-6}$ and the miss probability below $4.05\times10^{-13}$. The inspection time may vary independently of the system within the interval. This is an unrun proposal.

**The previous false pass.** For the reversed generator $A=29\sum_iY_i$ in its own Gibbs state the same coupling is detuned by $128$. The transition probability in any active pair, even at the most favourable time, is at most $4\eta^2/(128^2+4\eta^2)$. The same input can pass the specified digital phase filter with probability almost one. Actually raising the energy of the record eliminates this ambiguity under the stated isolation and coupling conditions.

The detector has 33 orthogonal states at two energies, with the 32 excited labels equivalent to five bits plus the distinct ready state. It requires neither the eighteen timing bits nor an external gate sequence. Its interaction connects many-body configurations by design, and its gap and resonance are specified in advance. It has no immunity to an external drive, a wrongly priced register or an uncounted initial correlation. The calculation does not make it a presently available device.

## 3. The exact large-system rate without a bath

The formula below makes the role of the number of blank states explicit. It covers any fixed finite source, including a coherent initial state.

Consider $n$ independent copies of a source $(\rho,A)$. The generator on the copies is the sum of the $n$ copies of $A$. Let $a_j$ be its single-copy eigenvalues listed with multiplicity, $p_j$ the diagonal of $\rho$ in that basis, $e=\sum_j p_j a_j$ and $s=S(\rho)$. For any probability vector $q$ on this list put $e_q=\sum_j q_j a_j$ and $s_q=-\sum_j q_j\log q_j$. The sole extra system is the prepared two-band register of section 1. Require coupling norm bounded by a fixed $\eta>0$. Allow its excited multiplicity $D_n$ and gap $\lambda_n$ to depend on $n$. Count as certified output the positive asymptotic rate of
$$
 (\lambda_n-\log D_n)/n
$$
when the probability of an excited record tends to one. Allow zero by doing nothing. Time may grow and controls may involve all copies jointly. No bath, blank discard register, spatial locality or universal operation independent of the reference model is assumed.

**Theorem.** The supremal rate is

```math
 \boxed{R_{\rm closed}=\max\left(0,\ \max_q\big\{e-e_q-[s-s_q]_+\big\}\right).} \tag{2}
```

This is a price after an entropy allowance. Stored energy by itself would give a different answer. It is enough for attainment that the interactions be resonant partial permutations of orthogonal subspaces, with the stabilization described in section 4. For a state with coherence these subspaces need not be spanned by basis words.

**Upper bound.** For a sequence of successful transfers let $\bar q$ be the average of the $n$ final single-copy energy populations of the source just before the first inspection. Its final energy is $n e_{\bar q}$. Entropy subadditivity, dephasing and concavity bound the final source entropy by $n s_{\bar q}$. Therefore, writing $p_{\rm hit}$ for the excitation probability,

```math
 p_{\rm hit}\lambda_n\le n(e-e_{\bar q})+\eta,\qquad
 p_{\rm hit}\log D_n\ge [n(s-s_{\bar q})-h(p_{\rm hit})]_+ .
```

Subtract, divide by $n$ and let $p_{\rm hit}\to1$. The argument does not require an upper bound on the register dimension.

**Achievability.** Fix a full-support $q$ with positive proposed output. Full-support choices approximate all relevant boundary points by continuity. Label each energy word by its vector $k$ of symbol counts. Choose integers $l_j$ with sum zero and $l_j=n(p_j-q_j)+O(1)$ by balanced rounding. Set
$$
 \lambda_n=\sum_j l_j a_j=n(e-e_q)+O(1).
$$
It is positive for sufficiently large $n$. For typical input counts $|k_j-np_j|\le n^{2/3}$, send the input subspace at $k$ to the word space of counts $k-l$ times an excited label. All counts are eventually nonnegative. Distinct $k$ have distinct target counts. The energy drop is exactly $\lambda_n$ in every such transition, even with irrationally related energy levels.

The size of the required input subspace matters. In an eigenbasis of $\rho^{\otimes n}$ take the span of eigenvectors with surprisal at most $ns+n^{2/3}$, omitting zero eigenvalues. This has rank at most $\exp(ns+n^{2/3})$ and probability tending to one by the variance bound for independent finite surprisal variables. Project this span into each energy-count space separately, retaining its image only for typical counts. The separate images need not consist of the original eigenvectors. Their direct sum still has probability tending to one. Indeed projection into **all** the count spaces and summing their images gives a subspace containing the original span. Removing atypical count spaces loses at most their total probability under $\rho^{\otimes n}$, which tends to zero by the same variance argument applied to symbol counts with probabilities $p_j$. This step does not assume $\rho$ commutes with $A$.

Each retained image has rank at most $\exp(ns+n^{2/3})$. Each corresponding target count space has dimension $\exp(ns_q+o(n))$ uniformly by multinomial counts. Choose the smallest common integer multiplicity $D_n$ that accommodates these embeddings, or one if all fit. Then $`\log D_n\le n[s-s_q]_++o(n)`$. Pair orthonormal bases as in section 2 and use a single constant generator with matrix elements $\eta$ on those pairs. At $u=\pi/(2\eta)$ all the retained probability moves to the excited space. Other initial directions are uncoupled. Coherence between pairs cannot change the weight transferred to their orthogonal target spaces. This proves (2).

**Where the clock formula comes back.** Let $q_\beta$ be the Gibbs vector proportional to $e^{-a_j}$. The objective in (2) equals

```math
 C-D(q\Vert q_\beta)-[s_q-s]_+ .
```

Consequently for $C>0$ the positive rate equals the full initial price **if and only if** $s_{q_\beta}\le s$. A cold pure ground state can have positive $C$ and zero output without a bath. For a tracial qubit at energies $\pm G$ a target with polarization $q$ has energy $-Gq$ and entropy $\log 2-I(q)$. At a cap $\limsup(\log D_n)/n\le b$, the same converse restricts $I(q)\le b$ and the same construction attains the optimum. Optimizing now gives exactly

```math
 \boxed{R_{\rm closed}(b)=\max_{0\le q\le1,\ I(q)\le b}\{Gq-I(q)\}=R_G(b).} \tag{3}
```

Thus the exponent of local clock accuracy, the memory and queries needed to distinguish dynamics, and a physical store's ability to accept entropy give the same function in three specified problems. This equality uses a common binomial multiplicity law. They are different experiments, and no claim that their hardware costs coincide follows from it.

## 4. Make the result available for a window

A transfer at one perfectly chosen instant leaves the clock problem open. There is a way to hold the indication for many possible inspections while charging the extra space. Replace each transfer pair by a path with positions $0,\ldots,L$. Position zero is the original source and ready register. Positions $1,\ldots,L$ use the target source vector and distinct excited labels with the **same** energy. Increase excited multiplicity by the factor $L$. Between successive positions $j$ and $j+1$ put the real coupling
$$
 \frac{\eta}{L}\sqrt{(j+1)(L-j)} .
$$
These are the matrix elements of $(\eta/L)\sum_{r=1}^L X_r$ in the symmetric subspace of $L$ two-state factors, by counting ways to add a flip to a normalized uniform sum of words with $j$ flips. Only the $L+1$ dimensional path per transition is needed. The norm is $\eta$. This uses the familiar [perfect-transfer chain](https://arxiv.org/abs/quant-ph/0309131). From position zero the return amplitude, apart from the common bare phase, is $\cos(\eta u/L)^L$. For every time in
$$
 \pi L/(4\eta)\ \le u\le\ 3\pi L/(4\eta)
$$
the probability of still being ready is at most $2^{-L}$ on the coupled input space.

**Any finite list of inspections.** On that space let $\psi(u)$ be the freely evolving joint vector, allowing an untouched purification. The part outside the excited subspace has norm at most $2^{-L/2}$ during the interval. Compare the branch on which all inspections show excitation with the moving projected vector $Q\psi(u)$. Between inspections the latter solves the Schrödinger equation on the whole space up to the residual $[G,Q]\psi$. Only the first edge of each path contributes. Its norm is at most

```math
 \frac{\eta}{\sqrt L}\left(2^{-L/2}+\sqrt L\,2^{-(L-1)/2}\right).
```

Indeed the position-one amplitude is bounded by $`\sqrt L |\sin(\eta u/L)|\,|\cos(\eta u/L)|^{L-1}`$. Bare energies commute with the projection. At each requested inspection the all-excited branch is projected by $Q$, a contraction leaving the reference vector unchanged. Starting with equality after the first projection, integrate the residual over the disjoint intervals. At the end the norm of the all-excited branch is at least

```math
 \left[\sqrt{1-2^{-L}}-\frac{\pi\sqrt L}{2}
       \left(2^{-L/2}+\sqrt L\,2^{-(L-1)/2}\right)\right]_+ .
```

Its square bounds the probability below, multiplied by the initial coupled weight. The number of inspections does not enter. The read must be the coarse projective check of charge, leaving the other excited labels coherent. Resolving the path itself would be a different intervention. In the converse use only the first read so later inspection energy cannot pay for it.

Choose $L\to\infty$ with $\log L=o(n)$, for instance $L=\lceil 4\log_2(n+1)\rceil$. The readout interval then grows and the extra cost per copy vanishes. This is finite retention, with recurrence outside the window. Independent repetitions still require new states or a restoration mechanism.

## 5. When a thermal supply is available

For clarity consider the extra premise of $l$ auxiliary two-level systems **per source copy**, each prepared in equilibrium at the same inverse temperature, with dimensionless energies $0,1$. They count towards size and carry zero initial excess free energy. No further supply runs during the trial. Write $v=1/(1+\exp(1))$ for their excited fraction. Their entropy per auxiliary is $h(v)$ with $h'(v)=1$.

For $C>0$ fix $`0<\delta<C`$. Use a joint target distribution with source marginal $q_\beta$ and $l$ independent auxiliaries of excited fraction
$$
 v'=v+(s-s_{q_\beta}+\delta)/l .
$$
For sufficiently large fixed integer $l$ this lies in $(0,1)$. The total entropy increases by $\delta+O(1/l)>0$ and the dimensionless energy drops by $C-\delta$ per source. The strict entropy surplus in the count-space construction makes one excited label sufficient before stabilization. Equation (1) on the whole source including auxiliaries gives the matching upper bound $C$ per copy. Taking the supremum as $\delta$ decreases recovers the familiar thermal work rate. The case $C=0$ follows from (1) directly.

A heat supply can therefore change the answer even though its excess-free-energy price is zero. The closed result (2) specifies what survives when that physical addition is absent. In either model the coupling can be highly collective and designed with exact knowledge of the target system. Nothing here derives a supply of many copies, a common temperature, the fabrication of the interaction or its location in spacetime. Recovering a free-energy quantity operationally also leaves open why a world should minimize it.

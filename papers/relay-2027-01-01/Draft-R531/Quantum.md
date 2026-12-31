# Three readers force a common quantum record

**Bounded Observer R531 · Mathematical draft for review**  
[Finite matrix checks](quantum.py)

Can a verifier find out whether isolated readers can each produce the same complete word, even though only one reader per trial is ever asked for one of its signs?

**Three readers suffice for the specified experiment.** With perfect scores, each reader's actual measurements commute on the part of its system used in the experiment. Each can read the whole word locally. Their words agree with certainty. The verifier conditioned on that readout has a particular pure state. No external word, compatible response table or factorisation of the initial state is assumed.

**Two readers can give the same perfect data while having incompatible measurements.** For $n\ge2$ a local reader in the worst perfect strategy can predict the sign of an as yet unknown active question from a single advance word with optimal probability exactly $(1+1/\sqrt n)/2$. That probability is 85.36% already for two signs. The distinction concerns what a reader can do *before* receiving its question.

## 1. The internal experiment

Take $n\ge1$, $g\ge2$ readers, and an arbitrary finite-dimensional joint quantum state of the readers and a verifier. Each reader occupies a separate tensor factor. The verifier uses the following **trusted** measurement on $\mathbb C^{n+1}$ in basis $|0\rangle,\ldots,|n\rangle$, with $0<\tau<1$.

$$
E_{0,+}=\tau I,\qquad E_{0,-}=0,\qquad
E_{i,y}=(1-\tau)|f_{i,y}\rangle\langle f_{i,y}|,\qquad
|f_{i,y}\rangle=\frac{|0\rangle}{\sqrt{2n}}+y\frac{|i\rangle}{\sqrt2},
\quad 1\le i\le n,\quad y=\pm1 .
$$

Summing the outer products over the two signs cancels the cross terms and gives $|0\rangle\langle0|/n+|i\rangle\langle i|$. Summing over $i$ gives identity. This is the star measurement of the small menu, with a free anchor probability. The choice $\tau=1/(n+1)$ gives equally likely ports at perfect scores.

* On outcome $(0,+)$ send port 0 to everyone.
* On $(i,y)$ with $i>0$, choose a fresh uniform role $j$ inside the verifier. Send $i$ to reader $j$ and 0 to all others.
* Each reader receives only its port. It returns a sign by an arbitrary fixed local binary POVM for that port. In particular, a reader receiving 0 has the same operation in every context.
* Compare the product of all answers to $y$. Keep every attempt. The hypothesis is probability one of success.

Isolation, the port interface, the verifier effects and fresh role selection are premises. The argument works for any role probabilities strictly positive for every active outcome and independent of the preparation given that outcome. It concerns the exact population law.

## 2. What exact success implies for any number of readers $g\ge2$

**Represent all binary measurements on fixed larger spaces.** Write $M_{jk}$ for the difference of the two effects of reader $j$ at port $k$. It is a Hermitian contraction with effects $(I\pm M_{jk})/2$. On the same doubled space $H_j\oplus H_j$ for every $k$, put

```math
V_j h=(h,0),\qquad
A_{jk}=
\begin{pmatrix}
M_{jk} & D_{jk}\\
D_{jk} & -M_{jk}
\end{pmatrix},
\qquad D_{jk}=(I-M_{jk}^2)^{1/2}.
```

Each $A_{jk}$ is a Hermitian unitary, called a reflection, since $D_{jk}$ commutes with $M_{jk}$. Compressing either spectral effect with $V_j$ recovers the original effect. Each actual trial uses only one measurement per reader, so all its joint probabilities are preserved. A product of two different ports at one reader requires a separate argument below.

Purify the initial state with an unmeasured spectator and embed the readers by the $V_j$. Write the resulting unit vector as

$$
|\Psi\rangle=\sum_{k=0}^n |k\rangle v_k .
$$

The $v_k$ include the spectator. They need not be orthogonal. Operators on one factor are understood to act as identity elsewhere.

**Derive the local ratios.** The product of the anchors $B=\prod_h A_{h0}$ fixes every $v_k$. Indeed the anchor loss is $`\tau\sum_k\|(I-B)v_k/2\|^2=0`$. For an active outcome define

$$
\eta_{iy}=\frac{v_0}{\sqrt{2n}}+y\frac{v_i}{\sqrt2},
\qquad C_{ji}=A_{ji}\prod_{h\ne j}A_{h0}.
$$

Its probability is $`(1-\tau)\|\eta_{iy}\|^2`$. For every role, zero loss means $(I-yC_{ji})\eta_{iy}=0$ by the same projection argument. This holds even for zero vectors. Since $B\eta_{iy}=\eta_{iy}$, the local unitary $P_{ji}=C_{ji}B=A_{ji}A_{j0}$ satisfies $P_{ji}\eta_{iy}=y\eta_{iy}$. Adding and subtracting the two sign equations yields

```math
P_{ji}v_0=\sqrt n\,v_i,\qquad P_{ji}\sqrt n\,v_i=v_0 .
```

Unitarity and normalization give $`\|v_0\|^2=1/2`$, $`\|v_i\|^2=1/(2n)`$. Set $`\Omega=\sqrt2\,v_0`$. Then

```math
P_{ji}^2\Omega=\Omega,\qquad
P_{ji}\Omega=P_{hi}\Omega=\sqrt{2n}\,v_i
\quad\text{for all }j,h,i\text{ with }i>0.
```

**Identify the occupied spaces.** Let $\sigma_j$ be the reduced state of $\Omega$ at reader $j$ and $K_j$ its support. A local unitary whose action on $\Omega$ can also be produced by a unitary on the other factors preserves $\sigma_j$ by partial trace. It therefore commutes with $\sigma_j$ and preserves $K_j$. This applies both to $A_{j0}$, using $B\Omega=\Omega$, and to $P_{ji}$, using any other reader's copy. Also, any local operator annihilating $\Omega$ vanishes on $K_j$ since its squared norm on $\Omega$ is the trace of its squared modulus against $\sigma_j$.

Consequently $P_{ji}^2=I$ on $K_j$, making each ratio a reflection there. Since $A_{j0}P_{ji}A_{j0}=P_{ji}^\dagger$, each ratio commutes with the anchor there. Each $A_{ji}=P_{ji}A_{j0}$ preserves $K_j$.

The reduced state of the full $|\Psi\rangle$ at $j$ is **also** $\sigma_j$. Tracing over the verifier removes the cross terms. The vector $v_0$ contributes $\sigma_j/2$. Each $v_i$ contributes $\sigma_j/(2n)$ since a different reader's unitary sends $\Omega$ to $`\sqrt{2n}\,v_i`$. This accounts for the full support.

**Transfer back to the original measurements.** The embedding implies $K_j\subset V_jH_j$. The original occupied space is $L_j=V_j^\dagger K_j$. For $h\in L_j$, invariance gives $A_{jk}V_jh\in K_j$, so

$$
V_j M_{jk}h=V_j V_j^\dagger A_{jk}V_jh=A_{jk}V_jh,\qquad M_{jk}h\in L_j.
$$

Induction now gives the same intertwining for every product of ports on $L_j$. In particular the original POVMs restrict to sharp measurements there and their ratios have exactly the operators derived above. This step prevents an invalid use of multiplicativity of compression. The unused complement may carry unsharp or incompatible effects. No assertion about a device's sequential state updates is needed.

## 3. Why a third reader closes the argument

Fix $j$ and take two other distinct readers $b,c$. For any active ports $i,k$, replace copies on $\Omega$ and commute operators on different factors to obtain

```math
\begin{aligned}
P_{ji}P_{jk}\Omega
&=P_{ji}P_{ck}\Omega
=P_{ck}P_{ji}\Omega
=P_{ck}P_{bi}\Omega\\
&=P_{bi}P_{ck}\Omega
=P_{bi}P_{jk}\Omega
=P_{jk}P_{bi}\Omega
=P_{jk}P_{ji}\Omega .
\end{aligned}
```

Thus all the local ratios commute on $K_j$ by the support argument. Together with the anchor they give commuting original measurements on $L_j$. For $n=1$ a single ratio already suffices with two readers.

A reader can measure all its ratio signs jointly by the projectors $\prod_i(I+x_iP_{ji})/2$ on the occupied space, transferred to $L_j$ as above and extended arbitrarily on its complement. Here $`x\in\{\pm1\}^n`$. Equality of each pair of copies on $\Omega$ excludes all joint sectors with unequal words. Denote the components of $\Omega$ on the remaining sectors by $w_x$. They are mutually orthogonal, $`\sum_x\|w_x\|^2=1`$, and $Bw_x=w_x$ since $B$ commutes with the sector projections. Substitution for $v_i$ gives the complete form

$$
|\Psi\rangle=\sum_x |\psi_x\rangle\otimes w_x,\qquad
|\psi_x\rangle=\frac{|0\rangle}{\sqrt2}+
\frac{1}{\sqrt{2n}}\sum_{i=1}^n x_i|i\rangle .
$$

Reading the ratio word at **one** site selects the common sector with probability $`\|w_x\|^2`$, leaving the verifier in the pure state $|\psi_x\rangle$ for every positive-probability word. All other sites give the same word. Its verifier law has anchor probability $\tau$ and probability $(1-\tau)/n$ for each $(i,x_i)$, with no wrong signs. Conversely, this decomposition with common ratio eigenvalues $x_i$ and anchor product plus gives perfect scores, since $C_{ji}=P_{ji}B$ and the verifier has zero amplitude for the opposite sign.

The weights may have any distribution, even a single constant word. There may be coherence across sectors before the readout and residual entanglement within them. This establishes a common local readout and its relation to the verifier. An external origin, time of writing or relation to a past event would require additional evidence.

## 4. Two readers and the exact cost of answering in advance

Consider a separate diagnostic for a perfect two-reader strategy. Before learning any port or sign, **one** reader uses any local POVM $`(F_x)_x`$ to output a full word $x$. No further use of its system is allowed. For an active verifier outcome $(i,y)$, success means $x_i=y$. Condition only on the verifier being active. This tests a different ability from answering a disclosed port in the original experiment.

**Theorem.** Over all perfect two-reader strategies, the minimum of either reader's optimal advance success is

$$
\min_{\text{perfect strategies}}\max_{(F_x)} p(F)
=\frac12+\frac{1}{2\sqrt n}.
$$

**Lower bound for every perfect strategy.** Work on that reader's occupied space and omit its index. Section 2 gives $\eta_{iy}=(I+yP_i)\Omega/(2\sqrt n)$. The active port $i$ is uniform by summing the squared norms over signs. Given $i$, the subnormalized state at this reader associated with sign $y$ is $Q_{iy}\sigma Q_{iy}=\sigma Q_{iy}$, where $Q_{iy}=(I+yP_i)/2$. The equality follows from commutation with $\sigma$. Measurements on separate factors can be evaluated in either order. Hence

$$
p(F)=\frac12+\frac1{2n}\sum_x\mathrm{Tr}(\sigma F_x T_x),\qquad
T_x=\sum_{i=1}^n x_iP_i .
$$

Take $F_x=2^{-n-1}(I+T_x/\sqrt n)^2$. These effects are positive. For a uniform mathematical average over $x$, odd powers of $T_x$ average to zero by sign reversal and $\mathbb E_x T_x^2=nI$ by cancellation of the cross terms. Thus $\sum_x F_x=I$ and $\sum_x F_x T_x=\sqrt n I$. This attains the stated lower bound without any commutation between the $P_i$.

**A strategy attaining the worst case.** For $n\ge2$ put $d=2^{n-1}$. Let $X$ swap two basis vectors and let $Z=\mathrm{diag}(1,-1)$. Use real symmetric reflections

```math
\Gamma_i=Z^{\otimes(i-1)}\otimes X\otimes I^{\otimes(n-1-i)}
\quad (1\le i<n),\qquad \Gamma_n=Z^{\otimes(n-1)} .
```

They are traceless and each pair anticommutes, since there is exactly one position with an $X,Z$ clash. Take both anchors to be identity and the active measurements to be $\Gamma_i$ and $\Gamma_i^{\mathsf T}$ respectively. With $\Omega=d^{-1/2}\sum_a |a,a\rangle$ prepare

$$
|\Psi\rangle=\frac{|0\rangle\Omega}{\sqrt2}+
\frac1{\sqrt{2n}}\sum_{i=1}^n |i\rangle(\Gamma_i\otimes I)\Omega .
$$

The transpose identity $(\Gamma_i\otimes I)\Omega=(I\otimes\Gamma_i^{\mathsf T})\Omega$ and $\Gamma_i^2=I$ give the two equations for $v_0,v_i$ in Section 2 for either reader. Each conditional vector is therefore an eigenvector with the required sign. Every trial passes. Tracelessness gives unbiased signs at every active port. The **entire observed transcript** agrees in law with a uniform common word and all anchors plus. Even the verifier marginal agrees, since the $\Gamma_i$ are pairwise orthogonal in trace, giving diagonal weights $1/2,1/(2n),\ldots,1/(2n)$.

Here $\sigma=I/d$ and $T_x^2=nI$ by anticommutation. Thus $T_x\le\sqrt n I$ and the trace formula bounds every advance POVM by $1/2+1/(2\sqrt n)$, proving equality. Including a trivially correct anchor gives $\tau+(1-\tau)(1+1/\sqrt n)/2$ for this advance diagnostic. For $n=1$ the lower bound is already one.

**At two signs even a nonconstant perfectly shared local label can fail.** In the $X,Z$ example the two-reader marginal is a mixture of the orthonormal vectors $\Omega,(X\otimes I)\Omega,(Z\otimes I)\Omega$ with weights $1/2,1/4,1/4$. They span the symmetric two-qubit subspace, so this marginal dominates its projector $\Pi_{\rm sym}$ divided by four. For any two nonzero positive local effects $F,G$,

```math
\mathrm{Tr}[\Pi_{\rm sym}(F\otimes G)]
=\tfrac12(\mathrm{Tr}\,F\mathrm{Tr}\,G+\mathrm{Tr}(FG))>0 .
```

Every possible pair of local outputs therefore occurs with positive probability. Exact agreement of two local readouts on this preparation forces both outputs to be constant. This last statement concerns the specified systems without an additional shared seed.

## Scope of the checks

The matrix script checks the Bell construction, the advance-word POVM, the two-qubit symmetric subspace bound and a three-reader example with unused incompatible effects. These are finite checks of the formulas. The arguments above are paper proofs. See [the quantitative extraction](Faster.md) for errors and [the extra questions](Repair.md) for a proof using weaker knowledge of the apparatus.

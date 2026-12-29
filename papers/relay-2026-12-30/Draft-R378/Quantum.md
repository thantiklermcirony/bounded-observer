# How much of a quantum memory can survive a test of time reversal?

**R378 · Main mathematical result · 29 December 2026 · Written proof for independent review**

[Sharpness calculations](quantum.py) · [Report](quantum.txt) · [Hilbert space lemma in Lean](Bridge.lean) · [Classical version](Pulse.md)

## 1. An operational tradeoff

Imagine taking the same binary observation several times. A positive observation means that a record favours one direction of time. A negative one favours its reverse. An engineered test should make a long run of positives sufficiently unlikely under the reversible hypothesis. A reset can accomplish this but may ruin useful information in the instrument. How much of the original quantum information can we retain while controlling that error for **every** compatible instrument?

We give the exact optimum for the interface below. Two forms of time reversal give different answers. The distinction is already measurable on a two-level system, given calibrated channels. No spatial dimension or distance has entered the problem.

### The interface and its assumptions

Fix an even integer $d\ge2$ and the normalized trace $\tau=\mathrm{Tr}/d$ on complex $d$ by $d$ matrices. The inner product is $\langle X,Y\rangle=\tau(X^\dagger Y)$, linear in the second slot. Write $e=I$ and use a star for the adjoint of a map in this inner product. The physical memory starts in $I/d$. Put

```math
 J(X)=V X^T V^\dagger,\qquad
 V=I\quad(\eta=+1),\qquad
 V=I_{d/2}\otimes\begin{pmatrix}0&1\\-1&0\end{pmatrix}\quad(\eta=-1).
```

On Hermitian matrices $J$ implements the action of the antiunitary $V$ times complex conjugation. The antiunitary squares to $\eta I$ on vectors. The **complex-linear** extension $J$ used here is a self-adjoint unitary involution on matrices in both cases. It need not be a physical channel.

A binary instrument on observables has completely positive (CP) maps $K_+,K_-$. Their sum is unital and trace preserving. Our reversible null imposes

```math
 K_-=J K_+^* J .
```

These are block-level premises, including the reversal rule at the boundary. For instance, reversing the order of a stationary sequence and swapping all votes then preserves its law. We do not infer the premises from a single visible law. The memory is the full system carrying correlations between calls. Fresh ancillas used inside a channel cannot secretly carry extra information to the next call.

Use one fixed unital trace-preserving CP gap channel $C$ between successive uses of the same instrument. It can depend on $J$, but must work for every instrument obeying the above conditions. The initial state, measured interface, trace inner product and channel access are assumptions. No feedback, arbitrary side memory or adaptive changes to $C$ are included. The all-positive probability in $m\ge2$ blocks is
$$
 p_m=\langle e,K_+ C K_+ C\cdots C K_+ e\rangle .
$$
Here and below products act on the rightmost argument first. In the Schrödinger picture one uses the adjoint channels in chronological order.

For $0\le\delta\le1$ require
$$
 p_m\le B_m(\delta)=\tfrac12\left(\frac{1+\delta}{2}\right)^{m-1}
 \quad\text{for every paired instrument}.
$$
At $\delta=0$ this is the probability of all heads for independent fair coins. It requires only an upper bound on that one event. It does not require the votes to be independent. This condition alone says nothing about power against a particular alternative.

Value retention by the entanglement fidelity $F_e(C)$ of the maximally mixed input. This is the probability of passing a projection onto the original maximally entangled state after applying the channel on one half. Either convention for input and output gives the same value. In particular it is a laboratory comparison when the relevant system and a protected partner can be coherently controlled.

### Theorem

For any fixed $m\ge2$, the maximum retention under this requirement is

```math
 \boxed{\quad F_{\max}(\delta)=
 \begin{cases}
 \delta+(1-\delta)/d &\eta=+1,\\
 \delta+(1-\delta)/(d+2)&\eta=-1 .
 \end{cases}\quad}
```

One channel attains the maximum simultaneously for every length $m$,

```math
 C_\delta=\delta\,\mathrm{id}+(1-\delta)C_0,\qquad
 C_0(X)=\frac{\mathrm{Tr}(X)I+X+J(X)}{d+2}.
```

For $\eta=+1$, complete dephasing in the indicated real basis also works at $\delta=0$, and its mixture with the identity is optimal at every $\delta$. These are explicit channels. No apparatus here applies an antiunitary to an unknown state.

At $d=2,\delta=0$, half the entanglement fidelity can be retained for ordinary conjugation. For spin reversal the optimum is one quarter, the fidelity of complete replacement by the maximally mixed state. At five votes and an allowed probability $0.05$, the largest permitted $\delta$ for this formula is $1.6^{1/4}-1$. The optima then rise to about 0.5623 and 0.3435. These are model predictions for a worst-case guarantee. High retention is harmless for many particular instruments.

## 2. A norm bound that works across all lengths

Set $A=K_+J$, $H=JC$. Then $`A+A^*=(K_++K_-)J`$ is a Hilbert space contraction. Indeed a unital CP map satisfies the Schwarz inequality and trace preservation converts it to norm contraction. For instance the Schwarz inequality follows by applying the map blockwise to the positive matrix with top row $(X^\dagger X,X^\dagger)$ and bottom row $(X,I)$ and taking the Schur complement.

**Numerical radius.** For arbitrary complex $X$ let $P=|X|$, $Q=|X^\dagger|$. By polar decomposition the matrix with diagonal blocks $Q,P$ and upper right block $X$ is positive. Transpose the entire matrix, including both the block and internal indices. This preserves positivity. Apply the CP map $K_+\circ (X\mapsto VXV^\dagger)$ to each block. The resulting positive matrix has blocks $A$ applied to the original blocks with their block indices exchanged. Pair it in trace with another positive matrix to obtain, for every real $\varphi$,

```math
 0\le
 \mathrm{Tr}\left[
 \begin{pmatrix}A(Q)& A(X^\dagger)\\ A(X)& A(P)\end{pmatrix}
 \begin{pmatrix}P&-e^{i\varphi}X^\dagger\\-e^{-i\varphi}X&Q\end{pmatrix}
 \right].
```

Choosing the phase gives

```math
 2|\langle X,A X\rangle|\le\langle P,(A+A^*)Q\rangle\le\|X\|^2.
```

The use of general complex $X$ matters. A test on just Hermitian matrices would not establish the numerical radius $w(A)\le1/2$ on the complex space.

By [Ando's factorization, Theorem 1](https://acta.bibl.u-szeged.hu/14381/1/math_034_011-015.pdf), applied to $2A$, there are maps $S,T$ to a common Hilbert space with

```math
 A=S^*T,\qquad S^*S+T^*T=I .
```

Indeed Ando gives $`A=\sqrt P\,W\sqrt{I-P}`$ with $0\le P\le I$ and $`\|W\|\le1`$ (here $P$ is a new operator). Take $Sx=(\sqrt P x,0)$ and $`Tx=(W\sqrt{I-P}x,\sqrt{I-W^*W}\sqrt{I-P}x)`$.

**The gap condition.** For any $\delta\ge0$ suppose

```math
 \|Hz\|^2\le(1-\delta)\mathrm{Re}\,\langle z,Hz\rangle+\delta\|z\|^2 . \tag{1}
```

Equivalently $`\|H-(1-\delta)I/2\|\le(1+\delta)/2`$. For self-adjoint $H$ this means precisely that its spectrum lies in $[-\delta,1]$. At $\delta=0$ it is the same contraction condition that arose for the one-step label predictor in R377. Here it applies to a gap composed with reversal, a different physical operation.

Put $`z=S^*y`$. Since $S$ is contractive,

```math
 \begin{aligned}
 \|T H S^*y\|^2
 &=\|Hz\|^2-\|S H z\|^2\\
 &\le(1-\delta)\mathrm{Re}\,\langle y,S H z\rangle+
       \delta\|y\|^2-\|S H z\|^2\\
 &\le\left[(1-\delta)^2/4+\delta\right]\|y\|^2.
 \end{aligned}
```

The last line completes a square. This yields a slightly more general conclusion for different gaps satisfying (1) with different $`\delta_j`$,

```math
 p_m=\left\langle S e,\left[\prod_{j=1}^{m-1}T H_j S^*\right]T e\right\rangle
 \le\frac12\prod_{j=1}^{m-1}\frac{1+\delta_j}{2},
```

because $Je=e$ and $`\|Se\|\|Te\|\le1/2`$. The resulting bound for identical gaps is the required $B_m$. [Bridge.lean](Bridge.lean) checks the factorized Hilbert space argument for any finite list of gaps after restricting complex scalars to real ones and taking the real inner product. It takes the factorization and (1) as hypotheses.

A finite closed unitary gap makes $H$ unitary in this norm. For $\delta<1$, (1) would force $H=I$ and $C=J$, impossible for a full matrix algebra of dimension $d\ge2$ because transposition is not CP. This observation rules out this **sufficient criterion** for a unitary gap. Section 4 below gives a separate impossibility proof for the guarantee itself.

## 3. What a deliberately chosen instrument can detect

For any traceless Hermitian contraction $f$ take
$$
 K_\pm(X)=\tfrac12(I\pm f)\ \tau((I\mp J f)X).
$$
Both maps are CP by positivity of the factors. Their sum is unital and trace preserving. The adjoints give the required pairing. Multiplication gives
$$
 p_m=\tfrac12\left(\frac{1-\langle f,Hf\rangle}{2}\right)^{m-1}. \tag{2}
$$
A guarantee at one fixed $m\ge2$ requires $\langle f,Hf\rangle\ge-\delta$. In particular if $J f=-f$,
$$
 \langle f,Cf\rangle\le\delta. \tag{3}
$$
When $\delta=0$, scaling any traceless Hermitian direction to operator norm one loses nothing. For self-adjoint $H$, (2) forces $H\ge0$ because $He=e$ and Hermitian directions span the complex space. Also $`\|H\|\le1`$. Section 2 therefore gives an **if and only if** in this case. For general gaps we need only necessity of (3) and sufficiency of (1).

### A finite average

The odd Hermitian directions have real dimension $n_-=(d^2-\eta d)/2$. Denote the orthogonal projection by $P_-=(I-J)/2$. There is a distribution on traceless Hermitian unitaries $f$ in this space with

```math
 \mathbb E\, |f\rangle\langle f|=P_-/n_- . \tag{4}
```

The ket and bra refer to vectors of matrices with the normalized trace inner product. The following explicit ensembles suffice.

* For ordinary conjugation use a uniform perfect matching on $d$ coordinates. On each pair place the Pauli matrix $Y$ with an independent random fair sign. Each imaginary antisymmetric direction is selected with probability $1/(d-1)$ and contributes squared norm $2/d$. Cross terms vanish.
* For the skew form write $d=2l$ and use $l$ two-dimensional sites. Use a permutation-invariant partial matching with single-site probability $3/(2l+1)$ and probability $2/(2l+1)$ for each distinct pair. Mix all singles with a uniform maximum matching. In the latter the single-site probability is zero for even $l$ and $1/l$ for odd $l$, no larger than the target. For $l=1$ take the sole singleton.
* On a singleton use a random Pauli $X,Y,Z$. On a pair use a Hermitian off-diagonal matrix with upper block uniform in $iI,X,Y,Z$ and lower block its adjoint. Give each singleton and pair an independent fair sign. The whole matrix squares to identity. These odd directions are orthogonal, with $3l$ singleton and $4\binom l2$ pair directions, the full $n_-=l(2l+1)$. Their squared norms are $1/l$ and $2/l$. Including basis choice gives coefficient $1/n_-$ in each direction.

By (3) and (4), $`\mathrm{Tr}_{\rm op}(P_-C)\le\delta n_-`$. The superoperator trace can be computed on an orthonormal Hermitian basis, also a complex basis. This step requires no covariance of the gap channel.

## 4. The cost of keeping quantum information

Write $\Omega=\sum_j |j,j\rangle$ unnormalized, $Z=(\mathrm{id}\otimes C)(|\Omega\rangle\langle\Omega|)$ and $`W=(I\otimes V)\,\mathrm{Swap}\,(I\otimes V^\dagger)`$. Then $Z\ge0$, $`\mathrm{Tr}\,Z=d`$, $W$ is a self-adjoint involution and $W\Omega=\eta\Omega$. In the matrix units $E_{ij}$ we have

```math
 d^2 F_e(C)=\mathrm{Tr}_{\rm op} C
 =\sum_{ij}\mathrm{Tr}\, E_{ji}C(E_{ij})=\langle\Omega,Z\Omega\rangle,\qquad
 \mathrm{Tr}_{\rm op}(JC)
 =\sum_{ij}\mathrm{Tr}\, V E_{ij} V^\dagger C(E_{ij})=\mathrm{Tr}(W Z).
```

The second identity uses self-adjointness of $J$ and the matrix-unit expansion of swap. Always $W\le I$. In the skew case $W\le I-2|\Omega\rangle\langle\Omega|/d$. Thus

```math
 d^2 F_e(C)=\mathrm{Tr}_{\rm op}(JC)+2\mathrm{Tr}_{\rm op}(P_-C)
 \le d-(1-\eta)d F_e(C)+\delta d(d-\eta).
```

Solving gives the claimed upper bounds.

**Attainment.** The Choi matrix of $C_0$ is $(I+|\Omega\rangle\langle\Omega|+W)/(d+2)$, positive because $W\ge-I$. The formula gives unitality and trace preservation. The operator $JC_\delta$ has eigenvalues $1$ on the identity, $\delta+(1-\delta)2/(d+2)$ on traceless even directions when present, and $-\delta$ on odd directions. Section 2 gives the required ceiling. Equation (2) with any odd involution attains it. Direct evaluation on $\Omega$ gives the stated fidelity. For ordinary conjugation a diagonal projection channel in the real basis instead gives $JC_0=C_0$ as a Hilbert space projection with superoperator trace $d$.

**All fidelities.** Write $f_0=F_{\max}(0)$, and $g(F)=\max(0,(F-f_0)/(1-f_0))$. For any prescribed $0\le F\le1$,
$$
 \boxed{\quad\min_{C:F_e(C)=F}\ \max_{\text{paired instruments}}p_m
       =B_m(g(F)).\quad}
$$
For $F\ge f_0$ invert the bound and use the optimizer. For lower $F$ a fair coin gives a lower bound $2^{-m}$. Choose an odd involution $f$ and set

```math
 C_{\rm opp}(X)=I\,\tau(X)-f\,\tau(fX).
```

This channel measures the two eigenspaces and prepares the opposite maximally mixed sector. It has superoperator trace zero, hence $F_e=0$. Its reversed operator $JC_{\rm opp}$ is the orthogonal projection onto the span of $I,f$. Convex interpolation with $C_0$ reaches all fidelities up to $f_0$ and keeps $0\le JC\le I$ in the Hilbert space order. The optimum at $F=0$ is an instructive warning. Failure of a maximally entangled return does not mean the memory contains no information.

## 5. Why a closed unitary wait can fail maximally

A known unitary may have zero fidelity to identity and be undone perfectly. There is a stronger obstruction.

**Proposition.** For every unitary gap $C_U(X)=UXU^\dagger$ in even dimension there is one paired instrument with $p_m=1/2$ for **all** $m$. No instrument can exceed $1/2$ since even its first marginal is fair. The instrument may depend on the gap.

On Hermitian matrices $JC_U$ is conjugation by the antiunitary $`R v=V\bar U\,\bar v`$. There exists a traceless Hermitian unitary $f$ with $R f R^{-1}=-f$. Decompose into eigenspaces of $R^2$. The antiunitary exchanges the eigenspaces for each nonreal conjugate pair. Give those spaces opposite signs. On the $-1$ eigenspace of $R^2$, choose orthogonal pairs $v,Rv$ with opposite signs. Orthogonality follows by applying antiunitarity and $R^2=-I$, and their orthogonal complement is invariant. The remaining $+1$ eigenspace has even dimension and has a real orthonormal basis fixed by $R$ (orthonormalize the fixed real form). In pairs of these coordinates use the imaginary Pauli matrix $Y$. Thus $H f=-f$ and (2) proves the result.

**Every proposed unitary correction.** For each $U$ choose that same $f$. If $C$ satisfies the universal guarantee, (2) gives $\langle C_U f,C f\rangle\le\delta$. This is the expectation in $Z/d$ of the involution $f^T\otimes C_U f$. Its positive eigenspace includes $(I\otimes U)\Omega/\sqrt d$. The overlap with that vector cannot exceed the probability of the full positive eigenspace. Therefore

```math
 \max_{U\ {\rm unitary}} F_e(C_U^* C)\le (1+\delta)/2 .
```

No unitary correction restores arbitrarily high fidelity with the strict guarantee. This last bound need not be optimal.

## 6. Interpretation

A finite representation of journey comparisons does not guarantee spin, a time-reversal law, trace preparation or access to every paired instrument. The two choices of $J$ are alternatives tested mathematically.

At the boundary of an open apparatus dephasing or replacement is possible. On a larger closed space its unitary realization passes information to another system. If that information can return between calls, the use of a memoryless channel repeatedly is an extra assumption. [The finite return argument](Room.md) quantifies this cost.

The proof does not certify an unknown instrument's physical reversal from a passive record. The setting concerns identical instruments with the specified reversal relation. Different observers with different controls face different identification problems.

For background see [Ando on numerical radius](https://acta.bibl.u-szeged.hu/14381/), [Schumacher on entanglement fidelity](https://arxiv.org/abs/quant-ph/9604023), [Fagnola and Umanità on detailed balance and reversing operations](https://arxiv.org/abs/0908.0967) and [an experimental approximation to transpose](https://arxiv.org/abs/1006.0786). This note uses explicit finite channel identities and a specific worst-case optimization. No priority or experimental claim is made. [Numerical audit](Audit.md).

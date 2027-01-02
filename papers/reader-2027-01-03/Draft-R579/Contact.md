# How far does one two-state receiver fix the motion of its senders?

**R579 · A finite contact theorem · Daniel John Murray**  
[Matrix lemmas](Contact.lean) · [Compiler log](Contact-log.txt) · [Finite memory argument](EdgeBudget.lean) · [Its log](EdgeBudget-log.txt) · [Controls](contact.py) · [Results](contact.txt) · [Removing the silent part](Silent.md)

A receiver with two internal states has a natural quadratic rule for its first-order frequencies. Start with an arbitrary finite sender. Can a converter with a finite memory translate between different rules without limit? Under simultaneous conservation at a common contact we can answer after finitely many uses. The result permits correlations and a memory that never returns to its starting state. It upgrades the [two quadratic sectors comparison](Moving.md) in a different direction. Here only the receiving sector has a prescribed internal dimension.

## 1. The result

The record and the converter memory have finite complex Hilbert spaces. The memory has dimension $d$. The record includes both the sender and the receiver. For each real coordinate $p_i$ of a local parameter, let $B_i,D_i$ be Hermitian operators on the record and memory respectively. The same parameters must be available to both systems. Section 2 gives a dynamical source of the following assumption. At transfer $j$, a unitary $U_j$ commutes with **every** sum

$$
 G_i=B_i\otimes I+I\otimes D_i.
$$

For each of $d$ transfers, a fresh record in the same state $\rho$ arrives independently of the current memory. Earlier outputs are left alone. The reference marginal after one transfer is used at the next. Each output record lies with certainty in a fixed two-dimensional subspace $Q$ invariant under every $B_i$. It can have any state there, even entangled with the reference. Unitaries may vary with the step. Include all stores of the conserved quantities participating in the transfer. Selecting successful events or replacing a memory invalidates this count.

Subtract the receiver's drift $`\ell_i=\mathrm{tr}_Q(B_i)/2`$ from each $B_i$ on the **whole** record. Write the resulting operators as $A_i$ and $A(u)=\sum_i u_i A_i$. Define

```math
 q(u,v)=\tfrac12\mathrm{tr}_Q(A(u)A(v)).
```

This is a positive semidefinite real form of rank at most three, since the traceless Hermitian two-by-two matrices have real dimension three. Require at least two independent receiving directions, i.e. rank two or three. No norm has been assigned to the parameter space in advance.

Let $C$ be the smallest common invariant subspace of the $A_i$ containing the support of $\rho$. **There exists a single orthogonal projection $P$ on $C$ commuting with all its $A_i$ such that**

```math
 A(u)^2\big|_C=q(u,u)P\qquad\text{for every }u.
```

Thus, in the part the sender can reach, every active block has the same drift and the same directional splitting $\pm\sqrt{q(u,u)}$ as the receiver. The rest has drift alone. A fixed marginal support of the memory at the two ends already suffices in a single use. [A second argument](Silent.md) shows that if every output marginal is a pure receiving state, the silent part on $C$ disappears. It also gives a weaker condition on a single directional measurement. No assertion concerns untouched sectors.

## 2. Why a continuous exchange can conserve several quantities at once

Take a differentiable propagation family $T(p)=S(p)\otimes R(p)$ of unitaries near a common parameter $p=0$. For each use let the exchange $U_j(p)$ be continuous there and commute with $T(p)$ for all nearby parameters. These are physical hypotheses. A smooth family of labels need not have a Euclidean metric. The discrete graph or medium supporting such a family would still need to be derived. Set $U_j=U_j(0)$.

For a normal matrix $L$ with spectral projectors $P_\lambda$, write $\mathcal E_L(Z)=\sum_\lambda P_\lambda ZP_\lambda$. Compress $[T(p),U_j(p)]$ on both sides by the **same** $T(0)$ spectral projector. The compressed commutator with $T(0)$ vanishes for every $U_j(p)$. Subtract, divide by the coordinate increment and take the limit. As $U_j$ commutes with each projector, it commutes with the pinched derivative and with $T(0)^\dagger$. Consequently it commutes with

$$
 \mathcal E_{T(0)}(-iT(0)^\dagger\partial_i T(0)).
$$

Before compression the product rule gives a sum of two one-factor operators. In the first term the identity on the second factor forbids an off-diagonal entry between different reference eigenphases. Equality of the product phases then requires equality of the record phases. The second term works in reverse. Thus even accidental coincidences of product phases leave exactly $G_i$, with

$$
 B_i=\mathcal E_{S(0)}(-iS(0)^\dagger\partial_i S(0)),\qquad
 D_i=\mathcal E_{R(0)}(-iR(0)^\dagger\partial_i R(0)).
$$

For additive Hermitian families $H(p)\otimes I+I\otimes K(p)$ the same proof gives $\mathcal E_{H(0)}(\partial_i H)$ and $\mathcal E_{K(0)}(\partial_i K)$. The pinching matters. A massive wave can have zero first derivative at rest even when its high-momentum front is fast. This theorem only controls the indicated first-order operators at the contact. In particular, exchanging independently chosen momenta, or conserving only the mean of a quantity, is outside the hypotheses.

At a finite displacement $h$ along axis $i$, assume exact commutation at zero and write $`\delta(h)=\|[T(h),U(h)]\|`$. For the unitary family compression is contractive, and the same subtraction and triangle inequality give

```math
 \|[G_i,U(0)]\|\le
 \frac{\delta(h)+2\|T(h)-T(0)-hT'_i\|}{|h|}
 +2\|T'_i\|\,\|U(h)-U(0)\|.
```

This bounds a commutator. It gives no direct stability estimate for exact output support.

## 3. What a finite memory can absorb

Take any self-adjoint additive charge $X\otimes I+I\otimes Y$ commuting with all the transfers. Suppose $X$ restricted to the invariant receiving subspace has spectrum in $[L,R]$. Let $l,u$ be the lowest and highest eigenvalues of $X$ given positive probability by $\rho$. Let $a_j,b_j$ be the corresponding occupied endpoints of $Y$ on the memory after use $j$.

At input, independence means both extreme sums are attained with positive probability. At output, even an entangled state has no weight outside the sum of the two marginal intervals. Conservation of the full sum distribution implies

$$
 L+a_j\le l+a_{j-1},\qquad u+b_{j-1}\le R+b_j.
$$

If $u>R$, the $b_j$ strictly increase for $d$ steps in a set of at most $d$ levels. This is impossible. The lower edge works the same way. Unchanged memory support gives the two inequalities on the first use. [EdgeBudget](EdgeBudget.lean) formalizes the finite count, the telescoping version and the return case. The quantum-to-scalar reduction is a written proof.

An important detail is how to pass from one input to an entire subspace. Take any Hermitian Lie expression $X$ in the $A_i$, using real linear combinations and $-i$ times commutators. Form its counterpart $Y$ in the $D_i$. Their sum is conserved because mixed commutators vanish. Conjugate that sum by any product of exponentials of the centred additive generators. This preserves conservation, leaves the receiving subspace invariant on the record side and preserves its spectral bounds. The preceding argument applies to every such conjugate. Therefore the spectral subspace of $X$ for $[L,R]$ contains every rotation of the input support and hence its span $C$. This span equals the cyclic space by differentiation and finite-dimensional invariance. In particular **any Lie identity holding on the receiver holds throughout $C$**.

## 4. Recover the square without assuming it for the sender

Kernel directions of $q$ vanish on $Q$ and hence on $C$. Choose orthonormal directions in the quotient using $q$ itself. On $Q$ the centred matrices in these directions are orthogonal Pauli axes, by the traceless two-by-two characteristic identity and polarization. For any distinct two of them write $A,B$ for their restrictions to $C$. Section 3 gives

```math
 \|A\|,\|B\|\le1,\qquad [A,[A,B]]=4B,\qquad [B,[B,A]]=4A.
```

One must still recover a product identity from a Lie identity. Cyclicity of trace gives

```math
 \|AB+BA\|_F^2+4\mathrm{tr}(B(I-A^2)B)
 =\mathrm{tr}(B(4B-[A,[A,B]]))=0.
```

Both terms are nonnegative. Thus $AB+BA=0$, and substitution in the double commutators gives $A^2B=B$ and $B^2A=A$. Taking adjoints and multiplying gives $A^2=B^2$ and $A^3=A$. These are the [four formal matrix steps](Contact.lean). All axes therefore have one common square $P=P^2=P^\dagger$. It commutes with every axis. Polarization finishes the proof.

On its range, one axis has eigenvalues $\pm1$ and the next maps their eigenspaces unitarily onto each other. Pair an orthonormal basis of one with its image. In rank three the receiving identity $-i[A,B]=\pm2A_3$ transfers too, fixing the orientation. On the complementary subspace every centred generator vanishes. Rank one would have no second axis for this argument.

## 5. A real exception, and the extra reading that closes it

Take three states on each factor, one silent label 0 and a Pauli doublet. Swap the two silent labels together, $|0,0\rangle$, with the normalized antisymmetric two-qubit singlet. Also exchange $|0,v\rangle$ with $|v,0\rangle$ for each doublet basis vector $v$. Fix the orthogonal complement. This unitary commutes with every additive axis. Both singlet and double-silent vector carry zero total charge. The two single-doublet spaces carry identical actions. Taking both propagation factors to be $\exp(iA(p))$ realizes a continuous family with this constant exchange.

A silent input gives a maximally mixed receiving doublet on every use. A reference initially silent alternates between silent and mixed doublet. A half-and-half initial mixture even returns its marginal exactly. The joint state retains correlations. [The controls](contact.txt) include this example, a scaled spin-one obstruction, 100 coincident-phase checks and 90 nonzero finite-displacement residuals.

For a specific axis, [Silent](Silent.md) proves that nonzero silent input mass and $m$ mixed sign outputs require at least $2m+1$ memory levels **if** the outgoing sign and reference reading are independent at each step. For pure output states this factorization is automatic and a generic common axis makes every step mixed. In that case $P=I_C$. This is where the quantum measurement branch matters. Looking only at two marginal histograms cannot establish independence.

## 6. Boundary of the result

What comes out is the receiver's quadratic law on the reachable active space. What goes in is a two-state receiver, simultaneous conservation, fresh independent inputs and successful transfer. A web supporting several mutually incompatible wave prescriptions need not admit such converters. Establishing or refuting their necessity in a self-maintaining observer is the next physical question. The result does not select a global dimension, a metric for all modes, a rest term, gravity or the other laws of nature.

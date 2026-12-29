# When the best operation is forced

**R378 · Consequence of the sharp quantum bound · Written proof for review**

[Definitions and main theorem](Quantum.md) · [Finite checks](unique.py) · [Output](unique.txt)

Work in even dimension with the skew form $V^T=-V$. Use the paired instruments, normalized Hilbert space norm and trace preparation of Quantum.md. The gap is an arbitrary bistochastic CP channel. Require $p_m\le 2^{-m}$ for all paired instruments at **one fixed length** $m\ge2$.

**Result.** For $m\ge3$, attaining the maximum entanglement fidelity $1/(d+2)$ forces the entire channel

```math
 C=C_0,\qquad C_0(X)=(I\mathrm{Tr}\,X+X+JX)/(d+2).
```

At $m=2$ the same optimum admits genuinely different channels. For ordinary conjugation in place of the skew reversal, uniqueness fails even at all lengths, for example by dephasing in different real orthonormal bases. The result concerns an optimum under an imposed reliability requirement. No principle in this proof says that nature must optimize this task.

## 1. What two votes force

Write $H=JC$, $`S=(H+H^*)/2`$. From the rank-one test (2) in Quantum.md, $S\ge0$. Indeed all traceless Hermitian directions can be scaled to contractions, the identity is fixed, and the maps preserve Hermitian matrices. The trace and swap inequalities at the optimum force

```math
 \mathrm{Tr}_{\rm op}(P_- C)=0,\qquad
 \mathrm{Tr}[(I-W-2|\Omega\rangle\langle\Omega|/d)Z]=0.
```

The first gives $`\mathrm{Tr}_{\rm op}(P_- S)=0`$, hence $S$ annihilates every odd direction. The second gives support of the Choi matrix $Z$ entirely in the positive space of $W$ plus the single line through $\Omega$. In column vectorization $|L\rangle=(I\otimes L)\Omega$ we have $W|L\rangle=-|JL\rangle$. Thus every Kraus matrix is of the form $L_i=\lambda_i I+D_i$, $J D_i=-D_i$, for a decomposition $C(X)=\sum_i L_i X L_i^\dagger$.

Define $`\bar C=(C+J C^* J)/2=JS`$. The Kraus matrices for $`J C^* J`$ are $J L_i$. Averaging cancels the cross terms between $I$ and $D_i$. In particular $\bar C$ is bistochastic CP and
$$
 \bar C=C_{\rm odd}+\left(\sum_i|\lambda_i|^2\right)\mathrm{id},
 \qquad C_{\rm odd}(X)=\sum_i D_i X D_i^\dagger .
$$
The coefficient of identity is $F_e(C)$ since each $D_i$ has trace zero. Since $S$ is self-adjoint and kills the odd subspace, $J\bar C=\bar C$ and $\bar C J=\bar C$.

## 2. A symmetry conflict

The Choi difference of $\bar C-C_0$ is supported on the positive space of $W$ alone. The $\Omega$ components agree and the cross terms vanish for both. Rotate the output of this difference by $V^\dagger$. Its Choi array $D_{ab,cd}$ is now supported on the symmetric tensors, so it is symmetric under $a\leftrightarrow b$ and under $c\leftrightarrow d$. Conjugation by the real $V^\dagger$ commutes with $J$. Evenness of the output therefore says
$$
 D_{ab,cd}=\sum_{k,l}V_{bk}V_{dl}D_{al,ck}.
$$
Form $T_{abef}=\sum_{c,d}D_{ab,cd}V_{ce}V_{df}$. This change of indices is invertible. The tensor is symmetric in its first two indices. But substituting the last identity, using $V^T V=I$ and $V^T=-V$, gives
$$
 T_{abef}=\sum_{c,k} D_{af,ck}V_{ce}V_{bk}=-T_{afeb}.
$$
In permutation notation $(12)T=T$ and $(24)T=-T$. Their product is a three-cycle, so cubing the product gives both $T$ and $-T$. Consequently $T=0$ and $\bar C=C_0$.

The only possible remaining term is
$$
 C(X)-C_0(X)=M X+X M^\dagger,\qquad M=\sum_i\bar\lambda_i D_i.
$$
Unitality gives $M^\dagger=-M$, so the term is a commutator. Also $JM=-M$ and $`\mathrm{Tr}\,M=0`$.

## 3. What a third vote can see

For any odd Hermitian $f$, $Sf=0$. We show that the guarantee at any fixed $m\ge3$ forces $Hf=0$. Otherwise, on the Hilbert space of matrices let
$$
 \Pi=|e\rangle\langle e|,\quad R_t=\Pi+t(I-\Pi),\quad
 B=|f\rangle\langle e|-|e\rangle\langle f|,\quad A_\epsilon=R_t/2+\epsilon B.
$$
Here $I$ in $I-\Pi$ is the identity operator on matrices. Put $K_\pm=(R_t/2\pm\epsilon B)J$. These maps have the required pairing. Their sum is bistochastic. For $`0<t<1/(d+1)`$ the Choi matrix of $R_tJ$ is $(1-t)I/d+tW>0$. Both maps are therefore CP for sufficiently small real $|\epsilon|$, since the perturbation preserves Hermiticity.

Expand $\langle e,A_\epsilon H A_\epsilon\cdots H A_\epsilon e\rangle$ about zero. The constant term is $2^{-m}$ and the first derivative vanishes. The quadratic coefficient is
$$
 -2^{-(m-2)}\sum_{k=1}^{m-1}(m-k)t^{k-1}\langle f,H^k f\rangle .
$$
Two insertions a distance $k$ apart admit $m-k$ positions. Between them $H$ preserves the orthogonal complement of $e$, and every intermediate $R_t$ there acts by $t$. The minus sign comes from $`B^*=-B`$. The $k=1$ term vanishes. As $`H^*f=-Hf`$, the $k=2$ contribution to the coefficient is $`2^{-(m-2)}(m-2)t\|Hf\|^2`$. Here $\langle f,Hf\rangle$ is real by Hermiticity. In fact for $k\ge2$,
$$
 \langle f,H^k f\rangle=-\langle Hf,H^{k-2}Hf\rangle .
$$
Since $H$ contracts, summing a geometric bound on the remaining terms gives a quadratic coefficient at least

```math
 2^{-(m-2)}(m-2)t\frac{1-2t}{1-t}\|Hf\|^2 .
```

This is positive throughout the allowed interval of $t$. Fix any such $t$ and choose $|\epsilon|$ small and nonzero. The resulting probability is larger than $2^{-m}$, a contradiction.

Thus $C$ annihilates all odd directions, as does $C_0$. The difference $[M,\cdot]$ must vanish there. Odd Hermitian directions include each of the three Pauli matrices on each individual two-dimensional site. Commutation with these forces $M$ block diagonal, scalar on each site, because these matrices and their squares generate all single-site matrix units. Commutation with the odd off-diagonal pair matrices in Quantum.md forces the scalars equal. Trace zero gives $M=0$.

## 4. A genuine two-vote ambiguity

Choose a nonzero traceless anti-Hermitian odd $M$, for instance $i$ times a single-site Pauli matrix. For real $\alpha$ let $C_\alpha=C_0+\alpha[M,\cdot]$. The Choi perturbation is the Hermitian cross term $|M\rangle\langle I|+|I\rangle\langle M|$ on the support of the original Choi matrix. Hence small nonzero $\alpha$ preserve CP, unitality, trace and entanglement fidelity. The superoperator $[M,\cdot]$ is skew-adjoint and commutes with $J$ by order reversal and $JM=-M$. So the symmetric part of $JC_\alpha$ is $JC_0\ge0$.

For any paired instrument let $A=K_+J$ and write $A e=e/2+h$. The identity $`(A+A^*)e=e`$ gives $`A^*e=e/2-h`$ and $h\perp e$. Therefore
$$
 p_2=1/4-\langle h,H h\rangle\le 1/4.
$$
All these channels pass the two-vote requirement. Section 3 separates every small nonzero perturbation at every longer fixed length. In dimension two, the unique channel from three votes onward is complete depolarization.

The tensor argument, support conditions and perturbation proof are written mathematics. The accompanying checks exercise the identities on small finite examples. The word “unique” applies to the channel at the specified optimum. It leaves open the implementation, the physical origin of the symmetry and why the optimum would be selected.

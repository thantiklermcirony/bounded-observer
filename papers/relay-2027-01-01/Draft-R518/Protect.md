# What must a physical step preserve?

**Daniel John Murray · Bounded Observer R518 · Written theorem for review**

[Four preparations](Four.md) · [Numerical checks](protect.py) · [Results](protect.txt) · [Clock implication](Clock.md) · [Dependencies](Kernels.md)

A system is tested beside a reference. We have no promise that the step acts only on the system. Can we discover that it must do so from a small number of unaltered readings?

## 1. A sharp inequality for an imperfect reference

Use the complex four-level sector obtained in [Four](Four.md) or any separately justified copy. Choose a factorization of its four coordinates into a reference and a system, each with two levels. This is a calibration choice. The four sources alone do not select a preferred partition or two separated laboratories.

Let $\Phi$ be any linear positive trace-preserving map on the four-level states. This means every allowed input gives a valid output and hidden random mixtures are respected. We do **not** assume complete positivity, a local action, absence of interaction or reversibility. Define the reduced step

```math
T(A)=\mathrm{Tr}_R\Phi(I/2\otimes A) .
```

For each reference axis $i=X,Y,Z$ use its two rank-one projections $P_{i,s}=(I+s\sigma_i)/2$. Prepare either sign $s$ fairly with system $I/2$. Apply the step and read the reference along the same axis. Let
$$
\ell_i=\tfrac12\sum_{s=\pm1}\mathrm{Tr}\left[(P_{i,-s}\otimes I)\Phi(P_{i,s}\otimes I/2)\right],\qquad L=\ell_X+\ell_Y+\ell_Z.
$$
These are probabilities of a wrong sign. A projective detector is optional in the model. The probability for each input is twice the comparison mean against the opposite normalized probe $P_{i,-s}\otimes I/2$ in a unit trace chart. Multiply that mean by $2\tau$ for the scaled chart of [Four, Section 6](Four.md). The sign of the comparator itself is a different random variable.

Define the normalized Choi matrix $J_T=(\mathrm{id}\otimes T)(|\Omega\rangle\langle\Omega|)$, with $|\Omega\rangle=(|00\rangle+|11\rangle)/\sqrt2$. This is a diagnostic computed from the reduced map. It need not be the state actually produced by $\Phi$ on a Bell input.

**Theorem.**
$$
\boxed{\lambda_{\min}(J_T)\ge-L/2.}
$$
The coefficient is sharp. If the reference direction and its sign are chosen uniformly, the average error is $L/3$. The degree to which $J_T$ can have a negative eigenvalue is at most **one and a half times** this observed error probability. At zero error, the original joint map itself equals $\mathrm{id}\otimes T$ and $T$ is completely positive. Two perfect axes alone do not force either conclusion.

The input domain matters. If an ambient comparison model has more records, embed a density matrix $A$ as $A/\tau$ in the chosen corner. Orthogonally project the physical output back onto the corner in $G$ and multiply by $\tau$. This produces a positive matrix because it pairs nonnegatively with every positive corner test. Its trace is the pairing of the original output with the corner unit, at most one by positivity against the complementary idempotent. A retention score of one on $I_4/4$ suffices for trace preservation of this projected map on the whole corner. Indeed the missing trace is a nonnegative linear functional vanishing on an interior state. In this case the theorem concerns the projected map. To iterate the same reduced step physically one must reprepare the reference and the visible record or check that hidden outputs cannot change later uses. No arbitrary outside action has been fixed.

## 2. Three readings and a positive map

For an input matrix $A$ define

```math
S_i(A)=\mathrm{Tr}_R[(\sigma_i\otimes I)\Phi(\sigma_i/2\otimes A)],\qquad E_i=(T-S_i)/2 .
```

Expanding the reference projectors shows

```math
E_i(A)=\tfrac12\sum_{s=\pm1}\mathrm{Tr}_R[(P_{i,-s}\otimes I)\Phi(P_{i,s}\otimes A)].
```

Thus each $E_i$ is a positive map and $`\mathrm{Tr}\,E_i(I/2)=\ell_i`$. In particular $E=(E_X+E_Y+E_Z)/3$ is positive with $`\mathrm{Tr}\,E(I)=2L/3`$.

For analysis, rotate the reference before the map and undo the rotation afterwards. Average over the 24 proper signed permutations of its three axes. Each conjugation preserves positivity. The four diagonal sign choices kill couplings between distinct Pauli labels, including the identity. The permutations average the remaining three diagonal coefficients. The resulting positive map $\Psi$ acts by
$$
\Psi(I\otimes A)=I\otimes T(A),\qquad
\Psi(\sigma_i\otimes A)=\sigma_i\otimes(T-2E)(A).
$$
This averaging is an algebraic construction. There is no assumed ability to turn the reference with physical gates.

Since the Bell projector is $(I\otimes I+\sum_i\sigma_i\otimes\sigma_i^{\mathsf T})/4$, evaluating $\Psi$ on it gives
$$
J_T=\Psi(|\Omega\rangle\langle\Omega|)+2J_E-\tfrac12 I\otimes E(I).
$$
The first term is positive. The only task is to bound the last two terms for a positive map $E$.

## 3. Where the factor one half comes from

Put $M=E(I)$. For any unit test vector, choose its Schmidt bases and nonnegative coefficients $x,y$ with $x^2+y^2=1$. In the reference basis $r_0,r_1$ the blocks of $2J_E$ are $E(|\bar r_i\rangle\langle\bar r_j|)$. In the output basis $u_0,u_1$ set $A^2=\langle u_0,Mu_0\rangle$ and $B^2=\langle u_1,Mu_1\rangle$, taking nonnegative square roots.

The diagonal blocks are positive. The relevant off-diagonal entry is bounded in modulus by $AB$. For clarity, write the norm-one input matrix unit as the average of two unitaries, using the two off-diagonal basis swaps with opposite signs on the reverse entry. For any unitary spectral expansion $\sum_j z_j Q_j$, positivity of $E(Q_j)$ bounds the modulus of each matrix entry between $u_0,u_1$ by the geometric mean of the two corresponding diagonals. Sum and apply scalar Cauchy–Schwarz, using $\sum_j E(Q_j)=M$ and $|z_j|=1$. This proves the bound even when $M$ is singular.

The maximum possible negative contribution is therefore bounded by
$$
\tfrac12 x^2 A^2+\tfrac12 y^2 B^2+2xyAB
\le\tfrac34(A^2+B^2)=L/2 .
$$
Four times the slack in this inequality is $(xA-yB)^2+3(xB-yA)^2$. The [Lean certificate](Certificate.lean) checks this scalar step. Testing every unit vector proves the theorem.

**Sharp family.** With probability $p$ transpose the entire joint matrix in the chosen product basis, otherwise leave it alone. This is a positive trace-preserving alternative in the model. It protects $X,Z$ perfectly and flips the $Y$ sign with probability $p$. Hence $L=p$. The reduced Choi matrix is $`(1-p)|\Omega\rangle\langle\Omega|+p\,\mathrm{SWAP}/2`$. Its antisymmetric eigenvalue is exactly $-p/2$ and all other eigenvalues are nonnegative. This realizes the bound for every $0\le p\le1$. Transposition is a mathematical alternative to a physical channel on arbitrarily extended inputs. It is not proposed as a laboratory gate.

A direct error correction for a model fit follows. With $\mathcal D(A)=\mathrm{Tr}(A)I/2$, the map
$$
T_{\rm safe}=\frac{T+2L\mathcal D}{1+2L}
$$
is trace preserving and has a positive Choi matrix since $J_{\mathcal D}=I_4/4$. It is completely positive by [Choi's criterion](https://doi.org/10.1016/0024-3795(75)90075-0). The sharp family shows that no smaller uniform coefficient than $2L$ works for this particular repair when $0\le L\le1$. The operation itself has not been repaired experimentally.

## 4. Why zero error forces the original joint action

Section 3 covers the reduced map. We now return to the original $\Phi$, before any averaging. Its adjoint $H$ on observables is positive and unital. If $\ell_i=0$, both nonnegative wrong-sign probabilities vanish. The effect $H(P_{i,+}\otimes I)$ lies between zero and identity. Its negative-sign diagonal block has trace zero, and the positive-sign diagonal block of its complement has trace zero. Both blocks vanish by positivity, which also kills the off-diagonal blocks. Thus $H$ fixes $\sigma_i\otimes I$.

For a unital positive map, $H(B^2)\ge H(B)^2$ for Hermitian $B$. To see this expand $B=\sum_j b_j Q_j$, put $D=H(B)$, and sum the positive matrices $(b_j I-D)H(Q_j)(b_j I-D)$. This gives the difference. Apply the inequality to $B+tA$ with $A$ a fixed reference contrast. Since $A^2=I$, the quadratic term in $t$ vanishes. Positivity against every vector for all real $t$ makes the linear coefficient zero, so
$$
H(A\circ B)=A\circ H(B).
$$

Expand each joint observable as four system coefficients on $I,X,Y,Z$ of the reference. Multiplication by $X$ in the Jordan sense swaps the $I,X$ coefficients and sets the other two to zero. The analogous rules hold for $Y,Z$. Commuting with the $X,Z$ rules forces $H$ to act by $(F,F,G,F)$ on these four slots. Commuting also with the $Y$ rule makes $G=F$. [Memory.lean](Memory.lean) checks these two reductions with the specified multiplication as input. Taking the adjoint gives $\Phi=\mathrm{id}\otimes T$. Complete positivity of the qubit step follows either from Section 3 or by evaluating this original action on the Bell projector.

Conversely every ordinary quantum channel on the system extends in this way and has zero loss. Thus the admissible reduced steps of the calibrated four-level model with a perfectly preserved reference are exactly the qubit channels. This identifies a class of dynamics. Nothing here selects one Hamiltonian, a particular clock or the decomposition of the four levels in nature.

## 5. What could be ruled out

A lower confidence bound on a negative Choi eigenvalue's magnitude larger than half an upper confidence bound on $L$ would contradict the joint assumptions. To avoid fitting and testing the same noise one can preselect a unit vector and measure its Choi expectation by preparing known system inputs, as in [the trial design](Trial.md). The criterion checks a support, a common operation and a calibration together. A violation would first call for an investigation of those conditions. Ordinary completely positive dynamics already obey the inequality.

[Related work](Prior.md) · [An alternative with weaker comparisons](Rival.md) · [Clock consequences](Clock.md)

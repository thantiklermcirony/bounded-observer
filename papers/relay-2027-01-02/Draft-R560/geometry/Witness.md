# A locally stable one-coordinate impostor for the five-door test

**R560 · 2 January 2027 · Local referee calculation · [D] Written proof with an integer interval check. Independent review pending.**

[Standard-library check](witness.py) · [Transcript](witness.txt)

The shared notes *Why order leaves no mark* and *Where the matter comes from* report small systems in which several short traces nearly vanish. The operative tests are in spin_longer.look and the final line of far_spin.py. Here every one of those traces, even the worst in every column, is ideal. The phase arrangement nevertheless has a persistent relation between different tally words. At eleven records this arrangement is also a **strict local minimum modulo continuous symmetries** for the action in far_spin.py. This statement concerns the action. It gives no Gibbs frequencies, no claim of a global minimum and no verdict on the actual trajectories in the notes.

## 1. The test that passes too easily

Let $Z$ have the $`q`$th roots of unity on its diagonal, once each. Set $U_i=Z^{a_i}$ with

$$
(a_0,a_1,a_2,a_3,a_4)=(0,1,2,4,7).
$$

Use $q=11,13$ or any $q\ge15$. The six-step loops are identities. Normalized squared traces of a power of $Z$ are one if the exponent vanishes modulo $q$ and zero otherwise. No pair difference or doubled difference vanishes. The ten sums of two **distinct** exponents are 1 through 9 and 11, all distinct modulo $q$. Thus the one-step, doubled-step and four-distinct-door mixed tests vanish, even in the worst case. At 12 and 14 records the doubled test need not vanish.

But the two distinct one-step returns $U_1U_0^\dagger$ and $U_2U_1^\dagger$ are equal. The omitted mixed word $U_1U_0^\dagger U_1U_2^\dagger$ has normalized squared trace 1. More generally the increments include all integers from −7 to 7, allowing an idle step. After at most $r$ returns the number of distinct matrices is exactly $\min(q,14r+1)$. Their normalized trace Gram matrix has this rank. Retaining the intermediate block changes the count by at most a constant factor. Even as $q$ grows, only one independent coordinate survives. This is a loss of distinguishable tallies under the criterion in *A list or a tally*. It does not refute that note's theorem assuming distinct tallies are distinguishable.

At the original size $q=8$ take $(0,1,2,3,5)$. The six-step score is 1. Mean near, twice and mixed are $0,1/10,2/15$. This passes the actual mean cutoffs. Its worst values reveal problems. No stability claim is made at eight.

**Replacement test.** First add all words with one repeated outward or inward index. Then form the Gram matrix of normalized return words up to a declared radius, or bound its smallest eigenvalue on one representative per distinct tally. Test order sensitivity separately. At a single return the idle and 20 nonzero formal tallies already require 21 dimensions for linear independence. Commuting $q\times q$ unitaries span at most $q$ diagonal coordinates in their common basis. A phase fold at $q=8$ cannot realize this exact orthogonality target. Report rank, resolution and size scaling separately. A low average overlap alone is insufficient.

## 2. Exact action used for the stability statement

Fix $q=11$, $\beta=3q=33$, multiplicity one, mass-squared regulator $\mu=1/20$, reach 3 and depth 1. Use the five regular simplex spin tables $\Gamma_i$ of spin_holds_it.tables(5), unmarked. These are unit quaternions in the complex two-dimensional representation, with real coefficient vectors of Gram matrix $(5I-\mathbf1\mathbf1^T)/4$. Set
$$
T_i=U_i\otimes\overline{U_i},\quad P=\sum_i T_i,\quad M=\sum_i\Gamma_i\otimes T_i,\quad h=3/25,
$$

```math
Q=\begin{pmatrix}
I_2\otimes(2I-hPP^\dagger)&M\\
M^\dagger&-I_2\otimes(2I-hP^\dagger P)
\end{pmatrix},\quad
g=\mathrm{diag}(I,-I),\quad K=\mathrm{sign}(Q),\quad C=(2+\mu)I+gK+Kg.
```

The action is

```math
-\beta\sum_{i<j<k}\mathrm{Re}\,\mathrm{tr}(U_iU_j^\dagger U_kU_i^\dagger U_jU_k^\dagger)
-\tfrac12\log\det C .
```

The independent per-door phases and the common left and right unitary basis changes leave this invariant. Simultaneous conjugation by diagonal matrices fixes the example. The Hessian therefore separates into a diagonal sector and independent sectors for unordered pairs of distinct record indices, since distinct pairs carry distinct characters up to conjugation. Simultaneous cyclic permutation of record indices preserves the example after individual door phase adjustments. Gradient components in any one door's diagonal sector are therefore all equal and sum to zero. Off-diagonal gradient components vanish by the diagonal symmetry. This proves stationarity once smoothness is established.

In the record matrix basis $E_{uv}$, all $T_i$ act diagonally. With $\theta_i=2\pi (u-v)a_i/11$, write $z_i=e^{i\theta_i}$ and $p=\sum_i z_i$. Every nonzero residue occurs twice among the twenty ordered differences of the exponents. Hence $|p|^2=3$ at $u\ne v$, while at $u=v$ it is 25. Write $D$ for the diagonal record subspace and $A$ for its complement, extended across spin and block factors. On $D$, $M=0$, $Q=-g$, $C=\mu I$. On $A$ the upper scalar in $Q$ is $w=2-h|p|^2=41/25$. Since $Q^2$ there has diagonal blocks $w^2 I+MM^\dagger$ and $w^2 I+M^\dagger M$, the absolute spectral gap is at least $41/25$ on $A$ and 1 overall. Also $`C|_A\ge(2+\mu)I`$. Smoothness follows.

## 3. Certificate in the phase sector

At a general diagonal configuration replace $\theta_i$ by the difference of phases in the two records. For a single ordered record pair, the squared singular values of $\sum_i z_i\Gamma_i$ are

$$
s_\pm=b\pm\sqrt{b^2-|c|^2},\qquad
b=(25-|p|^2)/4,\qquad c=(5\sum_i z_i^2-p^2)/4 .
$$

Indeed $b$ is half the squared Frobenius norm, and $c$ is the determinant from the quaternion coordinate squares. Its action contribution for this pair is

$$
F(\theta)=-\sum_{\pm}\log\left(2+\mu+\frac{2w}{\sqrt{w^2+s_\pm}}\right).
$$

The two blocks have identical singular spectra, canceling the factor $1/2$. Six-step rings cost a constant on diagonal configurations. Recordwise common shifts allow fixing door 0. Independent door phases remove record-constant modes. Write $H_d$ for the Hessian of $F$ in the other four coordinates at difference $d=1,\ldots,10$. Summing the squared differences of phase perturbations over ordered pairs gives the mode-$`k`$ Hessian

$$
\sum_{d=1}^{10}2(1-\cos(2\pi kd/11))H_d .
$$

The script uses jets with value, first and second derivative, recovers mixed entries by polarization, and encloses each quantity in base-$`10^{24}`$ outward-rounded integer intervals. It uses Machin's identity with alternating-series bounds for $\pi$, alternating trigonometric remainders after reduction into $[-\pi,\pi]$, and integer square roots. For every nonconstant mode, subtracting $I/10$ still gives four positive elimination pivots. Thus the phase Hessian is positive definite in these coordinates.

## 4. Transverse stability

Fix one record pair $u\ne v$. Let $U_i(t)=e^{itB_i}U_i$ with $B_i$ Hermitian supported in the $uv,vu$ entries, $`(B_i)_{uv}=k_i`$ and $\sum |k_i|^2=1$. Common left and right changes generate the two complex directions $\mathbf1,z$. Work on their orthogonal complement. The gradient vanishes, so symmetry directions are in the Hessian kernel.

For a triple $i,j,l$, the outgoing off-diagonal entry of the derivative of its six-step loop is $i_{\rm imag}$ times
$$
\frac{(z_j-z_l)k_i+(z_l-z_i)k_j+(z_i-z_j)k_l}{z_j}.
$$
At an identity loop the negative real trace has second derivative equal to the derivative's squared Frobenius norm. Summing squared three-row minors of $[\mathbf1,z,k]$ by Cauchy–Binet therefore gives ring curvature $2\beta(25-|p|^2)=1452$.

Here is a uniform bound on how much matter can lower that value. Write $`\|\cdot\|_1,\|\cdot\|_F,\|\cdot\|`$ for trace, Frobenius and operator norms. The second derivative of the negative half log determinant is

$$
\tfrac12\mathrm{tr}(C^{-1}C'C^{-1}C')-\tfrac12\mathrm{tr}(C^{-1}C'').
$$

The first term is nonnegative. On $A$ the absolute contribution of the second term is bounded by $`\|K''\|_1/(2+\mu)`$ using the anticommutator in $C$. On $D$, twice differentiating $K^2=I$ and using $`K|_D=-g`$ gives $`\mathrm{tr}_D(gK'')=\mathrm{tr}_D((K')^2)`$. The corresponding bound is $`\|K'\Pi_D\|_F^2/\mu`$.

Let $X_i=B_i\otimes I-I\otimes\bar B_i$. Then $T_i'=i_{\rm imag}X_iT_i$, $T_i''=-X_i^2 T_i$. The choices $k\perp\mathbf1,z$ give $P'\Pi_D=\Pi_DP'=0$. Indeed the first product sees $\sum_i B_i$ in the commutator on a diagonal matrix. The second sees $\sum_i\bar k_i z_i$ and its conjugate on the sole off-diagonal pair that can reach the diagonal. Thus $`Q'_{DD}=0`$ and only $M'$ and its adjoint contribute to $`Q'_{AD}`$.

The Gram matrix of the spin tables for the Frobenius product is $(5I-\mathbf1\mathbf1^T)/2$. Thus for any matrices $Y_i$,

```math
\left\|\sum_i\Gamma_i\otimes Y_i\right\|_F^2\le (5/2)\sum_i\|Y_i\|_F^2.
```

Both $`\sum_i\|\Pi_A T_i'\Pi_D\|_F^2`$ and its reversed counterpart equal 4 by applying the commutators to the two affected diagonal basis matrices. Hence $`\|Q'_{AD}\|_F^2\le20`$. Differentiating the matrix sign in the eigenbasis of $Q$ multiplies each entry by the divided difference, zero within each sign and at most $2/(1+41/25)$ across signs between these two sectors. This follows directly by differentiating $KQ=QK$ and $K^2=I$. Consequently

```math
\|K'\Pi_D\|_F^2 \le20\left(\frac{2}{1+41/25}\right)^2 .
```

For the other bound, put $`L=\sum_i\|X_i\|_F^2=4q=44`$ by tracelessness. We have $`\|P'\|_F^2\le 5L`$ and $`\|P''\|_1\le L`$. Since $P'$ is supported on $A$ and $`\|P|_A\|=\sqrt3`$, each differentiated $PP^\dagger$ or $P^\dagger P$ has Frobenius norm at most $`2\sqrt3\|P'\|_F`$. Each second derivative has trace norm at most $2\cdot5L+2\cdot5L$ using $`\|P\|=5`$. The spin estimate above and $`\|\Gamma_i\|_1=2`$ give $`\|M'\|_F^2\le(5/2)L`$ and $`\|M''\|_1\le2L`$. Combining the two blocks and two spin components yields

```math
\|Q'\|_F^2\le5L+4(2h)^2\,3(5L),\qquad
\|Q''\|_1\le4L+4h(10L+10L).
```

Finally integrate the resolvent representation of the sign, $\pi^{-1}\int_{-\infty}^\infty(Q+itI)^{-1}dt$ with symmetric limits. This representation follows on each real nonzero eigenvalue by elementary integration. At the point in question the resolvent norm is at most $(1+t^2)^{-1/2}$. Twice differentiating under the integral gives terms with two resolvents and $Q''$, and two copies of the product with three resolvents and two $Q'$ factors. A local gap makes the differentiated bounds integrable. By the trace norm product inequality,

```math
\|K''\|_1\le\|Q''\|_1+(4/\pi)\|Q'\|_F^2.
```

The supplied rational check uses $4/\pi<4/3$. The combined loss from the two sectors is **below 800**. Each transverse unit direction in the chosen complement has curvature **above 652**. Together with the phase certificate this proves a strict local minimum transverse to the continuous symmetry orbit. A local chart follows from the inverse function theorem using symmetry coordinates for the orbit directions and the stated complement.

## 5. Meaning and reproducibility

Run **python -B witness.py** in this folder with Python 3.10 or later. The integer output is [here](witness.txt). The script checks trace arithmetic, phase Hessian intervals and the final rational estimates. The reduction, stationarity and norm inequalities are written proofs. There is no Lean or experimental certification of this claim.

This finite minimum shows why testing more than the original means matters. Size 11 itself saturates in one return. At larger sizes the same family still passes the trace tests and grows linearly before saturation. No claim is made that the minimum stays stable for growing $q$, that the family dominates the measure, or that the Hamiltonian Monte Carlo runs visited this particular arrangement. The next test is to sample the missing repeated-index words and the rank of the actual return Gram matrix as record count increases. Classes of nearly identical words at finite resolution must be reported separately from exact linear dependence.

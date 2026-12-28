# How long can a finite clock imitate fresh noise?

**Daniel John Murray · Bounded Observer · R347 · An exact distance for adaptive experiments**

[Study guide](README.md) · [Detection horizons](Horizon.md) · [Exact checks](capacity.py) · [Report](capacity.txt)

A fresh fair phase choice either leaves a two-state system alone or reverses the sign of its occupied component. Ignoring the choice removes the coherence between the two occupations. Imagine asking the same finite apparatus to imitate a new, independent choice on every call, while an observer keeps whatever records it wants.

A clock of three qubits initially in a pure state can do this perfectly for three calls. A maximally mixed three-qubit clock can last six. On the next call even the best possible apparatus in either class has a test whose probability differs from the target by at least one half. Further calls give an exact error curve.

## 1. What is optimized

On every call the signal controls one fixed unitary pair $U_0=B$ and $U_1=BW$ on an inaccessible clock of dimension $d$. Its initial state $\rho$ has rank $r$ and is independent of the experimenter. The apparatus has no other memory, reset, incoming randomness or accessible purification. The signal is retained by the experimenter after each call. Clock dimension and rank count the available source, not the observer's equipment.

The target is independent complete dephasing on each binary signal. The experimenter may supply a new signal, retain arbitrary coherent records, change operations in light of outcomes, and make a joint final decision. Include all outcomes, including failures, in the decision statistics. Let $D_n$ be the largest absolute difference in the probability of one final event over all such experiments using $n$ calls. Equivalently it is the largest output trace distance, using the convention with factor $1/2$. Equal prior odds give best decision success $(1+D_n)/2$.

**Theorem.** For $d=2^m$ and $1\le r\le d$,

```math
\inf_{B,W,\rho:\,\mathrm{rank}\rho=r}D_n
=\max\{0,1-dr/2^n\}.
```

The infimum is attained. If $r=2^t$ a **single fixed apparatus and preparation** attain the curve for every $n$. The more general assertion allows the rank-$`r`$ spectrum to be chosen for the target horizon. For other dimensions the lower bound still holds.

The order of optimization matters. The observer can design a test for the proposed device. The formula does not assert the existence of one fixed binary decision that is optimal against every unknown machine. It also compares with independent phase choices specifically. Imitating a correlated classical timing process is a different question, treated in [Horizon](Horizon.md).

## 2. The unavoidable shortage of states

Write $N=2^n$ and let $x$ be a binary string indexed from zero. The conditional clock product is

$$
L_x=U_{x_{n-1}}\cdots U_{x_0},\qquad
G_{xy}=\mathrm{tr}(L_x\rho L_y^\dagger).
$$

This is a positive matrix with diagonal one. Its rank is at most $dr$ because the columns of $L_x\sqrt\rho$ only need to act on the $r$-dimensional input support. The target has $G=I_N$, since two different strings disagree at some independently dephased call.

Feed $n$ fresh balanced binary superpositions through the calls and keep all outputs coherently. The two resulting states are $G/N$ and $I_N/N$. Projecting onto the support of the first gives probability one under the clock and at most $dr/N$ under the target. This proves the universal lower bound. It uses the dimension of the whole history space reached by the probe, even when single-call observations look exactly right.

A refinement will be useful. If the nonzero eigenvalues of $\rho$ are $\lambda_i$, the probe output is a mixture of states of rank at most $d$, one per initial eigenvector. Project onto the joint support of the terms with $\lambda_i>d/N$. This proves

```math
D_n\ge \sum_i(\lambda_i-d/N)_+ .
```

## 3. Why an adaptive observer cannot exceed a positive-matrix bound

Dilate the observer's operations into isometries retaining outcomes in extra records. Insert the two signal projectors at every call in the expansion of the total product. Each path $x$ contributes an observer vector $v_x$ tensored with its clock amplitude. The same vectors apply to either source. The output after removing the clock takes the form

$$
\sigma(G)=\sum_{x,y}G_{xy}|v_x\rangle\langle v_y|=VGV^\dagger.
$$

The vectors may overlap. They include all feedback, unobserved apparatus records and branch amplitudes. Discarding any final records cannot increase distinguishability. In particular, for any normalized observer strategy, $`\mathrm{tr}\,\sigma(G)=\mathrm{tr}\,\sigma(I_N)=1`$.

If $I_N\ge \alpha G$ for $0\le\alpha\le1$, then $\sigma(I_N)\ge\alpha\sigma(G)$. The target contains a common positive part of mass $\alpha$, so the trace distance is at most $1-\alpha$. More generally any matrix $0\le H\le G,I_N$ gives the same conclusion with common mass $`\mathrm{tr}\,\sigma(H)`$. This is why a bound proved on the path matrix can control all adaptive experiments, even those that never store the complete history.

## 4. The same unitary supplies two different rounds

For $m\ge1$, let $B$ shift $m$ qubits one position to the left, applying a Hadamard to the first qubit as it wraps to the last. Put $W=X_1$, a bit flip at the first site. Removing the common $B^n$ on the left from every path, the successive relative operations $W_j=B^{-j}WB^j$ are

$$
X_1,\ldots,X_m, Z_1,\ldots,Z_m, X_1,\ldots
$$

because the Hadamard exchanges bit and phase flips. Here $Z$ reverses the sign on the occupied state. This is a specified unitary construction. A physical timing, control and energy mechanism for it would be an additional result.

For $r=2^t$ start the first $t$ qubits maximally mixed and all others in $|0\rangle$. Up to a sign $\epsilon_x$ the path operator is $X^{a_x}Z^{b_x}$, where $a_x$ and $b_x$ are the bitwise parities of selected operations on each site of each kind. Commuting a phase flip past a bit flip on the same site supplies the known sign. Thus

```math
G_{xy}=\epsilon_x\epsilon_y\,
\mathbf 1_{a_x=a_y}\,
\mathbf 1_{(b_x)_{1:t}=(b_y)_{1:t}} .
```

A nonzero bit flip has zero diagonal in this preparation. A phase flip on a pure blank has expectation one, whereas averaging the corresponding signs on a mixed site gives zero.

The first $m+t$ calls fill distinct coordinates of the label $`(a_x,(b_x)_{1:t})`$. Additional calls either repeat a coordinate or have no effect on that label. Consequently the $N$ paths split into $\min(N,dr)$ equal classes of size $s=\max(1,N/(dr))$. Within each class the Gram block is a signed all-ones matrix. Its only nonzero eigenvalue is $s$. Hence $I_N\ge G/s$. Section 3 gives the matching adaptive upper bound, and section 2 proves optimality. If $m=0$, choose the identical scalar for both conditional operations. There is one class of size $N$ and the same result follows.

**A smaller exact witness on this construction.** Choose the neutral class with zero label. It contains $s$ paths. Prepare the uniform superposition on just those paths, pass their signal bits in order and test for the same superposition weighted by $\epsilon_x$. The clock gives probability one. Independent dephasing gives $1/s$. A coherent path index needs only $\log_2 s$ qubits in addition to reversible signal preparation and the final comparison. One can generate each signal bit from the index and uncompute it after the call because the signal occupation is unchanged. For the first call beyond the exact limit, two neutral paths suffice. When $`t<m`$, use the empty path and only the first phase flip on a pure site. When $t=m$, use the empty path and a bit flip at both its first and its repeated occurrence.

## 5. Rank between powers of two and a spectral refinement

Keep the same $B,W$. For $n\le m$ any diagonal initial state gives orthogonal paths. For $n>m$ set $k=\min(n-m,m)$ and let $p_c$ be the initial diagonal mass of all strings with first $k$ bits $c$. All initial basis vectors in this group give the same path matrix $G_c$. At a fixed bit-flip pattern $a$, the signs of the amplitudes for this group are $\epsilon_x(-1)^{b_x\cdot c}$, with $c$ padded by zeros. The $2^k$ possible first phase-flip patterns occur equally often at each fixed $a$. Thus the sign vectors for different groups are orthogonal by cancellation. Different bit-flip patterns are disjoint.

Each $G_c$ is therefore $N/d$ times a rank-$`d`$ projector, with mutually orthogonal supports. The source matrix is $G=\sum_c p_c G_c$. A common positive part with $I_N$ is

$$
H=\sum_c \min(p_c,d/N)G_c .
$$

For each $c$, a physical normalized source realizes $G_c$. Hence every deterministic adaptive experiment has $`\mathrm{tr}\,\sigma(G_c)=1`$. The common mass bound and the uniform coherent probe now agree exactly,

```math
D_n=1-\sum_c\min(p_c,d/N)=\sum_c(p_c-d/N)_+ .
```

For $r\le2^k$ use $r$ different groups with equal masses and one basis state per group. For $r>2^k$ fill all groups with equal total masses and distribute the weights over exactly $r$ distinct basis vectors, at least one per group. Both choices attain the rank bound.

For $n\ge2m$ each group is a single basis vector. Choosing the initial eigenbasis as this basis yields equality in the spectral lower bound of section 2 for **any** specified initial spectrum. A maximally mixed $d$-dimensional clock has a longer exact run than a pure one, but dimension alone cannot keep independent noise fresh indefinitely.

## Scope and precedent

[Boes, Wilming, Gallego and Eisert, *Catalytic quantum randomness*](https://doi.org/10.1103/PhysRevX.8.041016) establish the square-root dimension advantage of quantum randomness for dephasing and study reuse and residual correlations. [Their preprint](https://arxiv.org/abs/1804.03027) includes a detailed treatment of dephasing machines. The dimension scaling at full rank is established prior work. Here the operational question fixes a binary interface, repeats the same controlled unitary, and compares the **entire sequence** with independent dephasing in the presence of feedback. The proof supplies the exact distance for this model. No priority claim is made.

The construction above imposes no requirement to restore the source independently of the retained outputs. Restoring a marginal need not remove past correlations. An observer restricted to ordinary occupations or to a small collection of records can have less distinguishing power. The [integer replay](capacity.py) checks the actual lab-frame columns and their signs, orthogonality, group weights and neutral probes for small clocks. The all-strategy inequality rests on the positive-matrix argument.

# How much error can a dimension test tolerate?

**R166 · Finite returns, signs of the relations and an integer constraint**

[Overview and exact factorization](README.md) · [Checks](Checks.md)

Four unitary controls can supply evidence for a register of at least four levels. In the example below, if an independent measurement also puts the dimension at most twenty, the same readings force it to be a multiple of four. Without an upper bound, arbitrarily small errors can hide a single extra level.

We give two ways to turn return probabilities into bounds on matrix relations. The second uses additional words whose ideal return probability is one. Both lead to the same dimension test. The result concerns the size of the original space. It does not assert that its noisy controls act exactly as tensor factors. See the [overview](README.md) for exact identification.

## 1. Setup and dimension test

Use $m$ for the **number of controls in this supplement**. The active space has unknown finite dimension $D\ge1$. Each $B_i$ is a fixed repeatable unitary. Assume a common comparison that supplies

```math
p(W)=|\tau(W)|^2,\qquad \tau=\mathrm{Tr}/D,\qquad
\|A\|_2^2=\tau(A^\dagger A)
```

for the specified words in these same unitaries. Multiplying any control by a constant phase has no effect. Effects of gate variation, preparation or readout must be bounded before using these formulas.

Let $b$ be a symmetric binary $m$-by-$`m`$ matrix with diagonal zero, and let $s_{ij}=(-1)^{b_{ij}}$. A sign $+1$ means commute and $-1$ means anticommute. Suppose the data imply the existence of a **single** family of Hermitian involutions $T_i$ on the original space with

```math
\|T_i T_j-s_{ij} T_j T_i\|_2\le\delta_{ij}\qquad (j<i).
\tag{1}
```

The rank of $b$ over the two-element field is even, say $2r$. Put $d=2^r$. For each $i$ compute

```math
a_i=\frac14\sum_{j<i}\delta_{ij}^2,\qquad
h_i=\frac{(\sum_{j<i}\delta_{ij})^2+\sum_{j<i}\delta_{ij}^2}{4},
\qquad
g(a)=
\begin{cases}
4a/(1+a)^2 & 0\le a\le1,\\
1 & a>1.
\end{cases}
```

Define $`\Gamma=\tfrac12\sum_i\min\{h_i,g(a_i)\}`$. The simpler choice $\Gamma=\tfrac12\sum_i h_i$ is also valid. Empty sums are zero.

**Dimension theorem.** With $\ell=D\bmod d$,

$$
\boxed{\frac{\ell(d-\ell)}{d}\le D\Gamma.}
\tag{2}
$$

In particular $D\ge d(1-\Gamma)$. If $D\le D_{\max}$ and $D_{\max}\Gamma<(d-1)/d$, then $d$ divides $D$. These follow by setting $\ell=D$ when $`D<d`$, and by minimizing $\ell(d-\ell)$ over nonzero remainders when $d>1$. Rank zero gives no restriction. Any ordering of the controls suffices. When several orderings use the same validated inequalities (1), take the smallest valid $\Gamma$.

## 2. First route from readings to signs

### 2.1 Round a midpoint

For one control $B$ choose its phase so $t=\tau(B)\ge0$. Write $B=A+iH$ with commuting Hermitian parts and $A^2+H^2=I$. Set $c=1/\sqrt2$, $`X=\mathrm{sign}\,H`$ with either sign assigned on its kernel, and $Q=c(I+iX)$. Then

```math
\|B-Q\|_2\le \epsilon_B,\qquad
\epsilon_B^2=(4+2\sqrt2)\left(1+\tfrac12\sqrt{p(B^2)}-\sqrt{2p(B)}\right).
\tag{3}
```

Indeed let $x$ be an eigenvalue of $A$ and $y=\sqrt{1-x^2}$. The squared distance on a common eigenvector is

$$
(x-c)^2+(y-c)^2=(x-c)^2
\left(1+\frac{(x+c)^2}{(y+c)^2}\right)
\le(4+2\sqrt2)(x-c)^2.
$$

Average and use $`\tau(A^2)=(1+\mathrm{Re}\,\tau(B^2))/2`$. The constant is attained by combining an eigenvalue $1$ with balanced eigenvalues $e^{\pm i\pi/4}$. Exact $p(B)=1/2$ and $p(B^2)=0$ give $B=Q$ in this phase and $\tau X=0$. At finite error $\tau X$ need not be zero.

### 2.2 Use the two midpoint words

For a pair put $B=B_i$, $C=B_j$, and use $X,Y$ for the respective rounded involutions in (3). Define

$$
M_+=\sqrt{p(BC^2BC^2)},\qquad
M_-=\sqrt{p(BC^2B^\dagger C^2)},\qquad
\rho=\frac{1-\tau(XYXY)}2 .
$$

The subscripts label the choice of $B$ or $B^\dagger$ in the word. Since $\tau(XYXY)$ is real by trace cyclicity, direct expansion gives

```math
\rho=\tfrac14\|XY-YX\|_2^2,\qquad
1-\rho=\tfrac14\|XY+YX\|_2^2.
```

For ideal midpoints $M_+=\rho$ and $M_-=1-\rho$. Thus a **high** $M_+$ tests anticommutation, while a **high** $M_-$ tests commutation. In the exact case a zero of the other word is equivalent.

For a noisy pair,

$$
|M_+-\rho|\le 2\epsilon_B+4\epsilon_C,\qquad
|M_--(1-\rho)|\le 2\epsilon_B+4\epsilon_C.
\tag{4}
$$

The second estimate follows by replacing factors one at a time, since $Q_C^2=iY$ and $`|\tau H|\le\|H\|_2`$. For the first, direct substitution without allowing for $\tau X$ could give the wrong answer. After replacing both $C^2$ factors by $iY$ at cost at most $4\epsilon_C$, work in $\mathbb C\oplus\mathrm{End}(\mathcal H)$ with squared norm $`|a|^2+\|S\|_2^2`$. The unit vectors

$$
v=(t,B-tI),\qquad w=(c,icX)
$$

have distance $`\|B-Q\|_2`$ because $\tau(B-tI)=0$ and the real part of $\tau(icX)$ vanishes. The symmetric complex bilinear form $f((a,S),(b,T))=ab+\tau(SYTY)$ has norm at most one by Cauchy–Schwarz. Then $f(v,v)=\tau(BYBY)$ and $f(w,w)=\rho$. Their difference is $f(v-w,v+w)$, of magnitude at most $2\epsilon_B$. This proves (4) without assuming a balanced rounding.

For example, using just $M_+$, take $T_i=X_i$ and

```math
\delta_{ij}^2=4\left(e_{ij}+2\epsilon_B+4\epsilon_C\right),
\qquad e_{ij}=
\begin{cases}
M_+ & s_{ij}=+1,\\
1-M_+ & s_{ij}=-1.
\end{cases}
\tag{5}
```

All defects can be capped at two. Either orientation of a pair is valid when the corresponding word has been measured.

### 2.3 A stronger estimate near a perfect return

For unit vectors use the distance $`d_{\rm p}(u,v)=\min_{|\lambda|=1}\|u-\lambda v\|=\sqrt{2(1-|\langle u,v\rangle|)}`$. It satisfies the triangle inequality by successively aligning phases. This works for unitary matrices of normalized norm one.

Choose $M=M_+$ for anticommutation or $M=M_-$ for commutation. A second valid allowance for the **same rounded family** is

$$
\delta_{ij}=
\sqrt2\left(\sqrt{2(1-M)}+2\epsilon_B+4\epsilon_C\right).
\tag{6}
$$

To verify the anticommuting case, after replacing $C^2$ the projective distance from $B^\dagger$ to $YBY$ is at most $\sqrt{2(1-M_+)}+4\epsilon_C$. Lift these two matrices to $(t,B^\dagger-tI)$ and $(t,Y(B-tI)Y)$. Their inner product is unchanged. Move them to $(c,-icX)$ and $(c,icYXY)$ at cost at most $\epsilon_B$ each. Their inner product is $\rho$, so the final distance is $\sqrt{2(1-\rho)}$. For commutation compare $B^\dagger$ with $YB^\dagger Y$, and then $Q^\dagger$ with $YQ^\dagger Y$, whose inner product is $1-\rho$. This proves (6). If the inverse word is unavailable, replace $B^\dagger$ by $B^3$ in $M_-$ and use $4\epsilon_B$ instead of $2\epsilon_B$ in the commutation bound, since $Q^3=-Q^\dagger$.

## 3. Second route using extra high returns

The square root of the probability of $B^2$ in (3) can make a small error in a nearly zero probability costly. A different rounding asks for two more types of words. The low returns now need only be accurate enough to select the sign. Use this route consistently for all controls, since the two routes can give different involutions.

For any word set $q(W)=\sqrt{2(1-\sqrt{p(W)})}$. This is its projective distance to the identity. For each $i$ choose the phase of $B_i$ as in Section 2 and write

$$
t_i=\sqrt{p(B_i)},\qquad u_i=\sqrt{p(B_i^2)},\qquad
z_i=\sqrt{1-\sqrt{p(B_i^4)}} .
$$

Choose a unit scalar $\alpha_i$ so $\tau((\alpha_i B_i^2)^2)$ is nonnegative real. Set $`T_i=\mathrm{sign}\,\mathrm{Re}(\alpha_i B_i^2)`$, again choosing an involutory sign at zero. Then

```math
\|T_i-\alpha_i B_i^2\|_2\le z_i.
```

Indeed an eigenvalue $e^{i\phi}$ rounds with squared error $2(1-|\cos\phi|)\le1-\cos(2\phi)$. Averaging proves the bound.

For the pair $B=B_i,C=B_j$, put $Y=T_j$ and

$$
\Delta_{ij}=q((B^2C^2)^2)+2z_i+2z_j.
\tag{7}
$$

At least one of the two signs in (1) holds with allowance $\Delta_{ij}$. Replacing the four squared controls in projective distance costs at most $2z_i+2z_j$. Since the trace of $T_i Y T_i Y$ is real, the nearest scalar phase for this word can be taken as $+1$ or $-1$. Multiplication by unitaries converts the distance to that sign into (1).

### 3.1 Resolving which sign holds

For $t_i>0$ use the indicated word $W$ for a proposed sign, put $e=q(W)+2z_j$ and compute

$$
R_{ij}=2z_i+\Delta_{ij}+2(1+1/t_i)e .
$$

| Proposed sign | Word $W$ | Required strict inequality |
| --- | --- | --- |
| $-1$ (anticommute) | $BC^2BC^2$ | $R_{ij}<4(t_i-(1+u_i)/2)$ |
| $+1$ (commute) | $BC^2 B^\dagger C^2$ | $R_{ij}<2$ |

For a forward-only version of the commuting test replace $B^\dagger$ by $B^3$ and add $q(B^4)$ to $e$. This is the projective distance between $B^3$ and $B^\dagger$.

Whenever the test succeeds, use $\delta_{ij}=\Delta_{ij}$ for that proposed sign. Failure to pass the test is inconclusive.

**Proof.** For the first row the word gives $d_{\rm p}(B,YB^\dagger Y)\le e$. For the second it gives $d_{\rm p}(B,YBY)\le e$. In both cases the matrices have trace $t_i$ in the chosen phase. A phase $\lambda$ attaining this distance satisfies $t_i|1-\lambda|\le e$ by taking traces. Removing that phase and squaring the unitaries gives, respectively,

```math
\|YB^2Y-(B^\dagger)^2\|_2\le 2(1+1/t_i)e,\qquad
\|YB^2Y-B^2\|_2\le 2(1+1/t_i)e.
```

If the opposite sign held within $\Delta_{ij}$, replacing $T_i$ by $\alpha_i B^2$ there would give $`\|YB^2Y-B^2\|_2\le 2z_i+\Delta_{ij}`$ in the first row or $`\|YB^2Y+B^2\|_2\le 2z_i+\Delta_{ij}`$ in the second. In the second row the two inequalities would bound $`\|2B^2\|_2=2`$ by a strictly smaller number.

For the first row use $B=A+iH$ as in Section 2. For every real $x$ in $[-1,1]$, $x-x^2\le |x|\sqrt{1-x^2}$. Taking averages over the common eigenbasis of $A,H$ gives

```math
\|B^2-(B^\dagger)^2\|_2
=4\|AH\|_2
\ge4(\tau A-\tau A^2)
\ge4(t_i-(1+u_i)/2).
```

The first row would violate this lower bound. Thus the opposite sign is excluded in either case, and (7) supplies the required sign.

## 4. Proof of the dimension theorem

The exact signs can be represented on a larger space regardless of the errors in (1). We place a copy of the original space there and bound how far its projection moves under that exact action.

### 4.1 Adding a binary register

In $\mathcal K=\mathbb C^{2^m}\otimes\mathcal H$, with $\mathcal H$ the original space, define

```math
U_x=T_1^{x_1}\cdots T_m^{x_m},\qquad
Vv=2^{-m/2}\sum_{x\in\{0,1\}^m}|x\rangle\otimes U_x^\dagger v.
```

Here $V$ is an isometry by unitarity of all $U_x$. With $e_i$ the $`i`$th coordinate bit set

```math
L_i(|x\rangle\otimes v)=
\left(\prod_{j<i}s_{ij}^{x_j}\right)|x\oplus e_i\rangle\otimes v .
```

The phase does not involve bit $i$, so each $L_i$ is a Hermitian involution. Toggling two different bits in opposite orders changes one phase by $s_{ij}$, giving $L_iL_j=s_{ij}L_jL_i$ exactly.

Let $`\|\cdot\|_F`$ be the ordinary Frobenius norm, without a dimension divisor. Moving $T_i$ from the left of $U_x$ through earlier occupied letters costs at most $`\sum_{j<i}x_j\delta_{ij}`$ in normalized norm by (1). What remains is the signed word $U_{x\oplus e_i}$. Taking adjoints gives the corresponding block error of $L_iV-VT_i$. Average over the independent uniform bits to get

```math
\frac{\|L_iV-VT_i\|_F^2}{D}
\le\mathbb E_x\left(\sum_{j<i}x_j\delta_{ij}\right)^2=h_i.
\tag{8}
```

Put $P=VV^\dagger$ and $W_i=V^\dagger L_i V$. Projecting the error perpendicular to $P$ gives

```math
\frac{\|(I-P)L_iP\|_F^2}{D}=1-\|W_i\|_2^2\le h_i.
\tag{9}
```

### 4.2 A bound that sums squared pair errors

The average defining $W_i$ can be done one bit at a time. In fact,

```math
W_i=\left(\prod_{j<i} Q_j\right) T_i,\qquad
Q_j(H)=\tfrac12(H+s_{ij}T_j H T_j),
```

where the product is written in increasing order with the rightmost map acting first. In $U_{x\oplus e_i}U_x^\dagger$, all letters after $i$ cancel and the earlier letters conjugate $T_i$. The phase gives exactly the signs in the maps $Q_j$. Each $Q_j$ is an orthogonal projection on the original matrix space and $`\|(I-Q_j)T_i\|_2\le\delta_{ij}/2`$.

Start with $v=T_i$, apply the projections in order of action, and finish at $w=W_i$. Denote the input of each projection by $v_j$. Orthogonality gives

```math
\sum_{j<i}\|(I-Q_j)v_j\|_2^2=1-\|w\|_2^2.
```

Telescope $v-w$ and take its inner product with $v$. Each lost component lies in the range of $I-Q_j$, so by Cauchy–Schwarz

```math
x=1-\mathrm{Re}\,\langle v,w\rangle
\le \sqrt{a_i(1-\|w\|_2^2)}.
```

As $`1-\|w\|_2^2\le 2x-x^2`$, this implies $x\le 2a_i/(1+a_i)$. Consequently the left side of (8), which equals $2x$, is at most $4a_i/(1+a_i)$. For $a_i\le1$ we also have $`\|w\|_2\ge(1-a_i)/(1+a_i)`$, giving $`1-\|w\|_2^2\le g(a_i)`$. For $a_i>1$ the trivial bound one suffices.

### 4.3 A projection that respects the exact signs

On matrices over the larger space let $\mathcal E_i(H)=(H+L_i H L_i)/2$. These orthogonal projections commute because the two signs cancel when conjugations change order. Their product $\mathcal E$ projects onto the matrices commuting with all the $L_i$. Set $S=\mathcal E(P)$. It is a positive contraction with ordinary trace $D$ since each projection averages two unitary conjugations. By orthogonality and simultaneous diagonalization of the projections,

```math
\begin{aligned}
\mathrm{Tr}(S(I-S))
&=\|P-S\|_F^2\\
&\le\sum_i \|P-\mathcal E_i(P)\|_F^2\\
&=\frac12\sum_i \|(I-P)L_iP\|_F^2
\le D\Gamma .
\end{aligned}
```

The inequality counts every discarded matrix component at least once. The factor $1/2$ comes from squaring half the commutator with $L_i$, whose two off-diagonal blocks have equal norm.

### 4.4 Why the rank determines the divisor

Every subspace invariant under all $L_i$ has dimension divisible by $d=2^r$, including each eigenspace of $S$. Here is a direct proof allowing a degenerate binary form.

Use the alternating pairing $\beta(x,y)=x^\top b y$ over the two-element field. If it is nonzero, choose $p,q$ with $\beta(p,q)=1$. Their span is nondegenerate and splits off orthogonally, since subtracting $\beta(x,q)p+\beta(x,p)q$ puts $x$ in its orthogonal complement. Iterate until the remaining pairing vanishes. Each step removes rank two, giving $r$ orthogonal pairs and proving even rank.

For a bit vector $x$, take the ordered product $\prod_i L_i^{x_i}$. Two such products commute up to the sign $(-1)^{\beta(x,y)}$ by moving factors past one another. Each product squares to $\pm I$. Multiply it by $i$ if necessary to make a Hermitian involution. The products for the $r$ pairs thus give $r$ anticommuting pairs, commuting across pairs. On any common invariant subspace, diagonalize the first member of every pair simultaneously. The second member flips that sign and preserves every other sign, giving isomorphisms between all $2^r$ joint eigenspaces. This proves divisibility even when there are unused directions in the kernel of $b$.

Thus the eigenvalues of $S$ can be listed in groups of $d$ identical values. Write one value from each group as $\lambda_a\in[0,1]$. Their sum is $D/d$. The smallest possible $d\sum_a\lambda_a(1-\lambda_a)$ is attained with all but at most one value at an endpoint. Indeed transferring mass between two fractional values toward the more extreme pair preserves the sum and increases the sum of their squares. The remaining fraction is $\ell/d$ if $\ell>0$. This proves the lower bound in (2) and completes the theorem.

## 5. A four-control example with simultaneous intervals

Preselect $m=4$ controls with intended anticommutation for pairs $(1,2)$ and $(3,4)$ and commutation across pairs. The binary table has rank four, so $d=4$. Use Section 3 and require the following **simultaneous bounds** on the underlying probabilities.

| Settings | Number | Bound |
| --- | ---: | --- |
| $B_i$ | 4 | $p\ge0.49$ |
| $B_i^2$ | 4 | $p\le0.01$ |
| $B_i^4$ | 4 | $p\ge0.999$ |
| $(B_i^2B_j^2)^2$, $`j<i`$ | 6 | $p\ge0.999$ |
| One sign word per pair from Section 3.1 | 6 | $p\ge0.999$ |

These targets are attainable. Take the four involutions $X\otimes I,Z\otimes I,I\otimes X,I\otimes Z$ from the Pauli matrices and choose their ideal midpoints. The first two rows then read $1/2$ and zero, respectively, and all the other words give one. The forward-only commuting version also works.

The table implies $t_i\ge0.7$, $u_i\le0.1$, $z_i<0.02237$ and $q(W)<0.03163$ for every high word. Thus $\Delta_{ij}<0.122$. For anticommutation $R_{ij}<0.54$ and the required threshold is at least $0.60$. For commutation $R_{ij}<0.70$ even with the forward-only substitution. All six signs pass. Using the simpler $h_i$ estimate, with $k=i-1$ earlier letters,

$$
\Gamma\le\frac12\sum_{k=0}^3 \frac{k(k+1)}4 (0.122)^2=0.03721.
$$

Consequently $D\ge4$ since $4(1-\Gamma)>3$. Also $20\Gamma<3/4$, so any independently justified $D\le20$ must be one of $4,8,12,16,20$.

### 5.1 One sufficient observation budget

For concreteness suppose an independent swap sign $Y=\pm1$ is obtained per trial with expectation $p(W)$, using the full trace comparison. Fix all settings, counts and sign choices before testing. For each of the first eight settings take $`640\,000`$ trials. Intersect the interval around its sample mean of radius $0.005$ with $[0,1]$. If an intersection is empty, flag a failed calibration and abstain. Use the lower endpoints for $p(B_i)$ and the upper endpoints for $p(B_i^2)$. Means at least $0.495$ for the first row and at most $0.005$ for the second suffice.

For each of the other sixteen settings take $`16\,000`$ trials. Report the interval $[0.999,1]$ if all signs are positive, and $[0,1]$ otherwise. A failure to meet the table only means that this particular sufficient criterion did not pass.

To check coverage, a sign mean from $N$ independent trials has probability at most $2\exp(-Nh^2/2)$ of deviating from expectation by more than $h$. Indeed the log moment generating function of the centered sign has value and derivative zero at zero and second derivative at most one, since that derivative is a tilted sign variance. Integrate twice, multiply the exponential moment bounds by independence, and apply Markov's inequality with parameter $h$ on each tail. The first eight intervals therefore fail with probability at most $2e^{-8}$ each. For a high word with $p<0.999$, the probability of seeing only positive signs is at most $`(1-0.0005)^{16\,000}\le e^{-8}`$. A union bound puts the chance of **any** missed true probability at most $32e^{-8}<0.05$. This gives simultaneous coverage over the $24$ settings, with $`5\,376\,000`$ trials in total. For the exact example the high words pass deterministically and the first eight pass except with probability at most $16e^{-8}$.

The counts illustrate a sufficient design with ideal swap readout. In a real comparison allow for any known bound on the bias of the mean sign by widening the corresponding probability interval before using it. Unknown systematic error is outside this guarantee. If several possible sign words are tried and chosen after seeing data, include all tested words in the simultaneous coverage calculation. On that joint event equations (3)–(7) may use the worst allowed endpoints, for example the lower endpoint for $t_i$, the upper for $u_i$ and upper bounds on $q$ computed from lower probability endpoints. An independently estimated dimension ceiling must have its own failure probability included.

## 6. Why finite errors cannot force unrestricted divisibility

Take $N$ identical direct summands of the four-dimensional exact example and append one level on which each control acts as the scalar one. Now $D=4N+1$. All measured normalized word traces differ from the exact ones by at most $2/D$, since the new trace is a convex combination with weight $1/D$ on that level. For example $|\tau(B_i^2)|=1/D$ and the anticommuting high word has magnitude $1-2/D$. Every table entry approaches its ideal value although four never divides $D$. This explains the dimension factor on the right of (2). A positive tolerance can still exclude small dimensions and constrain the possible remainders within a bounded range.

The argument here is a written derivation for unitary matrices with specified access. The numerical budget describes a possible experiment. No measured outcomes or claims of optimality enter the example.

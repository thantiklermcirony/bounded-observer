[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Ceiling.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# The quantum ceiling when the apparatus asks its own questions

**R362 · Written proof in finite quantum theory**

[Physical paths](../Draft-R361/Path.md) · [Trial score](../Draft-R361/Trial.md) · [Cost of late questions](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) · [Calculation](../../../papers/relay-2026-12-29/Draft-R362/ceiling.py) · [Output](../../../papers/relay-2026-12-29/Draft-R362/ceiling.txt)

Two laboratories check how their own questions were formed. Audit errors have a price. Even with that price, a device can improve its total score by allowing a small amount of correlation between its questions and its answer system. At the best score the correlations have a precise form, and the least preparation cost can be calculated.

## 1. Which experiment?

Use the three modes of [R361](../Draft-R361/Path.md). The controls selecting the modes are independent of the joint input and of each other. The input, path unitaries and side projectors are the same across modes. No further contact is allowed after commitment. On play, record the middle side by the projection instrument, finish the path, and produce an answer locally. The question record may be used as a classical control. Its two alternatives cannot be recombined during the answer. The initial state across the laboratories may now be entangled.

Let $q=2\Pr(\text{win}\mid\text{both play})-1$ for $a\oplus b=xy$. In each laboratory $\delta$ is half the sum of the unread change probability and the signed return probability. Set $D=\delta_L+\delta_R$. Write $g=1/\sqrt 2$ and $`d_*=1-g`$.

For every $\kappa\ge0$ the following bound is sharp.

```math
\boxed{q-\kappa D\le\sqrt{1+\sqrt2\,\kappa+\kappa^2}-\kappa .}
```

Equivalently, given an upper limit $d$ on the combined defect,

```math
\max_{D\le d}q=
\begin{cases}
g(1-d+\sqrt{2d-d^2}) & 0\le d\le d_*,\\
1 & d\ge d_*.
\end{cases}
```

The upper limit matters in the second line. This does not assert attainability at every larger **exact** value of $D$.

For the cost statement, begin with a product across the fixed split conditional on a free shared classical label. Purify locally. Charge every subsequent crossing in the unitary preparation by the [integrated operator norm](../../../papers/relay-2026-12-29/Inside-R360/Seed.md) $`\theta=\int\|J(t)\|_{\rm op}\,dt/\hbar`$. The cap applies in every branch. All environments count. Arbitrary joint generators are allowed during preparation. No free shared entanglement, selected successful branches or intermediate exchange of classical records are assumed.

| Target on the boundary | Least preparation angle |
|---|---:|
| $d=0$, $q=g$ | $\pi/4$ |
| $`0<d<d_*`$, $q=g(1-d+\sqrt{2d-d^2})$ | $\arccos\sqrt{(2-d)/4}$ |
| $`d=d_*`$, $q=1$ | $\pi/12$ |
| $`d_*<d<1/2`$, $q=1$ | $\tfrac12\arcsin(2k_d)$ from section 7 |
| $d\ge1/2$, $q=1$ | $0$ |

There is a downward jump at $`d_*`$. A different strategy becomes optimal there. At $d\ge1/2$ one can fix one question in advance. These are angles for ideal preparation. They do not price the independent mode controls, duration, or restoration of the readout apparatus.

## 2. From a path to a four-cell operator

Use a coherent copy of the play record for the proof. Locally the map on input vectors is

```math
|\phi\rangle\ \longmapsto\
\sum_{b,i,j}|b\rangle|i,j\rangle\,(-1)^{b[i\ne j]}P_j U_2 P_b U_1 P_i|\phi\rangle .
```

Here $b$ is the question and $i,j$ are the initial and final sides. This is an isometry by orthogonality of the records and completeness of the projectors. The sign leaves every recorded play statistic unchanged. The probability for the first register to be minus in the $X$ basis is exactly $\delta$ by the path difference formula in R361. This remains true with an arbitrary reference, including the other laboratory.

Let $X_1,X_2$ flip the respective question bits and put $S=X_1+X_2$. On the remaining local systems, let $A_x,B_y$ be the answer signs. Binary measurements can be made reflections by local dilation on common blank registers. For a Hermitian contraction $A$ use diagonal blocks $A,-A$ and both off-diagonal blocks $\sqrt{I-A^2}$, starting in the first block. Controlled endpoint and initial-side records may be included in the remaining systems. Then

$$
W=\sum_{x,y}|xy\rangle\langle xy|\otimes(-1)^{xy}A_x\otimes B_y,
\qquad q=\langle W\rangle,\qquad D=1-\langle S\rangle/2.
$$

In particular $W^2=I$. This representation enlarges the set of allowed strategies for an upper bound. The example below is a genuine three-mode path.

## 3. A short proof of the bound

There is a direct argument using only real inner products. Use the real part of the inner product for complex amplitudes. Write $x,y,z,t$ for the four unnormalized carrier vectors in question order $00,01,10,11$, with sum of squared norms one. Set
$$J=A_0 B_0,\qquad a=A_0 A_1,\qquad b=B_0 B_1.$$
The maps are linear isometries, $ab=ba$, and $J,Jab$ are symmetric because opposite laboratories commute. The four diagonal blocks of $W$ are $J,Jb,Ja,-Jab$. In particular $\langle S\rangle/2=\langle x+t,y+z\rangle$.

For $T=(SW+WS)/2$ the expectation is the real inner product of $W\psi$ and $S\psi$. Collect the terms as
$$
\langle T\rangle=\langle x,J M_1\rangle+\langle t,J M_2\rangle,\qquad
M_1=(y+az)+(by+z),\qquad M_2=b(y-az)-a(by-z).
$$
This is where the commutation $ab=ba$ enters. The squared norm of a sum or difference is at most twice the sum of squared norms. Apply this to the two rows and use the parallelogram law twice. It gives

```math
\|M_1\|^2+\|M_2\|^2\le8(\|y\|^2+\|z\|^2).
```

If $`p=\|x\|^2+\|t\|^2`$, Cauchy–Schwarz gives $\langle T\rangle\le\sqrt{8p(1-p)}\le\sqrt2$. Therefore

```math
[q+\kappa(1-D)]^2\le\|(W+\kappa S/2)\psi\|^2
\le1+\sqrt2\,\kappa+\kappa^2.
```

The positive square root proves the upper bound. [Envelope362.quantum](../../../papers/relay-2026-12-29/Draft-R362/Envelope.lean) checks this argument from the four vectors, three isometries and the displayed symmetry and commutation conditions. [Log](../../../papers/relay-2026-12-29/Draft-R362/Envelope-log.txt). It does not require a bound on carrier dimension or classification of the optimal state. The map from the instruments to those objects is the written reduction above.

### Which states can reach the bound?

The following block argument supplies the equality analysis.

As in the [two-sign reduction](../../../papers/relay-2026-12-29/Inside-R360/Seed.md), decompose each pair of reflections into common blocks of size at most two. Pad a scalar block by a decoupled companion with both signs reversed. In every block choose axes so both signs have the form

```math
R(\alpha)=\begin{pmatrix}0&e^{-i\alpha}\\e^{i\alpha}&0\end{pmatrix}.
```

Their tensor products preserve the parity of the two answer qubits. In each parity sector $W$ flips a two-level carrier, with transition phases

```math
(u,v,w,t)_{xy}=(-1)^{xy}\exp(i(\alpha_x\pm\beta_y))
\quad\text{in order }00,01,10,11 .
```

The plus sign is for the even carrier sector, the minus sign for the odd sector. In either case $ut=-vw$.

Set $T=(SW+WS)/2$. It exchanges the two basis vectors within a carrier sector while changing the parity of the question pair. From carrier basis vector zero to one the even-question rows and odd-question columns give

```math
M=\frac12\begin{pmatrix}u+v&u+w\\ t+v&t+w\end{pmatrix}.
```

The other question block is its transpose. The reverse carrier transition is the adjoint. Since all phases have unit modulus and $ut=-vw$, $\Re((u+t)\overline{(v+w)})=0$ (pair the $u\bar v$ term with $t\bar w=-v\bar u$, and similarly for the other pair). Hence $`\|M\|_F^2=2`$ and $`\|T\|\le\sqrt2`$.

For $H=W+\kappa S/2$ this gives

```math
H^2=I+\kappa T+\kappa^2 S^2/4\ \le\ (1+\sqrt2\,\kappa+\kappa^2)I.
```

The desired inequality follows from $q-\kappa D=\langle H\rangle-\kappa$. It is linear in the input state, so mixtures with independent mode controls obey it too.

## 4. Attaining the bound

Choose $A_0=R(0)$, $A_1=R(-\pi/2)$, $B_0=R(\pi/4)$ and $B_1=R(-\pi/4)$. In the even carrier sector $u=t=e^{i\pi/4}$ and $v=w=e^{-i\pi/4}$. Write $\Phi_\pm=(|00\rangle\pm|11\rangle)/\sqrt2$ on the answer carriers. On the two vectors $|++\rangle\Phi_+$ and $-i|--\rangle\Phi_-$ the operator $H$ has matrix

```math
\begin{pmatrix}\kappa+g&g\\g&-\kappa-g\end{pmatrix}.
```

For $`0\le d\le d_*`$ take the normalized vector

```math
\psi_d=c\,|++\rangle\Phi_+-i s\,|--\rangle\Phi_-,
\qquad c=\sqrt{1-d/2},\quad s=\sqrt{d/2}.
```

It has $D=d$ and $q=g(1-d+\sqrt{2d-d^2})$. For $`0<d\le d_*`$ it is the positive top eigenvector at $\kappa=g[(1-d)/\sqrt{2d-d^2}-1]\ge0$. Conversely the defect at a given finite $\kappa$ is $1-(\kappa+g)/\sqrt{1+\sqrt2\kappa+\kappa^2}$. This proves the envelope, taking $\kappa\to\infty$ for zero defect. The slope is positive up to $`d_*`$.

Implement the first path step by swapping the prepared question qubit into a blank side initially zero. The second step is a Hadamard on that side. The unread and signed errors each have probability $d/2$ locally. On play measure the carrier with the specified local sign after the endpoint read. Conditional on the questions the carrier state is $c\Phi_+-i(-1)^{x+y}s\Phi_-$. All four question probabilities equal $1/4$, both local answer means vanish, and every conditional signed product equals $q$. The endpoint-dependent sign in the isometry exactly cancels the Hadamard sign on a recorded path.

This does not exceed the usual CHSH ceiling for independent questions. The question pair is uniform but correlated with the carriers for $d>0$. In the usual experiment even the carrier state given both questions must equal its unconditional preparation.

## 5. Rigidity and the price of exact equality

Take $\kappa>0$ finite. In each active carrier sector, equality requires the top eigenvalue of $H$, hence $\langle S^2\rangle=4$ and $\langle T\rangle=\sqrt2$. The first condition requires symmetry under flipping both question bits. In the even and odd question subspaces the active vectors are each proportional to $(1,1)$. The second condition forces a singular value $\sqrt2$ between two such symmetric vectors in $M$ or its transpose. Since $`\|M\|_F^2=2`$, the matrix must be a multiple of the all-ones matrix. Thus $u=t$ and $v=w$, with $v=\pm i u$. Both local sign pairs anticommute.

Each such two-level pair can be put by a local unitary into the fixed axes of section 4, independently of the remote block. After doing so, only the even carrier sector satisfies the phase requirement. Symmetry of the questions leaves $|++\rangle,|--\rangle$ on the settings. In that sector $T=S\otimes\tau_x/\sqrt2$, where $\tau_x$ exchanges $|00\rangle$ and $|11\rangle$. Its top eigenspace is precisely the two-dimensional space used in section 4. The positive top eigenvector of $H$ there is unique. Consequently the entire state after local isometries is $\psi_d$ tensored with an arbitrary state of the remaining block labels and unused degrees of freedom. For mixtures this is a support statement. It concerns the coherent representation under the stipulated instruments.

Across the laboratory split the four squared Schmidt coefficients of $\psi_d$ are $c^2/2,c^2/2,s^2/2,s^2/2$. Additional degrees of freedom cannot increase the largest one. In a pure preparation branch beginning in a product, removing the interaction gives a product vector at angular distance at most $\theta$ from the true final vector. This is the interaction-picture speed bound in R360. Thus $\theta\ge\arccos(c/\sqrt2)$. A direct rotation from a closest product vector attains this bound. Every branch of a mixture attaining a supporting line must itself attain it. At $d=0$ the question qubits are both pure plus and the independent-question result of R360 gives $\pi/4$.

## 6. Why perfect play is different

At $`D=d_*`$ and $q=1$ we have $W\psi=\psi$ and $\langle T\rangle=\langle S\rangle=\sqrt2$. Now $S^2$ need not be maximal. In each active sector $M$ must still have rank one. Its determinant vanishes precisely when $u=t$ or $v=w$.

Write $a=\alpha_1-\alpha_0$, $b=\beta_1-\beta_0$. In the even sector the alternatives are $a+b=\pi$ or $a-b=0$ modulo $2\pi$. In the odd sector they are $a-b=\pi$ or $a+b=0$. Both sectors can pass only if $a,b$ are multiples of $\pi$, so the signs on both sides commute. If a block pair has just one active parity, $W\psi=\psi$ places equal norm on its two carrier basis vectors because $W$ exchanges them. The two components are orthogonal on each laboratory's carrier. The largest squared Schmidt coefficient is then at most $1/2$.

In commuting blocks diagonalize the signs locally. A deterministic answer table wins either one or three of the four cells. Perfect play restricts the question state to those winning cells. One cell gives zero expectation of $S$. Three cells form a path with three vertices under the flips in $S$. Its largest adjacency eigenvalue is $\sqrt2$, attained only by the positive eigenvector up to overall phase. After local relabelling its amplitudes as a left-by-right matrix are

```math
\begin{pmatrix}1/\sqrt2&1/2\\1/2&0\end{pmatrix}.
```

The largest squared Schmidt coefficient is $(2+\sqrt3)/4$. Across all block pairs the squared norm of the full coefficient matrix is at most the sum of the squared operator norms of the blocks by the [block estimate](../../../papers/relay-2026-12-29/Inside-R360/Seed.md). Thus no state at this endpoint has a larger squared product overlap. The displayed state with constant answers zero realizes the bound. Its angle from a closest product is $\pi/12$. A classical relabelling as in [Path](../Draft-R361/Path.md) makes the recorded question pair uniform and the answer means zero if required.

## 7. Exact price along the entire perfect-play edge

For perfect play, a preparation cap $0\le\theta\le\pi/12$ gives the sharp bound

```math
1-D\le F(k),\qquad k=\sin\theta\cos\theta,\qquad
F(k)=\begin{cases}
\tfrac12+k&0\le k\le1/6,\\
2\sqrt{k(1-2k)}&1/6\le k\le1/4 .
\end{cases}
```

For larger caps the best value stays $g$. Inverting the bound, the least angle at $q=1$ and $D\le d$ is $\tfrac12\arcsin(2k_d)$ with

```math
k_d=\begin{cases}
(1-\sqrt{1-2(1-d)^2})/4&d_*\le d\le1/3,\\
1/2-d&1/3\le d\le1/2,\\
0&d\ge1/2 .
\end{cases}
```

### A bound in a single pair of Jordan blocks

Work with a normalized pure vector in a pair of two-level blocks, using the same padding as in section 3. Change the local carrier bases **conditional on the local question** so that the two basis vectors are the positive and negative answers respectively. This is a local unitary. It changes the matrix used to represent a question flip and leaves the Schmidt coefficients unchanged.

Write the coefficient matrix across the split as four two-by-two cells $C_{xy}$ in these bases. Put $`p_{xy}=\|C_{xy}\|_F^2`$. Perfect play forces $C_{00},C_{01},C_{10}$ to be diagonal and $C_{11}$ to be antidiagonal. This follows directly from the winning parity. Define

$$
U=\sqrt{p_{00}p_{10}+p_{01}p_{11}},\qquad
V=\sqrt{p_{00}p_{01}+p_{10}p_{11}}.
$$

For a left question flip the overlaps of the two left answer bases have moduli $`\left(\begin{smallmatrix}a&b\\b&a\end{smallmatrix}\right)`$ with $a^2+b^2=1$. The same basis change is used for both remote questions. At $y=0$ the two cells being compared are diagonal. At $y=1$ they have opposite parity. Thus half the mean left flip is bounded by $a\sqrt{p_{00}p_{10}}+b\sqrt{p_{01}p_{11}}\le U$, by Cauchy–Schwarz first over the carrier entries and then over the two remote questions. The corresponding right bound is $V$. Hence $1-D\le U+V$.

Let $\lambda$ be the largest squared Schmidt coefficient. The off-diagonal block in $CC^\dagger$ is $C_{00}C_{10}^\dagger+C_{01}C_{11}^\dagger$. The two terms are diagonal and antidiagonal, hence orthogonal in the Frobenius inner product. Its operator norm is at most $U$. Each diagonal block has norm at most its trace. Bounding the quadratic form on the two row groups by the quadratic form on their norms gives

```math
\lambda\le\lambda_{\max}
\begin{pmatrix}p_{00}+p_{01}&U\\U&p_{10}+p_{11}\end{pmatrix}.
```

The scalar matrix has trace one and determinant $p_{00}p_{11}+p_{01}p_{10}$. Thus if $\lambda\ge1/2$ that determinant is at most $\lambda(1-\lambda)$.

### Optimizing the four probabilities

Assume $p_{00}p_{11}+p_{01}p_{10}\le k^2$ for $0\le k\le1/4$. Call the larger of $p_{00}+p_{11},p_{01}+p_{10}$ the number $t$. Write $u$ for the product within the larger pair and $v$ for the product within the other. Expanding gives

$$
(U+V)^2=t(1-t)+2\sqrt{u(1-t)^2+vt^2-4uv}
\ \le\ t(1-t)+2tk .
$$

The expression on the right is maximal at $t=1/2+k$, giving $U+V\le1/2+k$. For the second range $k\ge1/6$ sharpen it as follows. If $t\le1-2k$, the quadratic is increasing up to that endpoint since $1-2k\le1/2+k$. It gives $(U+V)^2\le4k(1-2k)$. If $t\ge1-2k$, use $(U+V)^2\le2(U^2+V^2)=2t(1-t)\le4k(1-2k)$. This proves the two pieces.

### Why higher dimensions and mixtures cannot improve the price

Define

```math
G(\lambda)=F\left(\min\left\{\tfrac14,\sqrt{\ell(1-\ell)}\right\}\right),
\qquad\ell=\max\{\lambda,1/2\}.
```

Each block has $1-D\le G(\lambda)$. When the cap in this definition is active, use $1-D\le g$ from the unrestricted frontier. The inner argument is concave and nonincreasing on $[0,1]$. Indeed it is constant until $\lambda=(2+\sqrt3)/4$ and then follows a decreasing semicircle with a downward jump in derivative at the join. The function $F$ is increasing and concave on $[0,1/4]$. Its derivatives agree at $1/6$ and the left derivative at $1/4$ is zero. Thus $G$ is concave and nonincreasing over its full domain.

Both $W$ and $S$ preserve the block pairs. Every occupied block must win perfectly. If $r_j$ and $\lambda_j$ are their weights and normalized largest squared Schmidt coefficients, the full coefficient matrix has squared operator norm $\lambda_{\rm full}\le\sum_jr_j\lambda_j$, by the block estimate of section 6. Consequently

$$
1-D\le\sum_j r_jG(\lambda_j)\le G\left(\sum_j r_j\lambda_j\right)\le G(\lambda_{\rm full}).
$$

For $\theta\le\pi/12$, product overlap gives $\lambda_{\rm full}\ge\cos^2\theta$ and hence $1-D\le F(\sin\theta\cos\theta)$. A mixture with a branchwise cap satisfies the same bound because every branch must win perfectly. These arguments do not require the hidden components to have identical defects.

### Attainment

Put $`t=\min\{1/2+k,1-2k\}`$ and choose nonnegative $b,c$ with $b^2+c^2=1-t$, $bc=k$. They exist since $1-t\ge2k$. Prepare only the two question qubits in the pure state with coefficient matrix

```math
\begin{pmatrix}\sqrt t&b\\ c&0\end{pmatrix}.
```

Use the swap and Hadamard path of section 4 and answer zero on both sides. The sole losing question pair has zero probability. The product of the two singular values is $k$ and their squares sum to one, so the nearest product angle is $\theta$. Finally $1-D=\sqrt t(b+c)=\sqrt{t(1-t+2k)}=F(k)$. Uniform questions and zero answer means can again be obtained by classical relabelling. This construction selects different values of $b,c$ until $k=1/6$, then uses equal amplitudes.

## 8. A finite-error consequence

The discontinuity in section 6 concerns exact equality. For imperfect play one can still obtain a conservative constraint that allows mixtures. Let $p=(1+q)/2>0$, $\epsilon=\arccos\sqrt p$ and $`\gamma=\min\{\pi/2,\theta+\epsilon\}`$. Then

```math
D\ \ge\
2\sin^2\!\left(\max\left\{0,\arcsin\sqrt{\frac{1-G(\cos^2\gamma)}2}-\epsilon\right\}\right).
```

To see this, purify classical branch weights by an orthogonal label. The direct sum of the branch product witnesses with the original amplitudes, phases aligned, has angle at most $\theta$ from the actual vector. Project the latter onto $W=+1$ in each branch and normalize the whole vector. This comparison has angle $\epsilon$ from the actual vector. If its branch weights are $r_j$ and the normalized projected branches have largest squared Schmidt coefficients $\lambda_j$, its overlap with the labelled product witnesses is at most $\sum_j\sqrt{w_jr_j\lambda_j}\le\sqrt{\sum_jr_j\lambda_j}$, where $w_j$ are the original weights. The angle triangle inequality gives $\sum_jr_j\lambda_j\ge\cos^2\gamma$. The projected vector therefore has $1-D_{\rm proj}\le G(\cos^2\gamma)$ by section 7. Finally $D/2$ is the probability of a binary effect, since $D=1-\langle S\rangle/2$ and $`\|S\|=2`$. Its probability angle $\arcsin\sqrt{D/2}$ changes by at most $\epsilon$ under projection, by applying Cauchy–Schwarz separately to the two effects. The projection is a mathematical comparison, with no discarded trials.

This estimate is exact on the perfect-play edge. It need not be optimal in the interior and is a statement about population probabilities. Finite samples still require statistical error control.

## 9. A finite criterion for every interior pair

The joint interior problem asks for a specified **exact** pair $(D,q)$ at a given preparation cap $\theta$. Unlike the preceding explicit boundary prices, the following criterion uses a finite optimization. There is no unknown bound on the dimension to extrapolate.

In a single pure preparation branch, it suffices to give each laboratory a two-level question register and a **six-level** carrier. Choose two Hermitian reflections on each carrier and a normalized pure state on the resulting $12$ by $12$ split. Require the two expectation equations of section 2 and a squared overlap of at least $`\cos^2(\min\{\theta,\pi/2\})`$ with some normalized laboratory product. Feasibility is necessary and sufficient. With free shared classical labels subject to the same branchwise cap, take the convex hull of these feasible pairs. At most three pairs are needed in the plane.

For necessity, consider any pure realization after the dilations of section 2. It has a product overlap witness by deletion of the interaction. Decompose the left carrier into Jordan blocks while keeping the question register inside each row. Write the vector as $\sum_j\sqrt{p_j}\phi_j$, with normalized $\phi_j$ on distinct rows. Both $W$ and $S$ preserve rows. Thus the two coordinates are averages of the row coordinates with weights $p_j$.

Hold the right product factor $b$ fixed. After optimizing the left product factor the squared overlap is exactly

```math
\left\|\sum_j\sqrt{p_j}(I\otimes\langle b|)\phi_j\right\|^2
=\sum_j p_j\|(I\otimes\langle b|)\phi_j\|^2
```

by orthogonality of the left outputs. Maximize that linear expression in the row weights under nonnegativity, normalization and the two exact coordinate constraints. A maximizing vertex uses at most three rows. Indeed, four or more occupied rows have a nonzero perturbation annihilating the three equalities, feasible in both directions for sufficiently small steps. Choose an optimal left factor on the retained rows. Hold it fixed and apply the same argument on the right columns, optimizing the right factor. No step changes either coordinate or decreases the optimized witness overlap. The second step cannot reintroduce a discarded row. Each carrier now needs at most three blocks of size at most two.

Conversely any finite witness can be prepared by a rotation from the indicated product, then implemented by the swap and Hadamard protocol of section 4. For an arbitrary input on question and carrier registers the Hadamard sign convention again cancels the endpoint sign in section 2. Extra blank registers for the path and classical output records are local. The dimension bound is for the effective input and observables. It is not a bound on the physical memory used to implement or repeat them.

The finite feasible set of pairs is compact by continuity and the compact state, product and reflection domains. Its convex hull is compact too. To see why three labels suffice, any four weighted points in the plane have an affine dependence. Shift their weights along that dependence until a weight vanishes. This preserves both coordinates and the total weight. Iteration treats finite mixtures and compactness covers limits. The converse is direct classical coordination.

One can further reduce the carrier size **with free labels** to four. For a fixed linear functional of $(D,q)$ preserve just this one functional and normalization in the row and column procedure. Every support value is then attained with at most two blocks per carrier. The two compact convex hulls coincide, since a point outside a compact convex set is separated by the line orthogonal to its displacement from a nearest point. This last reduction need not preserve a single branch's two exact coordinates. The finite test parallels the [classical-bias reduction](../Draft-R361/Bias.md), with the question registers included explicitly.

## 10. A numerical target for the trial

For the exact reference mode split of [Trial](../Draft-R361/Trial.md), the expected charge is $9(1-q)/128+5D/16$. Use $\kappa=40/9$. The sharp quantum minimum is

```math
\frac9{128}\left(1+\kappa-\sqrt{1+\sqrt2\,\kappa+\kappa^2}\right)
\simeq 0.01719777638 .
```

The attaining state has combined defect about $0.00928923$, win probability $0.89834743$ and least preparation angle $0.78772048$ radians. This is a population statement for the protected reference apparatus. A score from a finite sample, an arbitrary fault mixture, or a test that leaks its mode cannot be interpreted as exact equality. The [checks](../../../papers/relay-2026-12-29/Draft-R362/ceiling.py) are synthetic. No physical observations are reported.

# What passing the six-read test forces

**Daniel John Murray · Bounded Observer R397 · General reconstruction · 30 December 2026**

[Finite test](Order.md) · [Single-frequency derivation](Network.md) · [Transfer to the original system](Quadratic.md) · [Directional examples and failures](Tones.md)

No chosen oscillation frequency or dimension is needed here. The measurement test in [Order](Order.md) supplies an exact algebraic criterion. We identify the dynamics it selects, the part of those dynamics recoverable from interrupted records and a remaining ambiguity. The proof assumes finite quantum mechanics throughout.

## 1. The classification

Suppose (C) of Order holds for the time evolution of the commuting signs. Restrict to an irreducible block of $H,Q_1,\ldots,Q_m$. There is a real matrix function $G(t)$ with $G(0)=I$ and $G(-t)=G(t)^{\mathsf T}$. It has a finite expansion
$$
 G(t)=\sum_\nu e^{\mathrm i\nu t} C_\nu,\qquad
 C_\nu=C_\nu^\dagger\ge0,\quad C_{-\nu}=\overline{C_\nu},\quad
 \sum_\nu C_\nu=I . \tag{1}
$$
The signs of rows and corresponding columns can be changed together. Split the labels into connected components using $G_{ij}\not\equiv0$ for edges. On each component of size $m_c$, use the restricted coefficients and put

```math
 r_\nu=\mathrm{rank}_{\mathbb C}C_\nu,\qquad
 R=r_0+2\sum_{\nu>0}r_\nu .
```

There are $R+m_c-1$ anticommuting Hermitian signs on the component. Distinct components commute. Their irreducible dimensions and generator contributions are
$$
 d_c=2^{\lfloor(R+m_c-1)/2\rfloor},\qquad
 H_c=\frac{\mathrm i}{2}\sum_{\nu>0}\nu
           \sum_{j=1}^{r_\nu} V_{\nu j}W_{\nu j} . \tag{2}
$$
Here the $V,W$ are distinct signs of the component. The physical dimension is the product over components and $H$ is the sum of these generators plus a scalar. Static singleton labels are allowed. A singleton with no rotating direction has dimension one. Multiplicities and invisible scalar offsets across blocks are unrestricted.

Every (1) gives such a model. The associated centered partition function divided by dimension is the product over components and positive frequencies of $\cosh(\beta\nu/2)^{r_\nu}$. This concerns the energy counts. It assumes no thermal preparation.

## 2. Necessity

Lift the signs using $a_i(t)=Q_i(t)\otimes\gamma_i$. The operators $`\{a_i(s),a_j(t)\}/2`$ are central in the finite algebra of the lifted trajectories by (C). This algebra is preserved by time translation. The continuous translation group cannot permute its finite set of minimal central projections nontrivially, so it fixes the center pointwise. In particular the central operators commute with $H\otimes I$. Choose one minimal central projection $E$. On it write the scalar anticommutators as $G_{ij}(t-s)$.

These numbers are real and form a positive Gram kernel by squaring real linear combinations. The span of the lifted signs restricted to $E$ is a finite real inner product space, with scalar anticommutator as inner product. The map taking a vector to its operator is denoted $\Gamma$. Time translations act on this span by orthogonal transformations $O(t)$. Write $g_i(t)=O(t)g_i(0)$ for the vectors of the signs. Equal-time anticommutation gives an orthonormal list at each time. Thus
$$
 G_{ij}(t)=\langle g_i(0),g_j(t)\rangle .
$$
Complexify the real span and use the spectral projections of the skew generator of $O(t)$. Their compressions to the initial list are the $C_\nu$ in (1). The translated list spans, so each projected list spans its eigenspace, establishing the rank count. In real coordinates each positive frequency gives $r_\nu$ rotation planes. The zero frequency gives fixed directions.

All choices of $E$ for one physical block yield the same kernel up to simultaneous row and column signs. For equal labels the lifted anticommutator is the physical one times identity on the auxiliary space. For distinct labels it is $[Q_i(s),Q_j(t)]/2$ times $\gamma_i\gamma_j$. In a product along a closed walk the auxiliary letters cancel. The physical product then commutes with every question and with $H$, so is scalar by irreducibility. This works also for two steps with different lags. Thus the squared values, relative signs at different times on each edge and products on all cycles agree. A choice of vertex signs along a spanning tree accounts for all remaining freedom.

## 3. Return to the physical system

Use the isometry construction in [Quadratic section 2](Quadratic.md). With $\eta_i=\gamma_i^{\mathsf T}$ the physical questions are restrictions of
$$
 q_i(t)=\Gamma(g_i(t))\otimes\eta_i
$$
to a reducing image. Indeed $(E\otimes I)(x\otimes\Omega)$ intertwines all questions and $H$ and has positive scalar squared modulus, with $\Omega$ the normalized maximally entangled auxiliary vector. For every edge choose one lag $t$ with $G_{ij}(t)\ne0$. Then
$$
 [q_i(0),q_j(t)]/(2G_{ij}(t))=I\otimes\eta_i\eta_j .
$$
Following paths to a root $o$ recovers all $\mathrm i I\otimes\eta_j\eta_o$ for $j\ne o$. Multiplying back recovers every $\Gamma(g_i(t))\otimes\eta_o$. Orthonormalize their real span. This is exactly the set of $R+m_c-1$ signs claimed. The calculation takes place in the algebra generated by the physical trajectories on the image. The plane rotations are generated by (2). The difference from $H$ commutes with all the trajectories, hence also with (2) and $H$, so it is scalar. The Clifford dimension and energy multiplicities now follow as in [Quadratic sections 4–5](Quadratic.md).

Conversely, factor the $C_\nu$ as complex Gram matrices. Realize $C_0$ by real coordinates. For $\nu>0$ use real and imaginary coordinates of vectors with complex Gram matrix $2C_\nu$ and let them turn by $e^{\mathrm i\nu t}$. This gives real vectors with the desired overlaps. The construction with two Clifford families gives commuting questions with (C). To see (C) directly after another lift by letters $\gamma_i$, the inner products are multiplied by $(\eta_i\otimes\gamma_i)(\eta_j\otimes\gamma_j)$, products of mutually commuting involutions. Reduction to any physical summand preserves the identities. One may also build the physical signs by reversing the path construction, with either available orientation in odd Clifford rank. This proves equivalence.

## 4. What full readouts miss

For the set $D$ of answers changing after a delay $t$, complete joint reads give

```math
 \mathbb E(-1)^{|D\cap S|}=\det G(t)_S,\qquad
 \Pr(S\subseteq D)=\det\left((I-G(t))/2\right)_S .
```

The proof in [Changes](Changes.md) uses orthonormality at each end and projection onto the initial letters. It does not require the overlap matrix to be symmetric. The same conditional law holds for any initial answer and any initial state within the block. Thus successive full change records at predetermined intervals are independent within the block. Across an unknown mixture, condition first on its sampled block.

The new matrix $(I-G(t))/2$ need not be Hermitian. Eigenvalues can be nonreal, and the earlier independent Bernoulli count interpretation and negative pair correlations need not survive. Transposing $G(t)$ leaves every principal minor unchanged. Consequently complete change records at every delay can miss a genuine distinction between forward and reversed motion.

## 5. How to recover direction by sometimes asking less

For a closed walk of labels $i,j_1,\ldots,j_l,i$ in which each interior label differs from the initial $i$, choose positive successive delays $t_1,\dots,t_{l+1}$. Read $i$ at both ends. At each interior time either omit its read or perform the indicated Lüders read and discard that answer. Let $c_S$ be the mean product of the end answers with precisely the reads in $S$ inserted. Then on one block, for any input,

```math
 \boxed{\sum_{S\subseteq\{1,\ldots,l\}}(-1)^{|S|}c_S
   =G_{i j_1}(t_1)G_{j_1 j_2}(t_2)\cdots G_{j_l i}(t_{l+1}).} \tag{3}
```

For a single interior label use just the two indicated edges.

**Proof.** The difference between omission and an unread measurement is the map $I-\mathcal D_j$ on effects, where $\mathcal D_j(X)=(X+q_jXq_j)/2$. On $\Gamma(x)\otimes\eta_i$ with $j\ne i$, the opposite index signs give

```math
 (I-\mathcal D_j)(\Gamma(x)\otimes\eta_i)
 =\langle g_j,x\rangle\,\Gamma(g_j)\otimes\eta_i .
```

This calculation uses the vector at that particular read time. Apply it successively backwards from the final effect. The initial signed measurement then takes the inner product with the initial $g_i$ and gives a scalar. Expanding the composition proves (3). The intermediate calculation is valid in the larger space because the original read maps restrict to the physical reducing image.

Here is a finite identification procedure once the exact tracial span measurements of Order have been supplied. The translation action on each label's physical span at the two grid steps is known from Gram matrices. Its pair of eigenphases identifies a frequency uniquely since no nonzero difference is a multiple of $2\pi$ at both steps. One may instead obtain the finite interpolation below using just the translation matrices, avoiding frequency recovery. A component's functions are restrictions of the full physical evolution, so these spans suffice even if other blocks were present during calibration.

For the diagonal entry, use the ordinary two-read mean. For a pair of distinct labels (3) gives $G_{ij}(a)G_{ji}(b)$ for positive delays. With $a$ fixed, the second factor depends linearly on the vector $g_i(b)$, whose physical counterpart can be expanded on later copies as in Order. Thus evaluating the second factor in the product at $b=-a$ uses only linear combinations of positive-delay data. It gives $G_{ij}(a)^2$. Find one nonzero reference magnitude per edge from a spanning list of delays. Fix its sign provisionally and use the two-step products to get all values on a basis, hence at every time. Entries zero throughout the basis vanish identically. Finally use (3) on simple cycles with nonzero factors to fix the signs left over after choosing a spanning tree in each connected component. These steps recover (1) up to vertex signs. The comparison presupposes access to the same block for the means being combined. A trace over many unknown blocks is not generally a single kernel.

The rank and energy formulas are consequently identifiable in this exact model. This leaves scalar shifts, multiplicities and a possible orientation question for other observables. The determination of continuous frequencies from exact phases is a uniqueness argument. It need not be numerically stable, and no finite bound on search for a frequency is implied.

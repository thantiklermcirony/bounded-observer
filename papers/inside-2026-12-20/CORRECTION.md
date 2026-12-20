# Correction to *The area rule with echoes*

**Bounded Observer · Proposed correction · 20 December 2026**

Two networks can have identical probabilities for **every complete arrangement** of their links. One shares no quantum information across the cut. The other shares an arbitrarily large number of entangled bits across the same cut. All that changes is the pattern of plus and minus signs in the state.

**[F] Theorems 1 and 2 under L alone.** In [the dated note, §§3–4](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/AREA_WITH_ECHOES.md#3-the-new-premise-local-weights), L makes the *squared* amplitudes products of local echo and loop weights. Both proofs then factor the amplitudes themselves across the cut. Even real amplitudes can carry extra signs. The [original checks](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/check_edge.py) explicitly take positive square roots. Their numerical results retain that scope.

All entropies below are in bits. We keep the original pure state, orthonormal link configurations, partition into connected link sets $R,C$, and partial trace over $C$. A different choice of observable algebra would need its own entropy definition. [Exact finite checks](correction.py) use standard Python.

## 1. One boundary observer, any number of entangled bits

Take the six permutations $G=S_3$ with turns $`K=\{1,(01)\}`$ as in the original check. For each directed link put

$$
x(g)=\mathbf 1_{g\notin K},\qquad
W(g)=2^{-x(g)},\qquad p(g)=W(g)/4.
$$

Two values have weight one, four have weight one half, so the bit is fair and each class is conditionally uniform. Independent private turns send $g_{ij}$ to $k_i g_{ij} k_j^{-1}$. Membership in $K$ survives every such transformation and inversion. The **full amplitudes** below will be invariant.

There is even a finite matrix realization of this echo distinction. Write $P_g e_j=e_{g(j)}$, $D=\mathrm{diag}(1,1,2)$ and $T_g=\mathrm{sgn}(g)DP_gD^{-1}$. These determinant-one matrices multiply as $G$. Summing the squared column norms gives

```math
\mathrm{Tr}(T_g^\dagger T_g)=
\sum_j (D_{g(j),g(j)}/D_{jj})^2
=\begin{cases}3&g\in K,\\21/4&g\notin K.\end{cases}
```

Thus $W$ depends just on a one-link echo. We distinguish flatness of the group relays $g_{ij}=h_i h_j^{-1}$, as in the original theorem, from taking the adjoint in the echo. A nonunitary relay can satisfy flatness and still give a nontrivial echo. This finite example makes no claim to realize physical boosts.

Join two chains of $n$ links at one common endpoint. Each chain is connected and $b=1$. Every link assignment is flat since the graph is a tree. Choose the common frame and solve recursively for the other frames. For the two lists of relays $r,c$ let $x,y$ be their respective bit strings and $p(r),p(c)$ the products of the link probabilities. Compare normalized states with coefficients

$$
\Psi_+(r,c)=\sqrt{p(r)p(c)},\qquad
\Psi_-(r,c)=(-1)^{\sum_i x_i y_i}\sqrt{p(r)p(c)}.
$$

Their squared amplitudes coincide and satisfy L exactly. The first state is a product. In each chain group the configurations with a given bit string into a normalized superposition using the positive square roots of their conditional probabilities. These vectors are orthonormal by disjoint support. In these bases the second coefficient matrix is

$$
M_{xy}=2^{-n}(-1)^{x\cdot y},\qquad MM^\dagger=2^{-n}I.
$$

Indeed different rows cancel by pairing strings that differ at one bit where the row labels disagree. Therefore $S(R)=n$ although the relative boundary label is empty and $H(e)=0$. Already $n=1$ gives a minus sign on just one of four bit pairs and one full bit of entropy. The measured classical link configurations on opposite sides are independent in both states.

One may add a flat triangle entirely on each side through the common vertex, tensoring with a normalized uniform superposition of the flat triangle assignments on that side. This leaves the boundary count and entanglement unchanged while giving nontrivial cycles.

## 2. A genuine crossing loop arbitrarily close to closure

Attach a triangle at the common vertex. In cyclic order put its first link $a$ in $R$ and the returning path $b,c$ in $C$. Each side remains connected. There is one weighted crossing loop, with one $R$ piece. Give the triangle a separate amplitude proportional to

```math
f(cba)=\begin{cases}t&cba=1,\\1&cba\ne1,\end{cases}\qquad t>1.
```

Its square is local to that loop. Under independent turns the product is conjugated at the base, preserving $f$. All configurations have positive weight. Exactly one of the six values of $a$ closes the loop for each $b,c$, so closure has probability $t^2/(t^2+5)$. The triangle and the signed chains form a tensor product. Their squared Schmidt coefficients therefore multiply and their entropies add.

The triangle's unnormalized row Gram matrix has diagonal $6(t^2+5)$ and off-diagonal $6(2t+4)$ by counting the six ways to make each value of $cb$. Its normalized eigenvalues are $(t+5)^2/[6(t^2+5)]$ once and $(t-1)^2/[6(t^2+5)]$ five times, from the constant vector and its orthogonal complement. With three signed links on each tail the total entropy is at least $3>\log_2 6$ even for arbitrarily large finite $t$. At $t=100$ the closure probability is $2000/2001$ and the total is about $5.5835$ bits. The proposed single-piece upper bound is about $2.5850$ bits.

The nonlocal phase is deliberate. L restricts probabilities, leaving that phase free. A requirement of local preparation or a prescribed ground state would need to be stated and checked separately.

## 3. Exact closed-loop repair [D]

Let both sides read the same boundary label $e$ from their respective paths, so distinct labels have orthogonal support on **both** sides. Write $p_e$ for its probability and $M_e$ for the normalized coefficient matrix in a positive-probability sector. The full reduced state is the direct sum of $p_e M_eM_e^\dagger$. Expanding the entropy of these eigenvalues gives

$$
\boxed{S(R)=H(e)+\sum_e p_e S(M_eM_e^\dagger).}
$$

The old equality becomes a lower bound. Equality holds exactly when each occupied $M_e$ has rank one. The rank condition is equivalent to vanishing of every two-by-two minor, since a nonzero pivot then generates every row by proportionality.

Assume the conditional **probabilities** factor as $a_e(r)b_e(c)$. This holds for the flat group setup with unrestricted interiors at fixed $e$, one-link echo weights and loop weights constant on flat loops. If extra crossing constraints are allowed, verify this condition explicitly. On the positive Cartesian support write $`M_e(r,c)=\sqrt{a_e(r)b_e(c)}\,u_e(r,c)`$ with $|u_e|=1$. Omitting the sector index, the exact additional condition is

$$
u(r,c)u(r',c')=u(r,c')u(r',c)\qquad\text{for every rectangle.}
$$

This is the **four-amplitude test** after canceling the magnitudes. Fixing $r',c'$ gives $u(r,c)=u(r,c')u(r',c)/u(r',c')$, a product of one phase per side. Conversely such products pass every rectangle. Only rectangles anchored at one fixed occupied pivot are needed. Rephasing either side independently leaves the verdict unchanged. If supports have holes, use the minors of the full matrix including zeros.

There is a quantitative version. Draw $r,r'$ independently from $a$ and $c,c'$ independently from $b$, all four independent within the sector. Then

```math
1-\mathrm{Tr}[(MM^\dagger)^2]=
\tfrac12\,\mathbb E\left|u(r,c)u(r',c')-u(r,c')u(r',c)\right|^2.
```

Expanding the square gives two unit terms minus twice the real part of the crossed product. The weighted average of that crossed product is $\mathrm{Tr}[(MM^\dagger)^2]$. This identifies an interference test. Ordinary configuration counts cannot identify the signs.

For a sector of Schmidt rank at most $d\ge2$, denote that purity deficit by $\varepsilon$. Its extra entropy obeys

$$
-\log_2(1-\varepsilon)\le S(MM^\dagger)
\le h_2(\varepsilon)+\varepsilon\log_2(d-1),
$$

where $h_2$ is binary entropy. The lower bound is Jensen's inequality for $-\log_2$ averaged over the eigenvalues with their own weights. The largest eigenvalue is at least their squared sum $1-\varepsilon$. The remaining mass is at most $\varepsilon$, its entropy contribution is largest when spread evenly, and the displayed upper expression increases up to $1-1/d$. Cauchy–Schwarz gives $\varepsilon\le1-1/d$. The dependence on $d$ matters when a region grows.

For $b$ boundary vertices let $e_i=h_i h_1^{-1}$ for $i>1$. Independent turns at these vertices with the first held fixed act freely by left multiplication. Invariance of the probabilities makes $e$ uniform within each tuple of orbits under left multiplication, the right cosets $`s=(K e_i)_{i>1}`$. Hence $H(e)=(b-1)\log_2|K|+H(s)$. The word “speeds” in this splitting must distinguish the cosets used in the count. A coarser echo bit can merge distinct cosets. This classical splitting alone does not set the conditional entropies to zero.

## 4. Sufficient open-loop repair [D]

Require the **amplitude**, including phases and any support restrictions, to have the form

```math
\Psi(r,c)=A(r) B(c) F(x_1(r),\ldots,x_s(r),c),
\qquad |\mathrm{range}\, x_j|\le N_j.
```

For example, take a product of complex loop amplitudes depending on the product around each loop, and one-link amplitudes depending on turn-invariant echoes. Use loop factors invariant under conjugation by a turn at their base. Interior turns cancel in the ordered products, and every boundary turn preserves the full amplitude. For each crossing loop record every uninterrupted $R$ segment product in the ordered word separately. Keep both parts of a run split by the starting point unless the factor permits changing that point. The two-sided bound (`papers/clock-control-2026-12-20/AreaRuns.md`) can instead count the other side of that loop. In a finite group each such product takes at most $|G|$ values. For a general alphabet, count the actual segment values. A bound on single-link values alone need not bound products by the same number.

Group the rows by the tuple $x$. Within one group all rows are proportional to $B(c)F(x,c)$. Therefore

```math
S(R)\le\log_2\mathrm{rank}\,\Psi
\le\log_2|\mathrm{range}\,x|
\le\sum_{j=1}^s\log_2 N_j.
```

The first inequality uses that the uniform distribution maximizes entropy at fixed rank. This is a sufficient condition. Turn invariance alone also holds for the counterexamples. A geometric area bound further requires control of the number and sizes of the crossing records. An equality with a universal amount per unit area requires still more.

## 5. Scope of the correction

The [Verstraete, Wolf, Pérez-García and Cirac construction, equation (1)](https://arxiv.org/pdf/quant-ph/0601075) explicitly chooses positive amplitudes proportional to $\exp(-\beta H/2)$. Its use of amplitudes is consistent with the repaired bound. The older *Why a region's records sit on its edge* uses a stronger transitive frame symmetry and an invariant equal superposition. That argument has different premises.

**21 December editorial correction.** The local open-point list (`papers/from-inside-2026-12-17/WHAT_IS_LEFT.md`) and corrections (`papers/from-inside-2026-12-17/CORRECTIONS.md`) now include this withdrawal. The affected passages and additional checks (`papers/clock-control-2026-12-20/AreaNotice.md`) distinguish applications of L from independent results. The archived One Law text remains unchanged.

The separate [Lean theorem on additive sharing](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Outside.lean#L268) characterizes a weighted cut defined by the shares themselves. In fact, treat each relay register in §1 as a site. The signed state factors into $n$ independent entangled pairs because its sign is a product over matched indices. Every subset then has exactly one bit of entropy per separated pair. Sharing adds perfectly, yet the resulting cut runs through $n$ pairs at a single boundary observer of the original web. Identifying these two notions of edge is an extra step. The correction leaves that theorem intact. No consequence for measured gravity follows from this finite counterexample alone.

**Checks.** The script enumerates relay assignments on one chain through length six, verifies the sign matrix identities, checks the four-phase average through length three and checks the triangle Gram matrix and all private turns at three stiffness values. The identities use integers and rational numbers. The displayed triangle entropies use floating-point logarithms. These are synthetic checks of the equations above.

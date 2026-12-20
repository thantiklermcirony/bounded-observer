# What a large loop records

**Result in the released first-order lattice equations.** A stack of square loops computes a conserved four-component charge on each three-dimensional face. Using two complementary sets of loops gives the symmetric positive-weight filter from [Coarse](Coarse.md). This second reading can be computed from four families of coarse step data. There is a precise obstruction to replacing them by a single bounded coarse step field. Even complete knowledge of the tractions on all aligned faces can miss a mixed moment inside the block.

The [independent checker](FaceGeometry.py) uses integer arithmetic. Run `python -B FaceGeometry.py`. The [transcript](FaceGeometry.txt) covers two grouping factors, a resonance and a periodic invisible mode. These are checks of the paper argument, with no assumption about which laboratory instrument is realized.

## 1. A charge from turns around a perimeter

Use [Balls.lean, lines 54–72](../one-law-2026-12-17/formal/InsideKernel/Balls.lean#L54) and [610–705](../one-law-2026-12-17/formal/InsideKernel/Balls.lean#L610). [FromTheLaw.lean, lines 301–365](../from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean#L301) identifies the loop with the curl of link turns and supplies the gap equation. Write $s=(-1,1,1,1)$, $g=\mathrm{diag}(s)$, $\Delta_a=E_a-1$ and $\epsilon_{0123}=1$ for the alternating symbol. Put

$$
A_a=q^{-1}\sum_{r=0}^{q-1}E_a^r,\qquad B_i=\prod_{k\ne i} A_k,\qquad
D_a=(E_a^q-1)/q=A_a\Delta_a.
$$

Filter first, then sample at $x=qy$. The $1/q$ in $D$ keeps physical units fixed. The gap-free loop is $K_{akbm}=\Delta_a u_{kbm}-\Delta_k u_{abm}$. The released Ricci and trace contractions have the exact form

```math
G_{ij}=\frac{s_i s_j}{4}\sum_{a,k,b,m,l}s_l\,
  \epsilon_{iakl}\epsilon_{jbml}K_{akbm}.
\tag{1}
```

For $i=j$ the surviving terms are $-s_i s_a s_k K_{akak}$ for each unordered pair avoiding $i$. For $i\ne j$ they are $s_a K_{aiaj}$ for $`a\notin\{i,j\}`$, using exchange of the two index pairs. This verifies (1), including the time-space signs.

Walk a square of side $q$ in directions $a,k$. Sum the turns of the links along its oriented perimeter. Divide by $q^2$. The reading is

$$
D_a(A_k u_{kbm})-D_k(A_a u_{abm})=A_a A_k K_{akbm}.
$$

Each interior link cancels. Average these perimeters over $q$ parallel planes indexed by $l$. In every contributing term in (1), $a,k,l$ are exactly the three directions other than $i$. Thus the resulting face reading is

$$
R_{ij}(y)=(B_i G_{ij})(qy).
$$

This construction only needs turns on the boundaries of the stacked squares. For fixed $i$, $q^3 R_{ij}$ is the integrated traction, meaning the sum of the $j$-component crossing that face. The signed outward flux uses $s_i$ and the side orientation. Conservation is exact since $A_i B_i=\prod_k A_k$ for every $i$. Equivalently, the coarse curls cancel under signed divergence by antisymmetry in $i,a$ in (1). Face charges add over tilings and repeated grouping by $p$ then $q$ is grouping by $pq$.

Every $R_{i\bullet}$ is an equal-weight average of complete fine row vectors. It preserves any common convex constraint on that row, including a cone of admissible face charges. The contractions of the turns themselves have signs. Different rows sample different faces, so there is no general matrix symmetry or matrix positivity assertion for $R$.

## 2. A symmetric record from multiple coarse step fields

For an arbitrary released step $h$, define $H_{ac}=A_a A_c h_{ac}$, before sampling. In the gap equation every term now has the same three factors. Consequently the unique gap-free turn and its curvature using $D$ are

```math
U_{acb}=A_a A_c A_b u_{acb},\qquad
K^\#_{akbm}=A_a A_k A_b A_m K_{akbm}.
```

This works for repeated indices and nonsymmetric steps too. The paired scan uses the prism in directions $a,k,l$ from the first slot of (1) and independently the prism in $b,m,l$ from the second slot. The repeated direction therefore contributes $A_l^2$. Take four step fields on the coarse grid,

```math
H^{(l)}_{ac}(y)=(A_l^2 H_{ac})(qy),\qquad l=0,1,2,3.
```

Use the original gap-free turn and loop formula in physical coarse units on each field. Write $K^{(l)}$ for its loop. Then

```math
\frac{s_i s_j}{4}\sum_{a,k,b,m,l}s_l
\epsilon_{iakl}\epsilon_{jbml}K^{(l)}_{akbm}(y)
=(B_iB_jG_{ij})(qy)=C_{ij}(y).
\tag{2}
```

Indeed $`K^{(l)}=(A_l^2K^\#)(qy)`$ and the six factors are precisely $B_i B_j$. Thus (2) is an explicit geometric realization of the symmetric filter. Its averaging weights on each component are positive and sum to one. The choice to scan both slots is an additional measurement protocol. The released equations supply the identities after that choice. They do not single it out as the physical instrument.

## 3. Why one coarse metric fails

For symmetric steps the released symbol on a mode $z^x$ with $p_a=z_a-1$ is

```math
\mathcal E_p(h)_{ij}
=p_i v_j+p_j v_i-w h_{ij}-p_i p_j t
-g_{ij}\bigg(\sum_a s_a p_a v_a-wt\bigg),
```

where $v_j=\sum_a s_a p_a h_{aj}$, $t=\sum_a s_a h_{aa}$ and $w=\sum_a s_a p_a^2$. It follows by substitution in the gap and loop. An antisymmetric step contributes only the gradient of an antisymmetric frame rotation to the turn, so it contributes zero to the loop.

**A bounded periodic test for both records.** Take $q=2$, $h_{22}=-h_{33}=\sin(\pi(x_0-x_1)/2)$, all other entries zero. At the origin the $22$ minus $33$ contrasts of $G,R,C$ are $-8,-4,-2$. On the coarse lattice the latter two multiply the alternating mode $(-1)^{y_0+y_1}$. Its coarse covector is $(-1,-1,0,0)$ using $D$. It is null. The symbol forces equal $22$ and $33$ entries at that frequency for every coarse step.

No bounded coarse step, even a nonperiodic one, can give either record everywhere. Multiply the proposed equation by the alternating mode and average on boxes of side $N$. Shifting a bounded step in the average produces its mode sign up to $O(1/N)$ from the boundary. The limiting contrast must therefore be zero. This also explains why [finite open-box reconstruction](Box.md) is still possible. Its steps need no bound uniform in box size.

**General local obstruction.** For any $q\ge2$, no two translation-covariant finite linear stencils $H$ on steps and $P$ on Einstein tables, followed by sampling and with $P$ preserving constant symmetric tables, can satisfy

$$
\mathcal E_{\rm coarse} H(h)=P(\mathcal E_{\rm fine} h)
$$

for all steps, even if they mix entries. Indeed, take $t>0$ and

```math
z_0=(1+\sqrt2\,t)^{1/q},\quad z_1=z_2=(1+t)^{1/q},\quad z_3=1 .
```

The coarse covector $`b=(\sqrt2\,t,t,t,0)/q`$ is null. The fine $p$ is non-null because strict concavity gives $`p_0<\sqrt2\,p_1`$. Let $v=(e_1-e_2)/\sqrt2$ and $S=e_3e_3^{\mathsf T}-vv^{\mathsf T}$. It is transverse and trace-free for the fine mode. Hence $h=-S/w$ produces $S$ there. Every coarse output has $G_{33}=v^{\mathsf T}Gv$ since $v,e_3$ are unit transverse spatial vectors at a null covector. But $P(z)S\to S$ as $t\downarrow0$, and $S$ has the two readings $1,-1$. This contradicts the equality.

Finite stencil identities only need the exponential input on a finite patch, so compactly supported tests suffice. Differentiating at zero also excludes differentiable local versions whose table map preserves constants near zero. The result leaves nonlocal inversions, extra geometric variables and restricted preparation classes open.

## 4. Exactly which mixed moments a block scan can use

The one-dimensional triangular weight $A_k^2$ acts on two adjacent blocks. At offset $u=0,\ldots,q-1$ use the first block with weight $\theta(u)=(u+1)/q$ and the next with $1-\theta(u)$, then average over $u$. Multiplying these formulas gives a finite record for (2).

* $C_{ii}$ uses $B_i^2$ and needs only face moments. A sufficient list consists of the total and all products of distinct tangential coordinates, up to the triple product, against $G_{ii}$.
* $C_{ij}$ for $i\ne j$ uses $A_i A_j A_k^2 A_l^2$ for the two remaining directions $k,l$. On each of four adjacent four-dimensional blocks it suffices to keep sums against $1,u_k,u_l,u_ku_l$. For a time-space component the last term is a mixed spatial moment. For two spatial indices it mixes time and the remaining spatial coordinate.

In fact the constant and linear volume terms in the second item are determined by boundary tractions and their first and second moments. To see this, subtract two configurations matching these boundary data. Multiply signed conservation in column $j$ by a polynomial $\psi$ of degree at most two and sum on the block. Backward summation by parts gives

$$
\sum_{x\ {\rm in\ block}}\sum_a s_a(\psi(x)-\psi(x-e_a))G_{aj}(x)=0
$$

for their difference. The boundary terms involve the prescribed moments since the test on either side is evaluated at fixed normal coordinate. Put $X_i=s_i x_i$. Taking $\psi=X_i$ gives zero total of $G_{ij}$. With $\psi=X_i X_k$ for distinct $i,j,k$, the two sums of $X_k G_{ij}$ and $X_i G_{kj}$ add to zero. Cycling $i,j,k$ and using symmetry makes all three sums zero. The mixed quadratic volume term has a genuine remaining freedom.

## 5. All aligned face tractions can vanish and still hide a signal

At $q=2$ put

$$
\phi(x)=1_{x_0\ {\rm odd}}\prod_{a=1}^3\sin(\pi x_a/2).
$$

Form the two vectors of commuting difference operators

$$
u=(s_2\Delta_2,0,-s_0\Delta_0,0),\qquad
v=(0,s_3\Delta_3,0,-s_1\Delta_1)
$$

and let $T_{ij}=(u_i v_j+v_i u_j)\phi$. Each vector has zero signed divergence as an operator, so $T$ is conserved. Its diagonal vanishes. No derivative in $T_{ij}$ touches coordinate $i$ or $j$. Thus **every traction $T_{ij}$ vanishes pointwise on every aligned face $x_i=2y_i$**. No number of moments on those faces can detect it. But

$$
C_{01}(0)=(A_0 A_1 A_2^2 A_3^2\Delta_2\Delta_3\phi)(0)
=\tfrac12\cdot\tfrac12\cdot(-\tfrac12)\cdot(-\tfrac12)=\tfrac1{16}.
$$

It is an actual bounded periodic geometric perturbation. Its frequencies satisfy $z_0=\pm1$ and $`z_1,z_2,z_3\in\{i,-i\}`$. The spatial part of $w$ is a sum of three numbers $\pm2i$ and never vanishes. The time part is real. Taking $h=-T/w$ mode by mode works because $T$ is transverse and trace-free. The checker evaluates the original operator on all 128 sites, 2,048 ordered entries, using a real integer multiple of this inverse.

As a test of the unrestricted positive semidefinite table class one may add $3I$ to the zero and hidden tables. Each hidden row has at most two nonzero entries of magnitude at most one. Both resulting tables are positive definite and still agree on all boundary tractions. The added constant can be realized on any finite open box. There is no claim of bounded periodic geometry for that constant, or of gas realizability for either table.

**Interpretation.** A coarse face carries a genuine conserved charge computable by geometry. A second positive-weight scan gives a symmetric tensor record with an extra mixed moment. The [single-scale test](FACES.md) uses the first scan. Purely boundary data, a single bounded coarse metric and an independently calibrated physical response are three different demands. The perimeter identity settles the first measurement operation. It supplies no reason for the physical response to commute with grouping.

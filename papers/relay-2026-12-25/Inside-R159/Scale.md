# Which limit can reveal a common law?

[Paper](README.md) · [Two tags](Dual.md) · [Examples](scale.txt) · [Code](scale.py) · [Lean](Patch.lean)

A relative energy error that shrinks to zero can still hide the entire signal we seek. Two examples even reverse the decision.

## 1. From finite hops to a matrix pencil

Use translation labels on a lattice of spacing parameter $a\to0$. The coordinates are additive labels and dual phases. No physical lengths or angles have been assigned to axes. Use Hermitian matrices

$$
H_a(p)=\sum_s e^{-ia s\cdot p}H_{s,a},\qquad H_{-s,a}=H_{s,a}^\dagger .
$$

Take integer shifts with $`|s|_1\le b`$ for fixed $b$, and require

```math
a\sum_{s\ne0}|s|_1\|H_{s,a}\|\le v .
```

This hopping bound is a physical assumption. A bound on velocities of eigenvalues alone would give less information. For a fixed finite set of shifts a uniform bound on each full matrix derivative over the phase torus suffices by taking Fourier coefficients. The 1 and infinity norms serve only for estimates.

At zero let $P$ select $N$ central levels with fixed rank, identified with a common space. Suppose $B_a=PH_a(0)P$ on that space has norm at most $B_0$. All remaining energies at zero have magnitude at least $\Gamma=\Gamma_a\to\infty$. Omit heavy denominators when there are no remaining levels. The number of heavy levels can vary. Write $A_a(p)=P\partial H_a(0)[p]P$, linear in $p$. Set $`K=v\|p\|_\infty`$.

**Estimate.** When $\Gamma>B_0+2K$, the ordered central eigenvalues at $p$ are within

```math
\epsilon_a(p)=\frac{a b v}{2}\|p\|_\infty^2+
 \frac{K^2}{\Gamma-B_0-2K}
```

of those of $B_a+A_a(p)$, respectively. Central means the cluster continued from zero, with $N$ eigenvalues in $[-B_0-K,B_0+K]$.

Indeed $|e^{-ix}-1|\le |x|$ gives variation at most $K$. The remainder after the linear term is bounded by $x^2/2$, giving the first term. Write the full matrix in low and high blocks as $`\left(\begin{smallmatrix}F&C^\dagger\\ C&D\end{smallmatrix}\right)`$. The off-diagonal block has norm at most $K$. By the variational eigenvalue bound the high block has absolute energies at least $\Gamma-K$ and the full cluster stays separate along the path from zero. In the central interval eliminate the high variables. The correction $C^\dagger(D-\lambda I)^{-1}C$ to $F$ has norm bounded by the second term. Each ordered eigenvalue of the Schur complement

$$
F-C^\dagger(D-\lambda I)^{-1}C-\lambda I
$$

decreases at least as fast as $-\lambda$ by differentiation. Its zeros, counting nullities, give all $N$ central levels. Each ordered branch crosses once, with coincident crossings allowed. Comparing at each zero with $F-\lambda I$ proves the ordered estimate.

The same assumptions control the channel at fixed time. Let $J$ inject the low coordinates and set $W=\binom{I}{-D^{-1}C}$. Then $`\|W-J\|\le K/(\Gamma-K)`$ and

$$
H_a(p)W-WF=\binom{-C^\dagger D^{-1}C}{D^{-1}CF}.
$$

Integrate the derivative of $e^{-i(t-s)H_a(p)}W e^{-isF}$, replace $W$ by $J$ at both ends and compare $F$ with its linear approximation. This gives

```math
\|e^{-itH_a(p)}J-Je^{-it(B_a+A_a(p))}\|
\le \frac{(2+|t|(B_0+2K))K}{\Gamma-K}
 + |t|\frac{a b v}{2}\|p\|_\infty^2 .
```

Thus the local experiment in the [paper](README.md) can target matrix dynamics on this identified low space. For fixed time, hopping bounded by $`v_*/a`$ including a spectator, and expansion order $\lceil c/a\rceil$ with $`c>2e v_*|t|`$, its factorial bound vanishes while the two-block patch has bounded extent in scaled coordinates. This requires room for the patch and contact buffer. It requires the ability to prepare low internal states and phases accurately. Recovering a common scalar phase or an absolute energy also requires a reference.

## 2. A test along a single sequence of scales

Take finitely many systems $i$ as above, allowing different central ranks $N_i$, and a strongly connected directed graph with each vertex on a directed cycle. A one-vertex graph needs a self-edge. Take a common subsequence on which $B_{i,a},A_{i,a}$ converge coefficientwise, possible by boundedness. Denote the limits by $B_i,A_i$. Assume each $A_i(p)$ is nonscalar for every nonzero direction. This excludes a missing spatial direction.

Index only the ordered central levels $\lambda_1\le\cdots\le\lambda_N$. Use a fixed cut $`0<k<N`$ per system and write

$$
U(p)=\lambda_N(p),\qquad L(p)=\lambda_{k+1}(p),\qquad V(p)=-\lambda_k(-p).
$$

The particle and hole reading requires the advertised signs at the samples and access to the extrema. The index argument itself only needs the cut. Work in common energy units and form the surplus

$$
D_{ij}(p)=U_i(3p)-U_i(p)-L_j(p)-V_j(p).
$$

A positive surplus gives an energy budget for a particular comparison. Connecting that budget to an instability requires available states, couplings, conservation and a way to test the transition. Silence alone does not establish the inequality.

Use both signs of each basis vector and of each pair sum as $n$, at common settings $p=r_a n$ for the graph. Use actual phases, or include setting error in the energy tolerances. Require

$$
r_a\to\infty,\qquad a r_a^2\to0,\qquad r_a^2/\Gamma_a\to0
$$

for every system. Suppose on every such direction

* $\limsup D_{ij}/r_a\le0$ on each edge,
* $\limsup\sum_{ij\in\mathcal C}D_{ij}\le0$ in absolute energy units on directed cycles covering all vertices.

An upper bound tending to zero on each surplus suffices. The second condition permits some individual errors or offsets to cancel.

**Conclusion.** Every such limit has $N_i=2k_i$, one positive definite symmetric bilinear form $G$ shared across systems and

```math
B_i+A_i(p)=(\mu_i+\ell(p))I+C_i(p+z_i)+M_i,\quad
C_i(p)^2=G(p,p)I,\quad \{C_i(p),M_i\}=0 .
```

Here $\ell$ is a common linear drift. The centered square is $G(p+z_i,p+z_i)I+M_i^2$. The squared mass operator commutes with all the $C_i$. The conclusion leaves multiplicities, mass values, shifts, interactions and even uniqueness across subsequences open. This extends the [affine argument in R155](https://github.com/thantiklermcirony/bounded-observer/blob/fe50a754a60faf9ef3d9f058de240fd18efdd2d6/papers/relay-2026-12-25/Inside-R155/README.md) to low levels of hopping models. It is a necessary consequence under these assumptions.

### Leading order

Write $a_{i,l}$ for ordered eigenvalues of $A_i(n)$ and $r=r_a$. Divide the comparison by $r$ and use the estimate above. With $N,k$ on the right taken from $j$,

$$
2a_{i,N_i}\le a_{j,k+1}+a_{j,N-k+1}\le 2a_{j,N}.
$$

Following each path back forces common top eigenvalues. Each incoming edge forces the top multiplicity to be at least $\max(k,N-k)$. The reversed direction gives the same count for the bottom. Distinct extrema imply $N=2k$ with exactly two slopes, both repeated $k$ times.

Write $\tau$ for normalized trace. The linear drift $\ell(p)=\tau A_i(p)$ agrees on the basis and hence everywhere. Set $C_i=A_i-\ell I$. Its square is scalar and common on the basis and pair sums by the two-slope result. Polarization gives the same property everywhere, with $G(p,q)=\tau(C_i(p)C_i(q))$. The nonscalar assumption gives positivity away from zero.

### Absolute order without a convergence rate on the velocities

Use the **current** upper $k$-dimensional spectral subspace of $A_{i,a}(n)$, with gap at least $g>0$ from the lower half for small $a$. On that subspace write $X,Y$ for compressions of $r A_{i,a}(n),B_{i,a}$. Define

$$
S=X+Y,\qquad T=X-Y,\qquad Z=3X+Y=2S+T.
$$

For a matrix write subscripts $-,+$ for its minimum and maximum. The upper half of the spectrum of the affine matrix at $p$ is within $\eta=B_0^2/(rg-2B_0)$ of the corresponding ordered spectrum of $S$. Indeed interlacing gives the lower bound. For an upper vector $x$ and lower vector $y$, the cross term is at most $`\eta\|x\|^2+(rg-2B_0)\|y\|^2`$ for $rg>2B_0$. The enlarged lower block is still bounded above by $S_-$. The upper comparison now follows by the variational principle. This works for $Z$ at triple setting and $T$ for the negative of the matrix at reversed setting.

Set $f=S_-+T_-$ and $d=Z_+-S_+-f$. Suppressing the direction index gives

$$
D_{ij}=f_i-f_j+d_i+e_{ij},\qquad
|e_{ij}|\le 4\max_{h=i,j}(\eta_h+\epsilon_{h,a}(3p))\to0 .
$$

The unknown $f_i$ cancel on a cycle. The Rayleigh quotient on a top vector of $S$ gives $Z_+\ge2S_++T_-$. On a top vector of $T$ it gives $Z_+\ge2S_-+T_+$. Hence

$$
d\ge \mathrm{spread}(S)\ge0,\quad
2d\ge\mathrm{spread}(T),\quad
\mathrm{spread}(Y)\le 3d/2 .
$$

The last factor is sharp for these inequalities. Take diagonal $S=(1,0)$ and $T=(0,2)$. The cycle assumption forces each $d_i\to0$. By convergence of the spectral projections across the fixed slope gap, $B_i$ has scalar compression to the limiting upper slope. Reverse the direction to obtain the same on the lower slope. No bound on $`r\|A_{i,a}-A_i\|`$ entered.

Suppress $i$ and let $\mu=\tau B$. In the two slope blocks, $C(n)$ has opposite scalar values. Its anticommutator with $B-\mu I$ cancels the off-diagonal terms and the diagonal terms agree by equal rank. By linearity on the basis,

```math
\{C(p),B-\mu I\}=2\tau(C(p)B)I .
```

Solve $G(p,z)=\tau(C(p)B)$ for $z$ and take $M=B-\mu I-C(z)$. Polarization proves the conclusion.

## 3. Two ways to miss a nonzero defect

Take a single system with self-edge in one dimension. Use independent two-level blocks for $y=1/2,-1/4,-1/4$, and Pauli matrices $X,Z$. Write $s=\sin(ap)/a$, $h=(1-\cos(ap))/a$ and take an integer $u\to\infty$ (called b in the code). Both examples have range one, bounded transport and the same limiting low blocks $p Z+X+yI$. The compression of the intercept to the top slope has spread $3/4$. This violates the conclusion above.

**Spacing alone.** Use $a=u^{-6}$ and

$$
(1+2y\sqrt a/3)sZ+(1+h)X+y(1-2h/3)I.
$$

There is a uniform sign split since $1+h$ exceeds the absolute scalar shift by at least $1/2$.

**Heavy levels alone at leading order.** Use $\Gamma=u^6$, $a=\Gamma^{-2}$. The light block is $(1+2y/(3\sqrt{\Gamma}))s Z+X+yI$. Couple it to $\mathrm{sgn}(y)\Gamma I$ by $s\sqrt{|y|/3}\ I$. At the samples the low eigenvalues come from two scalar two-by-two problems per block. For either light eigenvalue $d$ the correction is $-yp^2/(3\Gamma)+o(1)$ uniformly at $|p|\le 3\sqrt{\Gamma}$, by eliminating the heavy coordinate and using $|\lambda|=O(1+|p|)$. The low levels straddle zero at the indicated samples for large $u$. We use only these samples.

At $r=u^2$, both models give a surplus tending to $3/4$. At $r=u^3$, in **either** direction and for $t=1,3$, the upper energies and the positive hole energies respectively become

$$
tr+y(1+2t/3-t^2/3)+o(1),\qquad tr+y(-1+2t/3+t^2/3)+o(1).
$$

Here $s=tr+o(1)$ for positive argument and the bounded off-diagonal $X$ term contributes $o(1)$ to eigenvalues. The $t^2$ term comes from the lattice cosine or from heavy levels. At $3r$ the upper intercepts coincide. At $r$ the upper intercepts are $4y/3$ and the hole intercepts vanish. Thus $D\to-1/3$. Both higher-setting comparisons pass despite the defect. Interchanging the incident particle with a hole gives $D^h\to7/3$, exposing it. The [paired proof](Dual.md) makes this rescue systematic and finds its own boundary. The [numbers](scale.txt) illustrate the limits.

These are failures of a proposed inference at excessive momentum. They place no empirical bound on a physical lattice spacing.

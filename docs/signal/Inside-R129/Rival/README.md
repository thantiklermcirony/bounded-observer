[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R129/Rival/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a clock detect levels it can never read?

**Daniel John Murray · R129 · 25 December 2026 · Conditional results**

[Lean steps](../../../../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean) · [Dependency report](../../../../papers/signal-2026-12-25/Inside-R129/Rival/Rival-log.txt) · [Rational calculations](../../../../papers/signal-2026-12-25/Inside-R129/Rival/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R129/Rival/check.txt)

**A change outside the observed band can leave every original stationary reading exactly intact.** One new, reversible test with a localized load exposes a fixed rival of this kind. With a different, one-channel probe we can even count hidden energies from visible ones. In the finite example below, six shifted lines reveal two hidden lines at energies $-7$ and $-12$ without a calibrated probe strength.

Both tests require individual stationary clock lines. An averaged lamp reading alone supplies no such data. The results concern the dynamics of a stipulated cell. Reproducing a response does not determine its gravitational origin.

## 1. One local kinetic rival for every setting of a finite experiment

Let each member $s$ of a finite menu have a Dirichlet Hamiltonian
$$
 H_s=\frac{1}{4P}\partial_a^2+V_s(a)
$$
on a common finite interval with finitely many internal components, fixed $P>0$ and bounded Hermitian potentials. On a nonempty open interval $J$ assume $V_s=U_s I$ is constant. A portion of the common free launch region suffices. Use clock labels $q=-E$ in $[-Q,Q]$. Sort energies from largest to smallest with multiplicity. They run to minus infinity, so the list of all energies at or above $-Q$ is finite for each setting.

Collect all distinct numbers $4P(E-U_s)$ for these energies and settings into a set $F$. On $J$ form the scalar differential expression
$$
 D=\prod_{z\in F}(\partial_a^2-z).
$$
Keep all original controls and the same clock. For every setting replace the energy form $h_s$ by

```math
 \widetilde h_s[\psi]=h_s[\psi]-\lambda\int_J\|D\psi\|^2\,da,\qquad\lambda>0.
```

The added term is independent of setting and acts identically on every component. It uses derivatives in one interval of the scale coordinate. This is locality in the cell variable only. No spatial locality in a full field theory follows. The rival was deliberately designed from the finite menu. It is high order, with no claim to naturalness or a microscopic realization.

Use the form domain consisting of Dirichlet $H^1$ vectors with distributional $D\psi$ square integrable on $J$. This domain contains smooth compactly supported vectors. The graph norm combining $H^1$ with $`\|D\psi\|_{L^2(J)}`$ is complete by distributional convergence. The negative of the new form plus a sufficiently large constant times the squared norm is equivalent to this squared graph norm. The closed form gives a self-adjoint upper-bounded operator with compact resolvent by compact embedding into $L^2$. The form specifies the interface conditions.

Every original eigenvector with $E\ge -Q$ solves $\partial_a^2\psi=4P(E-U_s)\psi$ on $J$. One factor of $D$ thus kills it. The added sesquilinear term vanishes against every test vector for each of these eigenvectors. They remain exact eigenvectors with unchanged eigenvalues. The variational principle, applied with descending ranks, allows no eigenvalue to rise. The next lower rank stays below $-Q$.

Consequently the original and rival have **identical spectral projections and eigenvalues throughout the band**. Their band-filter success rates, retained preparations, stationary histories and all joint measurements on those histories agree. This holds even with degeneracy and exact access to the clock labels. Their forms differ on a smooth nonzero bump supported strictly inside $J$. This construction preserves the additive ordinary controls while changing the kinetic law. Selecting the second-order law requires further input.

## 2. Expose this fixed rival by reversing one extra load

After the rival is fixed, add $tW(a) I$ to both operators, where $W\ge0$ is a nonzero smooth bump compactly supported strictly inside $J$. Write $A_k(t)$ and $B_k(t)$ for the original and rival energies of the same descending rank. For every $t\ne0$,

```math
 B_k(t)<A_k(t).
```

To see this, select a unit vector $\psi$ in the span of the first $k$ rival modes orthogonal to the first $k-1$ original modes, all after adding the load. Dimension guarantees this choice. Then
$$
 B_k(t)\le\widetilde h_{s,t}[\psi]\le h_{s,t}[\psi]\le A_k(t).
$$
Equality throughout would require $D\psi=0$ on $J$ and an original eigenvector at $A_k(t)$. The first condition makes $\psi$ analytic there by the constant-coefficient ordinary differential equation. Away from the bump, $(H_s-A_k(t))\psi=0$ on an open subinterval. Analyticity extends this equality across $J$. Subtracting the loaded equation shows $tW\psi=0$. The vector vanishes where $W>0$ and hence everywhere by uniqueness of the second-order initial value problem. This contradicts unit norm.

**The rival can choose its own gain.** At true strength $t>0$ define $`d_k=\min_{\sigma=\pm1}\{A_k(\sigma t)-B_k(\sigma t)\}>0`$. The rival can try any strength $s$ but must use its negative when the control is reversed. If $s\le t$, monotonicity gives $B_k(s)\le B_k(t)$. Otherwise $B_k(-s)\le B_k(-t)$. At least one of the two clock lines then misses by at least $d_k$. The exact minimum over rival gains of the larger absolute discrepancy is bounded **below** by $d_k$. A simultaneous per-line measurement and fit tolerance smaller than $d_k/2$ suffices.

Track the same rank, including multiplicity, under both signs. An original line strictly inside the band stays inside if $`t\|W\|_\infty`$ is smaller than its distance to the edge. The test assumes reliable line correspondence, a fixed clock scale, opposite strengths, a common nonnegative profile and additive loading after the rival has been specified. Undetected lines, independent gains for the two signs or redesigning the rival after seeing the challenge change the problem. No uniform resolution separates arbitrarily small $\lambda$.

### A lower bound for a specified rival

Let $g>0$ be the gap from the tested original level to the next strictly lower one at the chosen sign. Let $R$ project on $J$ onto the orthogonal complement of the local solutions of $Df=0$, extending by zero outside. If $r$ is the least $`\|Rv\|`$ over unit vectors of the original tested level then $r>0$ by the preceding contradiction and finite dimensionality.

There is a finite $C>0$ with $`\|R\psi\|\le C\|D\psi\|_{L^2(J)}`$. Indeed solve $Df=D\psi$ on $J$ with zero initial derivatives at its left end by a constant-coefficient first-order system. Its convolution kernel is bounded on the finite interval, so $`\|f\|\le C\|D\psi\|`$ there, and $\psi-f$ solves the homogeneous equation. Put $d=\lambda/C^2$. For the preceding witness let $x$ be the norm of the component below the original tested level and $`y=\|R\psi\|`$. Then
$$
 A_k-B_k\ge g x^2+d y^2\ge\frac{gd}{g+d}r^2 .
$$
For the second step use the unit vector $v$ in the direction of the projection of $\psi$ onto the tested level. Its distance to the line through $\psi$ is $x$. Projecting this decomposition by $R$ gives $r\le y+x$. If $x=1$ the inequality holds directly. Finish by expanding $(gx-dy)^2\ge0$. Computing $r$ can demand more information than the clock data provide.

### Three sites

Take the reflecting three-site path with

```math
 H=\begin{pmatrix}-1&1&0\\1&-2&1\\0&1&-1\end{pmatrix},\qquad
 \widetilde H=H-\tfrac12 vv^T,\qquad v=(1,-2,1)^T .
```

For $Q=2$ both have the same visible clock labels $0,1$ and eigenvectors. The remaining label is 3 or 6. Load only the first site with strengths $\pm1/2$. The second visible clock label changes as follows.

| Sign | Original | Rival at equal gain |
|---|---:|---:|
| Positive | 0.78707062 | 0.79075503 |
| Negative | 1.27254795 | 1.28165173 |

Even after refitting a common gain, at least one second-line discrepancy exceeds 0.0036844. [Rational root brackets](../../../../papers/signal-2026-12-25/Inside-R129/Rival/check.txt) establish this for the finite path using monotonicity. A tolerance of 0.0018 on both sides suffices in this example.

## 3. Count the hidden levels with one channel

There is a separate inverse problem with a stronger data requirement. Suppose a calibrated probe direction $b$ of unit norm has known visible weights $`w_E=\|P_E b\|^2`$ at all original energies in the band. Apply just one perturbation $t|b\rangle\langle b|$ with **unknown** fixed $t\ne0$. A single-site load is of this form on the path. A general multiplication operator on an interval is not rank one. A normalized localized mode can implement the mathematical rank-one model only if its coherent coupling is supplied.

Consider distinct measured shifted energies $x_i$ strictly inside the band and away from every original energy. By solving the perturbed eigenvector equation and taking its overlap with $b$,
$$
 \sum_{E}\frac{w_E}{x_i-E}=\frac1t .
$$
Each degeneracy contributes one term via its whole projection. Subtract the equations for two shifted energies and divide by their difference. This gives an observable computed from **visible levels alone**,
$$
 L(x,y)=-\sum_{|E|\le Q}\frac{w_E}{(x-E)(y-E)}
       =\sum_{|E|>Q}\frac{w_E}{(x-E)(y-E)}.
$$
The hidden sum is positive if any hidden weight is nonzero. With just one coupled hidden energy $E<-Q$ and known total missing weight $w$, the equation $(x-E)(y-E)=w/L(x,y)$ recovers it uniquely on that side. The weights need a common scale for this equation. Overall normalization cancels if both $w$ and $L$ use that same scale.

**Rank theorem.** Split $2m$ distinct shifted lines into two groups of $m$, sort each group in increasing order and form the square matrix $L(x_i,y_j)$. Its rank is exactly $\min(m,h)$ where $h$ counts distinct original energies outside the band having positive weight. The count can be infinite.

For finitely many hidden energies the matrix factors as $`C_x\,\mathrm{diag}(w)\,C_y^T`$, with $C_x(i,E)=1/(x_i-E)$ and similarly for $C_y$. Expand any square minor of size $k$ by Cauchy–Binet. For each selected set of $k$ hidden energies the two Cauchy determinants are nonzero and have equal sign. In the determinant formula the two ordered row Vandermonde products have the same sign, the hidden Vandermonde factor is repeated, and for each hidden energy all $2k$ denominator factors have the same sign because that energy lies outside the band. Thus every such contribution is strictly positive. Minors up to size $h$ are positive, larger ones vanish. For infinitely many poles take finite truncations. Entries converge absolutely since the shifted lines are interior and weights sum to one. Each minor, once positive, only increases. This proves the result. Any nonzero minor of size $k$ certifies at least $k$ hidden coupled levels. Exact vanishing is fragile in noise.

If $h$ is finite and known, the visible sum $V(x)=\sum_{|E|\le Q} w_E/(x-E)$ at the shifted lines equals an unknown rational function $1/t-\sum_{\rm hidden} w_E/(x-E)$ of numerator and denominator degrees at most $h$. Therefore $2h+1$ distinct shifted values suffice for uniqueness by cross multiplication. The monic denominator gives the hidden poles, the negative residues give their weights and the limit at infinity is $1/t$. Directions orthogonal to the probe remain invisible. This reasoning uses a complete visible inventory, a true rank-one perturbation and fixed spectral coordinates. It supplies no guarantee of numerical conditioning.

### Eight levels, six in reach

The [script](../../../../papers/signal-2026-12-25/Inside-R129/Rival/check.py) creates an eight-level synthetic spectrum with visible energies $0,-1,\dots,-5$ at $Q=5.5$. Every eigenvalue moves up by $1/4$ under one rank-one perturbation. This is consistent because the shifted and original spectra interlace. Explicitly, for original energies $E_i$ and desired shifted energies $X_i$ let $t=\sum_i (X_i-E_i)$ and
$$
 w_i=-\frac{\prod_j(E_i-X_j)}{t\prod_{j\ne i}(E_i-E_j)}.
$$
The code verifies positive weights, normalization, and all eight secular equations. The inverse calculation receives only the six visible energies, their original weights and their shifted values.

* The $3$ by $3$ matrix has all nine minors of size two positive and determinant zero. The exact observations force **two** distinct coupled hidden energies.
* With original levels and weights held fixed and each shifted level uncertain by $10^{-7}$, an interval calculation still bounds a size-two minor above $0.000003919$. This certifies at least two. It cannot exclude additional small contributions.
* Five shifted lines reconstruct the monic denominator $x^2+19x+84$ and strength 2. The roots are $-7,-12$, corresponding to clock labels **7 and 12** outside both visible ranges. The sixth line checks the reconstruction. The exact two-pole count used all six.

The three-site and eight-level examples are finite illustrations. They do not estimate the separation for the much larger continuum cell. Infinitely many coupled energies would saturate the rank of every finite test. A measured rank deficiency at exact precision would challenge that model as well as the assumptions about the probe.

**Proof scope.** [Lean](../../../../papers/signal-2026-12-25/Inside-R129/Rival/Rival.lean) checks 21 statements including the scalar selection and gap inequalities, the common-gain and tolerance implications, the three-site determinant identity, the divided-difference algebra, one hidden pole uniqueness and low-order rank identities. The operator constructions, variational principle, general Cauchy determinant argument and rational interpolation proof are written mathematics. The scripts use only standard-library rational arithmetic for decisions. The methods use established rank-one perturbation theory and Loewner interpolation. For context see A. Poltoratski, *The Krein spectral shift and rank one perturbations of spectra*, arXiv math/9601206, and A. J. Mayo and A. C. Antoulas, *A framework for the solution of the generalized realization problem*, DOI 10.1016/j.laa.2007.03.008.
